"""Simple session-based login for demo dashboard."""

from __future__ import annotations

import streamlit as st

from config import DEMO_USERS


def init_session() -> None:
    defaults = {
        "authenticated": False,
        "username": "",
        "user_name": "",
        "user_role": "",
        "scan_history": [],
        "activity_log": [],
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


def log_activity(message: str) -> None:
    from datetime import datetime

    entry = f"[{datetime.now().strftime('%H:%M:%S')}] {message}"
    st.session_state.activity_log.insert(0, entry)
    st.session_state.activity_log = st.session_state.activity_log[:25]


def login(username: str, password: str) -> bool:
    user = DEMO_USERS.get(username.strip().lower())
    if user and user["password"] == password:
        st.session_state.authenticated = True
        st.session_state.username = username.strip().lower()
        st.session_state.user_name = user["name"]
        st.session_state.user_role = user["role"]
        log_activity(f"LOGIN OK — user '{username}' authenticated")
        return True
    log_activity(f"LOGIN FAIL — attempt for '{username}'")
    return False


def logout() -> None:
    log_activity(f"LOGOUT — user '{st.session_state.username}'")
    st.session_state.authenticated = False
    st.session_state.username = ""
    st.session_state.user_name = ""
    st.session_state.user_role = ""


def add_scan(url: str, label: str, score: int) -> None:
    from datetime import datetime

    st.session_state.scan_history.insert(
        0,
        {
            "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "url": url[:80],
            "label": label,
            "score": score,
        },
    )
    st.session_state.scan_history = st.session_state.scan_history[:20]
    log_activity(f"SCAN — {label} ({score}%) → {url[:50]}")
