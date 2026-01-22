import tensorflow as tf

path = "D:\\AI_Projects\\deepfake_thing\\artifacts\\modelthing.keras"

def load_model(modelpath):
    model = tf.keras.models.load_model(modelpath)
    return model


model = load_model(path)
