"""Extract numeric features from URLs for Logistic Regression."""

from __future__ import annotations

import re
from urllib.parse import urlparse

import numpy as np

IP_PATTERN = re.compile(r"^(\d{1,3}\.){3}\d{1,3}$")
SUSPICIOUS_TLDS = {
    "xyz", "top", "club", "work", "click", "link", "gq", "ml", "tk", "cf", "ga", "ru",
}
SUSPICIOUS_KEYWORDS = (
    "login", "verify", "secure", "account", "update", "bank", "password",
    "signin", "wallet", "free", "winner", "claim", "urgent", "reset", "kyc",
)

FEATURE_NAMES = [
    "url_length",
    "num_dots",
    "num_hyphens",
    "num_digits",
    "num_slashes",
    "has_at_symbol",
    "has_https",
    "uses_ip_host",
    "num_subdomains",
    "suspicious_tld",
    "has_login_keyword",
    "has_verify_keyword",
    "has_free_keyword",
    "has_bank_keyword",
    "special_char_ratio",
    "path_length",
    "query_length",
    "digit_letter_ratio",
    "brand_impersonation_score",
]


def _entropy_proxy(text: str) -> float:
    if not text:
        return 0.0
    counts: dict[str, int] = {}
    for ch in text:
        counts[ch] = counts.get(ch, 0) + 1
    length = len(text)
    return float(-sum((c / length) * np.log2(c / length + 1e-12) for c in counts.values()))


def extract_url_features(url: str) -> np.ndarray:
    raw = (url or "").strip()
    if not raw:
        return np.zeros(len(FEATURE_NAMES), dtype=np.float32)

    if not raw.startswith(("http://", "https://")):
        raw = "http://" + raw

    parsed = urlparse(raw)
    host = (parsed.hostname or "").lower()
    path = parsed.path or ""
    query = parsed.query or ""
    full = raw.lower()
    tld = host.split(".")[-1] if "." in host else ""

    brands = (
        "google", "amazon", "apple", "microsoft", "facebook", "paypal",
        "netflix", "instagram", "paytm", "hdfc", "sbi", "icici", "bank",
    )
    brand_score = 0.0
    for brand in brands:
        if brand in full and brand not in host:
            brand_score += 1.0

    letters = sum(ch.isalpha() for ch in full)
    digits = sum(ch.isdigit() for ch in full)

    features = [
        len(raw),
        raw.count("."),
        raw.count("-"),
        digits,
        raw.count("/"),
        1.0 if "@" in raw else 0.0,
        1.0 if full.startswith("https://") else 0.0,
        1.0 if IP_PATTERN.match(host) else 0.0,
        max(host.count(".") - 1, 0),
        1.0 if tld in SUSPICIOUS_TLDS else 0.0,
        1.0 if "login" in full else 0.0,
        1.0 if "verify" in full else 0.0,
        1.0 if "free" in full else 0.0,
        1.0 if "bank" in full else 0.0,
        sum(not ch.isalnum() for ch in raw) / max(len(raw), 1),
        len(path),
        len(query),
        digits / max(letters, 1),
        brand_score,
    ]
    return np.asarray(features, dtype=np.float32)


def extract_batch(urls: list[str]) -> np.ndarray:
    return np.vstack([extract_url_features(u) for u in urls])
