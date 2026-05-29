"""App configuration — demo login accounts."""

DEMO_USERS = {
    "admin": {
        "password": "admin123",
        "name": "System Admin",
        "role": "Administrator",
    },
    "analyst": {
        "password": "scan123",
        "name": "Security Analyst",
        "role": "Analyst",
    },
    "demo": {
        "password": "demo",
        "name": "Demo User",
        "role": "Viewer",
    },
}

APP_TITLE = "PHISH-SHIELD"
APP_TAGLINE = "URL Threat Detection Console"
