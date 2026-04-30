# Frontend - Potato Leaf Disease Classifier

React + Vite frontend for image upload and disease prediction display.

## Prerequisites

- Node.js 18+
- npm
- Backend API running on `http://127.0.0.1:8000`

## Run (PowerShell)

```powershell
npm install
npm run dev
```

Default dev URL: `http://127.0.0.1:5173`

## Build

```powershell
npm run build
```

## Environment Variable

Set backend URL using `.env` in this folder:

```env
VITE_API_URL=http://127.0.0.1:8000
```

## UI Notes

- Landing page with `Open Classifier`
- Upload image and run prediction
- Prediction summary with class-wise probability bars

## Quick Checks

- Frontend page: `http://127.0.0.1:5173`
- Backend health: `http://127.0.0.1:8000/health`
