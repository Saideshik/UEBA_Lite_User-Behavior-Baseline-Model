# UEBA Lite – User Behavior Baseline Model

A lightweight UEBA project that:
- Builds per-user login baselines
- Detects impossible travel & anomalies
- Assigns risk score
- Provides optional FastAPI demo

## Setup

python -m venv .venv
# Windows
.venv\Scripts\activate
pip install -r requirements.txt

## Run

python -m src.generate_data
python -m src.build_baseline
python -m src.score_events

Optional API:
uvicorn src.api:app --reload
