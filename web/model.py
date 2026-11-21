"""M2 architecture and preprocessing reproduced from the experiment notebooks."""
import os
os.environ.setdefault('CUDA_VISIBLE_DEVICES', '-1')
os.environ.setdefault('TF_CPP_MIN_LOG_LEVEL', '2')

import tensorflow as tf
from tensorflow import keras
from tensorflow.keras import layers


def build_m2(seed=42):
    inputs = keras.Input(shape=(224, 224, 3), name='input_image')
    augmentation = keras.Sequential([
        layers.RandomFlip('horizontal', seed=seed + 1),
        layers.RandomRotation((-15/360, 15/360), fill_mode='reflect', seed=seed + 2),
        layers.RandomTranslation(0.10, 0.10, fill_mode='reflect', seed=seed + 3),
        layers.RandomZoom((-0.10, 0.10), width_factor=(-0.10, 0.10), fill_mode='reflect', seed=seed + 4),
        layers.RandomBrightness(0.10, value_range=(0, 255), seed=seed + 5),
        layers.RandomContrast(0.10, seed=seed + 6),
    ], name='online_augmentation')
    backbone = keras.applications.EfficientNetB0(
        include_top=False, weights=None, input_shape=(224, 224, 3))
    backbone.trainable = False
    x = backbone(augmentation(inputs), training=False)
    x = layers.GlobalAveragePooling2D(name='global_average_pooling')(x)
    x = layers.Dropout(0.3, seed=seed, name='classifier_dropout')(x)
    logits = layers.Dense(102, activation=None,
                          kernel_initializer=keras.initializers.GlorotUniform(seed=seed),
                          bias_initializer='zeros', name='flower_logits')(x)
    return keras.Model(inputs, logits)


def resize_crop(image):
    image = tf.cast(image, tf.float32)
    height, width = tf.unstack(tf.cast(tf.shape(image)[:2], tf.float32))
    scale = 256.0 / tf.minimum(height, width)
    size = tf.cast(tf.round(tf.stack([height, width]) * scale), tf.int32)
    image = tf.image.resize(image, size, method='bilinear')
    return tf.image.resize_with_crop_or_pad(image, 224, 224)


def prepare_jpeg(contents):
    return resize_crop(tf.io.decode_jpeg(contents, channels=3))
