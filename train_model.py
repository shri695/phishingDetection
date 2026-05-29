"""Train Logistic Regression on URL numeric features."""

from __future__ import annotations

import json
from pathlib import Path

import joblib
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    f1_score,
    precision_score,
    recall_score,
)
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

from preprocess import load_dataset
from url_features import FEATURE_NAMES, extract_batch

ROOT = Path(__file__).resolve().parent
MODELS_DIR = ROOT / "models"


def train() -> dict:
    MODELS_DIR.mkdir(parents=True, exist_ok=True)

    df = load_dataset()
    X = extract_batch(df["url"].tolist())
    y = df["label_num"].to_numpy()

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    model = Pipeline(
        steps=[
            ("scaler", StandardScaler()),
            (
                "clf",
                LogisticRegression(
                    max_iter=2000,
                    class_weight="balanced",
                    random_state=42,
                ),
            ),
        ]
    )
    model.fit(X_train, y_train)
    y_pred = model.predict(X_test)

    metrics = {
        "accuracy": float(accuracy_score(y_test, y_pred)),
        "precision": float(precision_score(y_test, y_pred, zero_division=0)),
        "recall": float(recall_score(y_test, y_pred, zero_division=0)),
        "f1": float(f1_score(y_test, y_pred, zero_division=0)),
        "report": classification_report(
            y_test, y_pred, target_names=["legitimate", "suspicious"], zero_division=0
        ),
        "samples": {
            "total": int(len(df)),
            "legitimate": int((y == 0).sum()),
            "suspicious": int((y == 1).sum()),
        },
        "feature_count": int(X.shape[1]),
        "model_type": "url_numeric_pipeline",
    }

    clf = model.named_steps["clf"]
    scaler = model.named_steps["scaler"]
    scaled_coef = clf.coef_[0] / scaler.scale_
    ranked = sorted(zip(FEATURE_NAMES, scaled_coef), key=lambda x: abs(x[1]), reverse=True)

    insights = {
        "top_suspicious_signals": [
            {"feature": n, "weight": float(w)} for n, w in ranked[:10] if w > 0
        ],
        "top_legitimate_signals": [
            {"feature": n, "weight": float(w)} for n, w in sorted(ranked, key=lambda x: x[1])[:10]
        ],
    }

    out_path = MODELS_DIR / "url_model.pkl"
    joblib.dump(model, out_path)

    with open(MODELS_DIR / "metrics.json", "w", encoding="utf-8") as f:
        json.dump(metrics, f, indent=2)
    with open(MODELS_DIR / "insights.json", "w", encoding="utf-8") as f:
        json.dump(insights, f, indent=2)

    print("Model type: URL numeric (scaler + logistic)")
    print("Features:", X.shape[1])
    print("Samples:", metrics["samples"])
    print(metrics["report"])
    print("Saved:", out_path)
    return metrics


if __name__ == "__main__":
    train()
