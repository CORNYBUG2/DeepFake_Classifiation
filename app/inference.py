from app.model import model

def predict(input_tensor):
    prob = model.predict(input_tensor)[0][0]

    if prob >= 0.5:
        return {
            "label": "Fake",
            "confidence": float(prob)
        }
    else:
        return {
            "label": "Real",
            "confidence": float(1.0 - prob)
        }
