from typing import Union
from fastapi import FastAPI, UploadFile, File


from fastapi import FastAPI

app = FastAPI()


@app.get("/something")
def read_root():
    return {"Hello": "World"}

@app.post("/predict")
def predict_endpoint(file: UploadFile = File(...)):
    return {
        "filename": file.filename,
        "content_type": file.content_type
    }

@app.get("/")
def somefunc():
    return {"This is the main page"}