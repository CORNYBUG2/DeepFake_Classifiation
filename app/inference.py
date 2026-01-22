import tensorflow as tf 

def predict(model, input_tensor):
    prob = model.predict(input_tensor)[0][0]

    if(prob >= 0.5):
        return{
            "Label" : "Fake",
            "Confidence" : float(prob)
        }
    else:
        return{
            "Label" : "Real",
            "Confidence" : float(prob)
        }

