"""
PHISH-SHIELD — URL Threat Dashboard (Login + Cyber UI)
"""

from __future__ import annotations

import json
from datetime import datetime
from pathlib import Path

import pandas as pd
import streamlit as st

from auth import add_scan, init_session, log_activity, login, logout
from config import APP_TAGLINE, APP_TITLE, DEMO_USERS
from model_utils import explain_url, load_url_model, predict_url, validate_model
from preprocess import load_dataset, normalize_url
from url_features import FEATURE_NAMES, extract_url_features

ROOT = Path(__file__).resolve().parent
MODEL_PATH = ROOT / "models" / "url_model.pkl"
METRICS_PATH = ROOT / "models" / "metrics.json"
INSIGHTS_PATH = ROOT / "models" / "insights.json"

SAMPLE_URLS = {
    "google.com — LEGIT": "https://www.google.com",
    "github.com — LEGIT": "https://www.github.com",
    "paytm scam — SUSP": "https://paytm-secure-login-free.xyz",
    "fake amazon — SUSP": "http://amazon-security-check.ml/signin",
    "IP phishing — SUSP": "http://103.45.22.11/secure/paypal",
}


def cyber_css() -> None:
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;600&family=Orbitron:wght@500;700&display=swap');
        .stApp {
            background: #05080f;
            background-image:
                linear-gradient(rgba(0,255,157,0.03) 1px, transparent 1px),
                linear-gradient(90deg, rgba(0,255,157,0.03) 1px, transparent 1px);
            background-size: 32px 32px;
        }
        h1,h2,h3 { font-family: 'Orbitron', sans-serif !important; color: #e2e8f0 !important; }
        div[data-testid="stSidebar"] { background: #0a1018; border-right: 1px solid #1e293b; }
        .stTextInput input {
            background: #0f172a !important; border: 1px solid #334155 !important;
            color: #00ff9d !important; font-family: 'JetBrains Mono', monospace !important;
        }
        .stButton > button[kind="primary"] {
            background: linear-gradient(90deg, #00ff9d, #00d4ff) !important;
            color: #05080f !important; font-family: 'Orbitron', sans-serif !important;
            font-weight: 700 !important; border: none !important;
        }
        .login-box {
            max-width: 400px; margin: 2rem auto; padding: 2rem;
            background: rgba(15,23,42,0.9); border: 1px solid #00ff9d44; border-radius: 16px;
        }
        .login-title {
            font-family: 'Orbitron', sans-serif; font-size: 1.6rem; text-align: center;
            background: linear-gradient(90deg, #00ff9d, #00d4ff);
            -webkit-background-clip: text; -webkit-text-fill-color: transparent;
        }
        .hero-tech {
            padding: 1.25rem 1.5rem; border-radius: 12px; border: 1px solid #00ff9d33;
            background: linear-gradient(135deg, rgba(0,255,157,0.08), transparent);
            margin-bottom: 1.25rem;
        }
        .stat-card {
            background: rgba(15,23,42,0.9); border: 1px solid #1e293b; border-radius: 10px;
            padding: 0.9rem; text-align: center;
        }
        .stat-card .val { font-family: 'Orbitron', sans-serif; font-size: 1.4rem; color: #00ff9d; font-weight: 700; }
        .stat-card .lbl { font-family: 'JetBrains Mono', monospace; font-size: 0.65rem; color: #64748b; }
        .verdict-bad {
            border: 2px solid #ef4444; background: rgba(239,68,68,0.1);
            border-radius: 12px; padding: 1.25rem; text-align: center;
        }
        .verdict-ok {
            border: 2px solid #00ff9d; background: rgba(0,255,157,0.08);
            border-radius: 12px; padding: 1.25rem; text-align: center;
        }
        .verdict-bad h2 { color: #f87171 !important; margin: 0; font-family: 'Orbitron' !important; }
        .verdict-ok h2 { color: #00ff9d !important; margin: 0; font-family: 'Orbitron' !important; }
        .terminal {
            background: #020617; border: 1px solid #334155; border-radius: 8px;
            padding: 0.75rem; font-family: 'JetBrains Mono', monospace;
            font-size: 0.72rem; color: #00ff9d; max-height: 200px; overflow-y: auto;
        }
        .user-badge {
            background: #1e293b; border: 1px solid #334155; border-radius: 8px;
            padding: 0.6rem; font-family: 'JetBrains Mono', monospace; font-size: 0.78rem;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


@st.cache_resource
def get_model():
    if not MODEL_PATH.exists():
        return None
    try:
        return load_url_model(MODEL_PATH)
    except ValueError as exc:
        st.cache_resource.clear()
        raise exc


@st.cache_data
def get_metrics() -> dict:
    if METRICS_PATH.exists():
        with open(METRICS_PATH, encoding="utf-8") as f:
            return json.load(f)
    return {}


@st.cache_data
def get_insights() -> dict:
    if INSIGHTS_PATH.exists():
        with open(INSIGHTS_PATH, encoding="utf-8") as f:
            return json.load(f)
    return {}


@st.cache_data
def get_dataset() -> pd.DataFrame:
    return load_dataset()


def rule_checks(url: str) -> list[str]:
    d = dict(zip(FEATURE_NAMES, extract_url_features(url)))
    notes = []
    if d["has_at_symbol"]:
        notes.append("CRITICAL: @ in URL")
    if d["uses_ip_host"]:
        notes.append("CRITICAL: IP-based host")
    if d["suspicious_tld"]:
        notes.append("WARN: risky TLD")
    if not d["has_https"]:
        notes.append("WARN: no HTTPS")
    if d["brand_impersonation_score"] > 0:
        notes.append("WARN: brand impersonation")
    if d["has_login_keyword"] or d["has_verify_keyword"]:
        notes.append("WARN: login/verify keywords")
    return notes or ["INFO: no rule triggers"]


def show_verdict(label: str, url: str) -> None:
    if label == "SUSPICIOUS":
        st.markdown(
            f'<div class="verdict-bad"><h2>⚠ {label}</h2><p style="color:#fca5a5">{url}</p></div>',
            unsafe_allow_html=True,
        )
    else:
        st.markdown(
            f'<div class="verdict-ok"><h2>✓ {label}</h2><p style="color:#6ee7b7">{url}</p></div>',
            unsafe_allow_html=True,
        )


def render_login() -> None:
    st.markdown(
        f'<div class="login-box"><div class="login-title">⬡ {APP_TITLE}</div>'
        f'<p style="text-align:center;color:#64748b;font-size:0.8rem;">{APP_TAGLINE}</p></div>',
        unsafe_allow_html=True,
    )
    _, col, _ = st.columns([1, 1.1, 1])
    with col:
        user = st.text_input("USER_ID", placeholder="admin")
        pwd = st.text_input("ACCESS_KEY", type="password", placeholder="password")
        if st.button("AUTHENTICATE", type="primary", use_container_width=True):
            if login(user, pwd):
                st.rerun()
            else:
                st.error("ACCESS DENIED")
        with st.expander("Demo logins"):
            for uid, data in DEMO_USERS.items():
                st.code(f"{uid} / {data['password']}")


def sidebar() -> str:
    with st.sidebar:
        st.markdown(
            f"""<div class="user-badge">
            <b style="color:#00ff9d">● ONLINE</b><br>
            {st.session_state.user_name}<br>
            <span style="color:#64748b">{st.session_state.user_role}</span>
            </div>""",
            unsafe_allow_html=True,
        )
        st.markdown("---")
        page = st.radio(
            "MODULES",
            ["⌂ Command Center", "◎ URL Scanner", "◈ Analytics", "▤ Dataset", "⚙ Profile"],
            label_visibility="collapsed",
        )
        st.markdown("---")
        st.caption("ML: URL Logistic Regression")
        st.caption(f"Features: {len(FEATURE_NAMES)} numeric")
        if st.button("LOGOUT", use_container_width=True):
            logout()
            st.rerun()
    return page


def page_command(model, metrics: dict, df: pd.DataFrame) -> None:
    st.markdown(
        f'<div class="hero-tech"><h1 style="margin:0">⬡ COMMAND CENTER</h1>'
        f'<p style="margin:0.3rem 0 0;font-size:0.8rem;color:#64748b">{APP_TAGLINE}</p></div>',
        unsafe_allow_html=True,
    )
    s = metrics.get("samples", {})
    cols = st.columns(5)
    for col, val, lbl in zip(
        cols,
        [s.get("total", len(df)), s.get("legitimate", 0), s.get("suspicious", 0),
         f"{metrics.get('accuracy', 0):.0%}", f"{metrics.get('f1', 0):.0%}"],
        ["URLS", "LEGIT", "SUSP", "ACC", "F1"],
    ):
        col.markdown(
            f'<div class="stat-card"><div class="val">{val}</div><div class="lbl">{lbl}</div></div>',
            unsafe_allow_html=True,
        )

    left, right = st.columns([1.2, 0.8])
    with left:
        st.markdown("#### Quick scan")
        q = st.text_input("URL", key="qscan", placeholder="https://www.google.com")
        if st.button("RUN SCAN", key="btn_qscan"):
            if q.strip():
                url = normalize_url(q)
                try:
                    proba, threat, label = predict_url(model, url)
                    add_scan(url, label, threat)
                    st.session_state.last = (url, label, proba, threat)
                except Exception as exc:
                    st.error(str(exc))
        if "last" in st.session_state:
            url, label, proba, threat = st.session_state.last
            show_verdict(label, url)
            st.progress(min(proba, 1.0))
            st.caption(f"Threat: {threat}/100")
    with right:
        st.markdown("#### Activity log")
        logs = st.session_state.activity_log[:10] or ["[--:--:--] idle"]
        st.markdown('<div class="terminal">' + "<br>".join(logs) + "</div>", unsafe_allow_html=True)

    if st.session_state.scan_history:
        st.markdown("#### Recent scans")
        st.dataframe(pd.DataFrame(st.session_state.scan_history), hide_index=True, use_container_width=True)


def page_scanner(model) -> None:
    st.markdown("### ◎ URL SCANNER")
    c1, c2 = st.columns([2, 1])
    with c2:
        pick = st.selectbox("Sample", ["—"] + list(SAMPLE_URLS.keys()))
    with c1:
        url_in = st.text_input("TARGET URL", value=SAMPLE_URLS.get(pick, "") if pick != "—" else "")
    if st.button("EXECUTE ANALYSIS", type="primary", use_container_width=True):
        url = normalize_url(url_in)
        if not url or url == "https://":
            st.warning("Enter a valid URL")
            return
        try:
            proba, threat, label = predict_url(model, url)
            add_scan(url, label, threat)
            a, b = st.columns(2)
            with a:
                show_verdict(label, url)
            with b:
                st.metric("THREAT", f"{threat}/100")
                st.progress(min(proba, 1.0))
            st.markdown("#### Alerts")
            for n in rule_checks(url):
                st.write(f"• {n}")
            st.markdown("#### ML feature impact")
            for name, raw, imp in explain_url(model, url):
                st.write(f"`{name}` = {raw:.1f} → {imp:+.3f}")
        except Exception as exc:
            st.error(str(exc))


def page_analytics(metrics: dict, insights: dict, df: pd.DataFrame) -> None:
    st.markdown("### ◈ ANALYTICS")
    c1, c2 = st.columns(2)
    with c1:
        ch = df["label"].value_counts().reset_index()
        ch.columns = ["label", "count"]
        st.bar_chart(ch, x="label", y="count")
    with c2:
        perf = pd.DataFrame({
            "metric": ["Precision", "Recall", "F1", "Accuracy"],
            "score": [metrics.get(k, 0) for k in ("precision", "recall", "f1", "accuracy")],
        })
        st.bar_chart(perf, x="metric", y="score")
    with st.expander("Report"):
        st.code(metrics.get("report", "Run train_model.py"), language="text")


def page_dataset(df: pd.DataFrame) -> None:
    st.markdown("### ▤ DATASET")
    labels = st.multiselect("Filter", ["legitimate", "suspicious"], default=["legitimate", "suspicious"])
    q = st.text_input("Search")
    view = df[df["label"].isin(labels)]
    if q.strip():
        view = view[view["url"].str.contains(q.strip(), case=False, na=False)]
    st.dataframe(view, use_container_width=True, hide_index=True, height=380)


def page_profile() -> None:
    st.markdown("### ⚙ PROFILE")
    st.write(f"**Name:** {st.session_state.user_name}")
    st.write(f"**ID:** `{st.session_state.username}`")
    st.write(f"**Role:** {st.session_state.user_role}")


def main() -> None:
    st.set_page_config(page_title=APP_TITLE, page_icon="🛡️", layout="wide")
    cyber_css()
    init_session()

    if not st.session_state.authenticated:
        render_login()
        st.stop()

    page = sidebar()

    if not MODEL_PATH.exists():
        st.error("Model missing. Run in terminal: `python train_model.py`")
        st.stop()

    try:
        model = get_model()
    except ValueError as exc:
        st.error(str(exc))
        st.code("del models\\url_model.pkl\npython train_model.py", language="text")
        st.stop()

    if model is None:
        st.error("Could not load model.")
        st.stop()

    metrics = get_metrics()
    insights = get_insights()
    try:
        df = get_dataset()
    except Exception as exc:
        st.error(f"Dataset error: {exc}")
        st.stop()

    if page.startswith("⌂"):
        page_command(model, metrics, df)
    elif page.startswith("◎"):
        page_scanner(model)
    elif page.startswith("◈"):
        page_analytics(metrics, insights, df)
    elif page.startswith("▤"):
        page_dataset(df)
    else:
        page_profile()


if __name__ == "__main__":
    main()
