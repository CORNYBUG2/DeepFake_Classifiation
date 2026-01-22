import tensorflow as tf

imgsize = (224, 224)

def process(imgpath):
    img = tf.io.read_file(imgpath) # loading
    img = tf.io.decode_image(img, channels=3) # decode image into rgb
    img = tf.image.resize(img, imgsize)
    img = tf.cast(img, tf.float32)/255.0
    img = tf.expand_dims(img, axis=0)

    return img



