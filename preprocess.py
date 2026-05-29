"""Load and clean URL dataset."""

from __future__ import annotations

from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent
DATASET_PATH = ROOT / "dataset" / "url_dataset.csv"


def normalize_url(url: str) -> str:
    url = (url or "").strip()
    if url and not url.startswith(("http://", "https://")):
        url = "https://" + url
    return url


def load_dataset(path: Path | None = None) -> pd.DataFrame:
    path = path or DATASET_PATH
    df = pd.read_csv(path)
    df = df.dropna(subset=["url", "label"])
    df["url"] = df["url"].astype(str).map(normalize_url)
    df = df.drop_duplicates(subset=["url"])
    df["label"] = df["label"].str.strip().str.lower()
    df = df[df["label"].isin(["legitimate", "suspicious"])]
    df["label_num"] = (df["label"] == "suspicious").astype(int)
    return df.reset_index(drop=True)
