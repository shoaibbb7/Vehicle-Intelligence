# Vehicle Intelligence

A Flask web application and machine learning pipeline for **tabular vehicle classification** (Decision Tree) and **video vehicle detection** (YOLO11).

## Overview

Vehicle Intelligence combines two workflows in a single interface:

1. **Tabular Vehicle Classification** — Classifies vehicles into **10 categories** (`Auto-Rickshaw`, `Bike`, `Bus`, `Car`, `Pickup`, `SUV`, `Scooter`, `Tractor`, `Truck`, `Van`) from 8 physical and performance specifications using a tuned scikit-learn `DecisionTreeClassifier` (`models/decision_tree.joblib`).
2. **Video Vehicle Detection** — Analyzes uploaded videos (`.avi`, `.mkv`, `.mov`, `.mp4`, `.webm`, up to 120 seconds) using `YOLO11n` (`models/yolo11n.pt`) to detect `bicycle`, `car`, `motorcycle`, `bus`, and `truck`.

## Model Details & Metrics

### Input Features
| Feature | Description |
| --- | --- |
| `wheels` | Number of wheels (`2`, `3`, `4`, `6`, `8`, `10`, `12`) |
| `length_m` | Vehicle length in meters |
| `width_m` | Vehicle width in meters |
| `height_m` | Vehicle height in meters |
| `weight_kg` | Curb/gross weight in kilograms |
| `engine_cc` | Engine displacement in cc |
| `seating_capacity` | Number of seats |
| `max_speed_kmh` | Maximum speed in km/h |

### Evaluation (`reports/metrics.json`)
Evaluated on a stratified 20% held-out test split (`400` samples):
- **Accuracy:** `97.75%` (`0.9775`)
- **Macro F1:** `0.9774`
- **Macro Precision:** `0.9782`
- **Macro Recall:** `0.9776`
- **Weighted F1:** `0.9773`

## Project Structure

```text
.
├── app/
│   ├── app.py                  # Flask application & API endpoints
│   ├── static/                 # CSS, JS, favicon, social card
│   └── templates/              # index.html, 404.html
├── data/
│   └── vehicles.csv            # Tabular vehicle dataset
├── models/
│   ├── decision_tree.joblib    # Trained Decision Tree model & feature list
│   └── yolo11n.pt              # YOLO11n weights for video analysis
├── reports/
│   ├── confusion_matrix.png    # Test set confusion matrix
│   ├── feature_importance.png  # Feature importance chart
│   ├── metrics.json            # Evaluation metrics summary
│   └── tree.png                # Decision tree visualization
└── src/
    ├── train.py                # GridSearchCV training, evaluation & report generation
    └── test.py                 # Evaluate saved model on held-out test split
```

## Getting Started

### Prerequisites
- Python 3.10+

Install the required packages:

```bash
pip install flask joblib pandas scikit-learn matplotlib opencv-python ultralytics
```

For production serving, also install `gunicorn`:

```bash
pip install gunicorn
```

### Train & Evaluate the Classifier

Train and tune the Decision Tree model (updates `models/decision_tree.joblib` and `reports/`):

```bash
python src/train.py
```

Evaluate the saved model on the test split:

```bash
python src/test.py
```

### Run the Web Application

Development server:

```bash
python app/app.py
```

Production server (from the project root):

```bash
gunicorn app.app:app
```

By default, the app uses `SITE_URL=http://127.0.0.1:5000` (configurable via the `SITE_URL` environment variable).

## API Endpoints

| Method | Endpoint | Description |
| --- | --- | --- |
| `GET` | `/` | Main web interface |
| `GET` | `/health` | Service health check |
| `POST` | `/predict` | Predict vehicle type for a single JSON payload |
| `POST` | `/predict/batch` | Batch prediction for a JSON list of vehicles |
| `POST` | `/predict/csv` | Batch prediction from an uploaded CSV file |
| `GET` | `/sample-csv` | Download a sample CSV template |
| `POST` | `/analyze-video` | Detect vehicles in an uploaded video using YOLO11 |
| `GET` | `/model/info` | Model metadata and evaluation metrics |
| `GET` | `/api/class-stats` | Per-class feature statistics from `data/vehicles.csv` |
| `GET` | `/reports/<filename>` | Serve generated report artifacts |
