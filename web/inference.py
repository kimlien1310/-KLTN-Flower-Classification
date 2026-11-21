"""Shared image validation, model inference, and fixed-threshold warning."""
from io import BytesIO
import hashlib
import json
from pathlib import Path
import threading
import time
import warnings

import numpy as np
from PIL import Image, ImageOps, UnidentifiedImageError
import tensorflow as tf

from web.model import resize_crop, prepare_jpeg

ROOT = Path(__file__).resolve().parents[1]
MAX_BYTES = 10 * 1024 * 1024
MAX_PIXELS = 30_000_000


class InvalidImage(ValueError):
    pass


def decode_image(contents):
    try:
        with warnings.catch_warnings():
            warnings.simplefilter('error', Image.DecompressionBombWarning)
            with Image.open(BytesIO(contents)) as probe:
                if probe.format not in {'JPEG', 'PNG', 'WEBP'}:
                    raise InvalidImage('Chỉ hỗ trợ ảnh JPG, PNG và WEBP.')
                if probe.width * probe.height > MAX_PIXELS:
                    raise InvalidImage('Ảnh vượt quá 30 triệu điểm ảnh.')
                original_format = probe.format
                probe.verify()
            with Image.open(BytesIO(contents)) as image:
                orientation = image.getexif().get(274, 1)
                image = ImageOps.exif_transpose(image)
                if image.mode in ('RGBA', 'LA') or 'transparency' in image.info:
                    rgba = image.convert('RGBA')
                    background = Image.new('RGBA', rgba.size, 'white')
                    image = Image.alpha_composite(background, rgba)
                pixels = np.array(image.convert('RGB'))
        return pixels, original_format == 'JPEG' and orientation in (None, 1)
    except (UnidentifiedImageError, OSError, SyntaxError, Image.DecompressionBombError,
            Image.DecompressionBombWarning, ValueError) as error:
        raise InvalidImage('Không đọc được ảnh hợp lệ. Hãy chọn một tệp ảnh khác.') from error


class Predictor:
    def __init__(self, artifacts):
        artifacts = Path(artifacts)
        self.model = tf.keras.models.load_model(artifacts / 'm2_seed42.keras', compile=False)
        self.labels = json.loads((artifacts / 'labels.json').read_text(encoding='utf8'))
        self.thresholds = json.loads((artifacts / 'thresholds.json').read_text(encoding='utf8'))
        expected_hash = self.thresholds['model_sha256']
        actual_hash = hashlib.sha256((artifacts / 'm2_seed42.keras').read_bytes()).hexdigest()
        if expected_hash != actual_hash:
            raise ValueError('Threshold file belongs to a different model artifact')
        if len(self.labels) != 102 or [row['class_id'] for row in self.labels] != list(range(102)):
            raise ValueError('Invalid label ordering')
        if set(row['oxford_id'] for row in self.labels) != set(range(1, 103)):
            raise ValueError('Incomplete Oxford mapping')
        self.model_id = self.thresholds['model_id']
        self.lock = threading.Lock()
        self.forward = tf.function(
            lambda batch: self.model(batch, training=False),
            input_signature=[tf.TensorSpec((1, 224, 224, 3), tf.float32)],
        )
        self.infer(tf.zeros((1, 224, 224, 3), tf.float32))

    def infer(self, batch):
        with self.lock:
            return self.forward(batch).numpy()

    def predict(self, contents):
        start = time.perf_counter()
        pixels, native_jpeg = decode_image(contents)
        decoded = time.perf_counter()
        image = prepare_jpeg(contents) if native_jpeg else resize_crop(pixels)
        batch = image[None, ...]
        ready = time.perf_counter()
        logits = self.infer(batch)[0]
        inferred = time.perf_counter()
        if logits.shape != (102,) or not np.isfinite(logits).all():
            raise RuntimeError('Non-finite or invalid model output')
        probabilities = tf.nn.softmax(logits).numpy()
        msp = float(np.max(probabilities))
        energy = float(tf.reduce_logsumexp(logits))
        rule = self.thresholds['selected_rule']
        selected = self.thresholds['rules'][rule]
        reject_msp = msp < selected.get('msp', -np.inf)
        reject_energy = energy < selected.get('energy', -np.inf)
        warned = bool(reject_msp or reject_energy)
        order = np.argsort(-probabilities, kind='stable')[:5]
        top5 = [{**self.labels[int(i)], 'score': float(probabilities[i])} for i in order]
        finished = time.perf_counter()
        return {
            'model_id': self.model_id, 'top1': top5[0], 'top5': top5,
            'warning': warned,
            'message': ('Ảnh có thể nằm ngoài danh mục hoặc kết quả chưa đủ tin cậy. '
                        'Bạn có thể thử ảnh rõ bông hoa hơn.' if warned else ''),
            'scores': {'msp': msp, 'energy': energy},
            'timings_ms': {
                'decode': (decoded-start)*1000, 'preprocess': (ready-decoded)*1000,
                'inference': (inferred-ready)*1000, 'postprocess': (finished-inferred)*1000,
            },
        }
