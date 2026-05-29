"""Safe prediction helpers — URL features only (no text vectorizer)."""

from __future__ import annotations

import joblib
import numpy as np
from sklearn.pipeline import Pipeline

from url_features import FEATURE_NAMES, extract_url_features

EXPECTED_STEPS = ("scaler", "clf")


def validate_model(model: Pipeline) -> None:
    if not hasattr(model, "named_steps"):
        raise ValueError("Invalid model: expected sklearn Pipeline.")
    steps = model.named_steps
    if "tfidf" in steps or "vectorizer" in steps:
        raise ValueError(
            "Wrong model file: this is a TEXT model, not a URL model. "
            "Run: python train_model.py"
        )
    for step in EXPECTED_STEPS:
        if step not in steps:
            raise ValueError(
                f"Wrong model pipeline. Missing '{step}'. Run: python train_model.py"
            )


def load_url_model(path) -> Pipeline:
    model = joblib.load(path)
    validate_model(model)
    return model


def predict_url(model: Pipeline, url: str) -> tuple[float, int, str]:
    """
    Returns (suspicious_probability, threat_score_0_100, label).
    label is 'SUSPICIOUS' or 'LEGITIMATE'.
    """
    validate_model(model)
    vec = extract_url_features(url).reshape(1, -1)
    if vec.shape[1] != len(FEATURE_NAMES):
        raise ValueError(
            f"Feature mismatch: got {vec.shape[1]}, expected {len(FEATURE_NAMES)}"
        )
    proba = float(model.predict_proba(vec)[0, 1])
    threat = int(round(proba * 100))
    label = "SUSPICIOUS" if proba >= 0.5 else "LEGITIMATE"
    return proba, threat, label


def explain_url(model: Pipeline, url: str, top_k: int = 8) -> list[tuple[str, float, float]]:
    validate_model(model)
    scaler = model.named_steps["scaler"]
    clf = model.named_steps["clf"]
    vec = extract_url_features(url).reshape(1, -1)
    scaled = scaler.transform(vec)[0]
    contrib = scaled * clf.coef_[0]
    rows = list(zip(FEATURE_NAMES, vec[0], contrib))
    rows.sort(key=lambda x: abs(x[2]), reverse=True)
    return rows[:top_k]
