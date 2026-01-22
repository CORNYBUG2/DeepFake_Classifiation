from fastapi import FastAPI, UploadFile, File, HTTPException

from app.preprocess import process_image_bytes
from app.inference import predict

app = FastAPI()

@app.post("/predict")
async def predict_endpoint(file: UploadFile = File(...)):
    image_bytes = await file.read()

    try:
        tensor = process_image_bytes(image_bytes)
    except Exception:
        raise HTTPException(status_code=400, detail="Invalid image")

    result = predict(tensor)
    return result
