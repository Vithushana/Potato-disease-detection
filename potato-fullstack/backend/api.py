
from pathlib import Path
import io
import os

from fastapi import FastAPI, File, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware
import numpy as np
import torch
import torch.nn as nn
from PIL import Image
from torchvision import models
from torchvision import transforms

app = FastAPI(title="Potato Disease Classifier API", version="1.0.0")

BASE_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = BASE_DIR.parent


def resolve_existing_path(candidates: list[Path], label: str) -> Path:
    for path in candidates:
        if path.exists():
            return path
    joined = "\n".join(f"- {p}" for p in candidates)
    raise FileNotFoundError(f"{label} not found. Checked:\n{joined}")

allowed_origins = os.getenv(
    "ALLOWED_ORIGINS",
    "http://localhost:5173,http://127.0.0.1:5173,http://localhost:4173,http://127.0.0.1:4173",
).split(",")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[origin.strip() for origin in allowed_origins if origin.strip()],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)


IMG = 224


MODEL_PATH = resolve_existing_path(
    [
        PROJECT_ROOT / "best.pt",
        BASE_DIR / "best.pt",
    ],
    "Model file",
)
CLASS_FILE_PATH = resolve_existing_path(
    [
        PROJECT_ROOT / "class_names.txt",
        BASE_DIR / "class_names.txt",
    ],
    "Class names file",
)

with CLASS_FILE_PATH.open("r", encoding="utf-8") as f:
    CLASS_NAMES = [line.strip() for line in f if line.strip()]

if not CLASS_NAMES:
    raise RuntimeError(f"Class names file is empty: {CLASS_FILE_PATH}")

try:
    loaded = torch.load(MODEL_PATH, map_location=torch.device("cpu"))
except Exception as exc:
    raise RuntimeError(f"Failed to load model from {MODEL_PATH}: {exc}") from exc

if isinstance(loaded, dict):
    # Supports common training pattern where only model.state_dict() is saved.
    inferred_classes = len(CLASS_NAMES)
    model = models.resnet18(weights=None)
    model.fc = nn.Linear(model.fc.in_features, inferred_classes)
    try:
        model.load_state_dict(loaded)
    except Exception as exc:
        raise RuntimeError(
            "Checkpoint appears to be a state_dict but could not be loaded into ResNet18. "
            f"Error: {exc}"
        ) from exc
else:
    model = loaded

model.eval()

@app.get("/health")
def health():
    return {
        "status": "ok",
        "classes": CLASS_NAMES,
        "model_path": str(MODEL_PATH),
        "class_file_path": str(CLASS_FILE_PATH),
    }

@app.post("/predict")
async def predict(file: UploadFile = File(...)):
    if not file.content_type or not file.content_type.startswith("image/"):
        raise HTTPException(status_code=400, detail="Please upload a valid image file.")

    data = await file.read()
    if not data:
        raise HTTPException(status_code=400, detail="Uploaded file is empty.")

    try:
        img = Image.open(io.BytesIO(data)).convert("RGB")
    except Exception as exc:
        raise HTTPException(status_code=400, detail="Unable to read image.") from exc

    transform = transforms.Compose([
        transforms.Resize((IMG, IMG)),
        transforms.ToTensor(),
        transforms.Normalize([0.485, 0.456, 0.406], [0.229, 0.224, 0.225])
    ])
    x = transform(img).unsqueeze(0)  # shape: (1, 3, IMG, IMG)
    with torch.no_grad():
        outputs = model(x)
        if hasattr(outputs, 'logits'):
            outputs = outputs.logits
        probs = torch.softmax(outputs, dim=1).cpu().numpy()[0]
        idx = int(np.argmax(probs))

    if len(probs) != len(CLASS_NAMES):
        raise HTTPException(status_code=500, detail="Model output size does not match class labels.")

    return {
        "prediction": CLASS_NAMES[idx],
        "confidence": float(np.max(probs)),
        "probs": {CLASS_NAMES[i]: float(probs[i]) for i in range(len(CLASS_NAMES))}
    }