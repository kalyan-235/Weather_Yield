# Weather Yield – Weather & Agricultural Yield Analytics Platform

A runnable educational Data Science prototype for data cleaning, exploratory analysis, feature engineering, weather/yield modelling, regional geospatial pattern analysis and dashboard reporting.

## Project structure

```text
Weather_Yield/
├── backend/
│   ├── app/
│   │   ├── routes/       # FastAPI endpoints
│   │   ├── schemas/      # Request validation models
│   │   ├── services/     # Analytics/business logic
│   │   ├── models/       # Backend model-related resources
│   │   ├── utils/        # Backend helpers
│   │   ├── config.py
│   │   └── main.py
│   └── .env.example
├── frontend/
│   ├── src/
│   │   ├── components/common/ # Shared UI components/hooks
│   │   ├── layouts/           # Sidebar and page shell
│   │   ├── pages/             # Seven route pages
│   │   ├── charts/            # Reusable chart wrapper
│   │   ├── services/          # API client
│   │   ├── App.jsx
│   │   └── main.jsx
│   └── package.json
├── dataset/raw/ and dataset/processed/
├── ml/                # Cleaning, training, evaluation, prediction
├── reports/
├── tests/
├── requirements.txt
└── README.md
```

## Windows setup (run commands from project root)

Backend – Terminal 1:
```powershell
cd D:\TSS\DS-10\Weather_Yield
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
python -m uvicorn backend.app.main:app --reload --port 8000
```

Frontend – Terminal 2:
```powershell
cd D:\TSS\DS-10\Weather_Yield\frontend
npm install
npm run dev
```

Open http://localhost:5173 and API docs at http://127.0.0.1:8000/docs. Keep the backend command running in Terminal 1.

## Pages
Overview, Data Explorer, Weather Analysis, Yield Prediction, Model Performance, Geospatial Analysis and Reports.

## ML commands
```powershell
# From project root
python -m ml.train
python -m ml.evaluate
python -m pytest tests -v
```

## Dataset notice
The included CSV is synthetic demonstration data generated for learning and software testing. It is not an official agricultural dataset and must not be used for real farming, insurance, lending or policy decisions. Model metrics only describe this synthetic sample.
