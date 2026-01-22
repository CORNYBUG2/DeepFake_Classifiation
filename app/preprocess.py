import tensorflow as tf

imgsize = (224, 224)

def process_image_bytes(image_bytes: bytes):
    img = tf.io.decode_image(image_bytes, channels=3, expand_animations=False)
    img = tf.image.resize(img, imgsize)
    img = tf.cast(img, tf.float32) / 255.0
    img = tf.expand_dims(img, axis=0)
    return img
