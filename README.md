# ABP Monitor (Phase 1)

This workspace contains a backend (FastAPI) that generates arterial blood pressure (ABP) waveforms and a frontend (React + Vite) that renders backend-generated samples using Smoothie Charts.

Quick start (dev):

Backend (recommended Python 3.12):

```bash
python -m venv .venv
source .venv/bin/activate  # or .venv\Scripts\Activate.ps1 on Windows
pip install -r backend/requirements.txt
uvicorn backend.app.main:app --reload --port 8000
```

Frontend:

```bash
cd frontend
npm ci
npm run dev
```

Tests and CI:
- Backend tests: run `pytest` in `backend`.
- Frontend tests: run `npm test` in `frontend` (uses Vitest).
- CI file: `.github/workflows/ci.yml` runs backend pytest and frontend tests/build.

Notes:
- The generator supports a `pureEquation` flag in the generate API to disable smoothing and pulse-pressure notch scaling for exact-equation output.
- If you need environment parity with a strict Python 3.12 runtime, install and use `python@3.12`.
# Healthcare Simulation Monitor

Simulation training project (non-diagnostic) for a professional-style monitor.

## Implemented Modules

Implemented:
- Folder structure
- Backend Python dependencies in `requirements.txt`
- FastAPI setup
- React + TypeScript + Vite + Tailwind setup
- ABP mathematical engine (one heartbeat equation)
- Waveform repetition engine (continuous 5-second waveform)
- Matplotlib verification script for 120/80, 140/90, 80/40
- ABP REST API and WebSocket streaming
- Instructor dashboard (SYS/DIA/HR + update)
- Patient monitor canvas with real-time updates

Current scope remains simulation training only.

## Folder Structure

```text
abp/
├─ backend/
│  ├─ requirements.txt
│  └─ app/
│     ├─ main.py
│     ├─ api/
│     │  └─ routes_abp.py
│     ├─ core/
│     │  └─ config.py
│     ├─ generator/
│     │  └─ abp_generator.py
│     ├─ models/
│     │  └─ abp_waveform.py
│     ├─ schemas/
│     │  └─ abp.py
│     └─ services/
│        └─ abp_service.py
└─ frontend/
	├─ package.json
	├─ index.html
	├─ vite.config.ts
	├─ tsconfig.json
	├─ tailwind.config.ts
	├─ postcss.config.js
	└─ src/
		├─ main.tsx
		├─ App.tsx
		├─ canvas/
		│  └─ drawAbpWaveform.ts
		├─ components/
		│  ├─ controls/
		│  │  └─ InstructorPanel.tsx
		│  └─ monitor/
		│     └─ AbpCanvas.tsx
		├─ hooks/
		│  └─ useAbpStream.ts
		├─ pages/
		│  └─ AbpMonitorPage.tsx
		├─ services/
		│  ├─ apiClient.ts
		│  └─ wsClient.ts
		├─ styles/
		│  └─ tailwind.css
		└─ types/
			└─ abp.ts
```

## Backend Setup (FastAPI)

1. Create and activate a Python 3.12 virtual environment.
2. Install dependencies:

```powershell
cd backend
pip install -r requirements.txt
```

3. Run API server:

```powershell
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

4. Verify endpoints:
- `GET /`
- `GET /health`
- `POST /api/abp/update`
- `GET /api/abp/waveform`
- `GET /api/abp/state`
- `WS /ws/abp`

## Mathematical Model

ABP heartbeat equation implemented in backend generator:

`ABP(t) = Pd + (Ps - Pd)(t/Tr)e^(1 - t/Tr) - N e^(-((t - tn)^2 / (2σ²)))`

One heartbeat is generated first, then repeated by heart period:

`Heart Period = 60 / HR`

The API returns approximately 5 seconds of pressure samples at configured sampling frequency.

## Matplotlib Verification

Run this in backend to generate waveform verification images:

```powershell
cd backend
python -m app.generator.verify_matplotlib
```

Output files are written to `backend/plots/`.

## Frontend Setup (React)

1. Install dependencies:

```powershell
cd frontend
npm install
```

2. Run dev server:

```powershell
npm run dev
```

3. Open Vite URL from terminal (typically `http://localhost:5173`).

## Technology Stack

- Backend: Python 3.12, FastAPI, Uvicorn, NumPy, SciPy, Pydantic
- Frontend: React, TypeScript, Vite, TailwindCSS
- Rendering target: HTML5 Canvas only
- Communication target: REST + WebSocket

## Runtime Flow

1. Instructor updates SYS, DIA, HR on dashboard.
2. Frontend sends `POST /api/abp/update`.
3. FastAPI validates request and updates patient state.
4. Backend generates ~5 seconds of ABP samples.
5. Backend broadcasts update on `WS /ws/abp`.
6. React monitor receives data and Canvas updates immediately.
