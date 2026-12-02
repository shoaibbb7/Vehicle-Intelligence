"""Evaluate the saved Decision Tree classifier on the held-out test split.

Run from anywhere:  python src/test.py
"""
from pathlib import Path

import joblib
import pandas as pd
from sklearn.metrics import accuracy_score, classification_report
from sklearn.model_selection import train_test_split

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "data" / "vehicles.csv"
MODEL_PATH = BASE_DIR / "models" / "decision_tree.joblib"
TARGET = "vehicle_type"


def main() -> None:
    if not DATA_PATH.exists():
        raise SystemExit(f"{DATA_PATH} not found. Run: python src/generate_data.py")
    if not MODEL_PATH.exists():
        raise SystemExit(f"{MODEL_PATH} not found. Run: python src/train.py")

    bundle = joblib.load(MODEL_PATH)
    model, features = bundle["model"], bundle["features"]

    df = pd.read_csv(DATA_PATH).dropna()
    required_columns = [*features, TARGET]
    missing_columns = [column for column in required_columns if column not in df.columns]
    if missing_columns:
        raise SystemExit(
            f"{DATA_PATH} is missing required columns: {', '.join(missing_columns)}"
        )

    X, y = df[features], df[TARGET]
    _, X_test, _, y_test = train_test_split(
        X, y, test_size=0.2, stratify=y, random_state=42
    )

    y_pred = model.predict(X_test)
    print(f"Test samples: {len(y_test)}")
    print(f"Test accuracy: {accuracy_score(y_test, y_pred):.3f}\n")
    print(classification_report(y_test, y_pred, zero_division=0))


if __name__ == "__main__":
    main()
