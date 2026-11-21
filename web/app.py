"""Flask demo. Start with python -m web.app."""
import os
from pathlib import Path
import time

from flask import Flask, jsonify, render_template, request
from werkzeug.exceptions import RequestEntityTooLarge

from web.inference import InvalidImage, MAX_BYTES, Predictor, ROOT


def create_app(artifacts=None):
    app = Flask(__name__)
    app.config['MAX_CONTENT_LENGTH'] = MAX_BYTES + 1024 * 1024
    folder = artifacts or os.environ.get('FLOWER_ARTIFACTS', ROOT / 'artifacts')
    predictor = Predictor(folder)
    app.extensions['flower_predictor'] = predictor

    @app.get('/')
    def index():
        return render_template('index.html')

    @app.get('/health')
    def health():
        return jsonify(status='ready', model_id=predictor.model_id, classes=102)

    @app.errorhandler(RequestEntityTooLarge)
    def too_large(error):
        return jsonify(error='Tệp ảnh vượt quá giới hạn 10 MiB.'), 400

    @app.post('/predict')
    def predict():
        start = time.perf_counter()
        upload = request.files.get('image')
        if upload is None or not upload.filename:
            return jsonify(error='Hãy chọn một ảnh để nhận diện.'), 400
        if Path(upload.filename).suffix.lower() not in {'.jpg', '.jpeg', '.png', '.webp'}:
            return jsonify(error='Chỉ hỗ trợ JPG, PNG và WEBP.'), 400
        contents = upload.read(MAX_BYTES + 1)
        if not contents:
            return jsonify(error='Tệp ảnh trống.'), 400
        if len(contents) > MAX_BYTES:
            return jsonify(error='Tệp ảnh vượt quá giới hạn 10 MiB.'), 400
        received = time.perf_counter()
        try:
            result = predictor.predict(contents)
        except InvalidImage as error:
            return jsonify(error=str(error)), 422
        except Exception:
            app.logger.exception('Prediction failed')
            return jsonify(error='Hệ thống chưa xử lý được ảnh. Vui lòng thử lại.'), 500
        result['timings_ms']['receive'] = (received-start)*1000
        result['timings_ms']['server_total'] = (time.perf_counter()-start)*1000
        return jsonify(result)

    return app


if __name__ == '__main__':
    create_app().run(host='127.0.0.1', port=int(os.environ.get('FLOWER_PORT', '5000')), debug=False)
