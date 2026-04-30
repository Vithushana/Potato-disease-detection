# Potato Leaf Disease Classifier

Web application for classifying potato leaf images into:

- Potato Early Blight
- Potato Late Blight
- Potato Healthy

The project has a FastAPI backend (PyTorch inference) and a React + Vite frontend.

## Project Structure

```text
potato-fullstack/
	backend/
		api.py
		class_names.txt
		requirements.txt
		.venv/ (optional local virtual environment)
	frontend/
		src/
		package.json
	best.pt
	classification_report.txt
	confusion_matrix.png
```

## Prerequisites

- Python 3.10+
- Node.js 18+
- npm

## Backend Setup and Run (Windows PowerShell)

Run from repository root (`potato-fullstack`):

```powershell
Set-Location backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python -m uvicorn api:app --host 127.0.0.1 --port 8000 --reload
```

If you already have `.venv`, skip the `python -m venv .venv` step.

### Backend Endpoints

- Health: `GET http://127.0.0.1:8000/health`
- Predict: `POST http://127.0.0.1:8000/predict` (multipart form-data with field name `file`)

Example health check:

```powershell
Invoke-RestMethod -Uri "http://127.0.0.1:8000/health"
```

## Frontend Setup and Run

Open a second terminal from repository root (`potato-fullstack`):

```powershell
Set-Location frontend
npm install
npm run dev
```

Open: `http://127.0.0.1:5173`

## Frontend Environment Variable

By default frontend calls backend at `http://127.0.0.1:8000`.

To override, create `frontend/.env`:

```env
VITE_API_URL=http://127.0.0.1:8000
```

## Current UI Flow

1. Landing screen with `Open Classifier`
2. Upload image and click `Predict`
3. Prediction summary and class probabilities shown in the main view

## Troubleshooting

### Port already in use

- If backend fails on port 8000, stop existing process or change port.
- If frontend fails on port 5173, run:

```powershell
npm run dev -- --host 127.0.0.1 --port 5174
```

### API shows offline in frontend

Check:

1. Backend terminal is running without errors
2. `http://127.0.0.1:8000/health` is reachable
3. `VITE_API_URL` points to the correct backend URL

### UI/CSS changes not visible

Use a hard refresh: `Ctrl + F5`
