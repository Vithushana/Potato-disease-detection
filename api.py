
from fastapi import FastAPI, UploadFile, File
import tensorflow as tf
import numpy as np
from PIL import Image
import io

app = FastAPI()
model = tf.keras.models.load_model("potato_model.keras")
IMG = 224

with open("class_names.txt", "r", encoding="utf-8") as f:
    CLASS_NAMES = [line.strip() for line in f if line.strip()]

@app.post("/predict")
async def predict(file: UploadFile = File(...)):
    data = await file.read()
    img = Image.open(io.BytesIO(data)).convert("RGB").resize((IMG, IMG))
    x = np.array(img, dtype=np.float32)  # 0..255
    x = np.expand_dims(x, 0)

    probs = model.predict(x)[0]
    idx = int(np.argmax(probs))
    return {
        "prediction": CLASS_NAMES[idx],
        "confidence": float(np.max(probs)),
        "probs": {CLASS_NAMES[i]: float(probs[i]) for i in range(len(CLASS_NAMES))}
    }
