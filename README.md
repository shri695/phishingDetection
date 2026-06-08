<div align="center">

# 🛡️ PHISH-SHIELD

### AI-Powered URL Threat Detection Dashboard

[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://streamlit.io)
[![Scikit-learn](https://img.shields.io/badge/Scikit--learn-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white)](https://scikit-learn.org)
[![Machine Learning](https://img.shields.io/badge/ML-Logistic_Regression-8B5CF6?style=for-the-badge)](https://github.com/shri695/phishingDetection)

**Real-time phishing URL detection with an interactive cyber-themed dashboard, authentication, analytics, and scan history.**

**Topics:** `python` `machine-learning` `streamlit` `cybersecurity` `phishing-detection` `scikit-learn`

[Features](#-features) · [Tech Stack](#-tech-stack) · [Installation](#-installation) · [Usage](#-usage) · [Screenshots](#-screenshots)

</div>

---

## 📌 Overview

**PHISH-SHIELD** is a machine learning-powered cybersecurity application that classifies URLs as **legitimate** or **suspicious/phishing**. It extracts **19 URL-based features**, trains a **Logistic Regression** model, and presents results through a polished **Streamlit dashboard** with role-based login and threat analytics.

Built as a full-stack ML project covering data preprocessing, model training, API-ready inference utilities, and user-facing dashboard design.

---

## ✨ Features

| Module | Description |
|--------|-------------|
| 🔐 **Authentication** | Role-based login (Admin, Analyst, Viewer) with session management |
| 🎯 **Command Center** | KPIs, quick scan, activity terminal, and scan history |
| 🔍 **URL Scanner** | Full URL analysis with feature breakdown and threat verdict |
| 📊 **Analytics** | Charts, model metrics, and classification insights |
| 📁 **Dataset Explorer** | Browse and inspect labeled URL dataset |
| 👤 **User Profile** | User info and demo password management |

---

## 🛠 Tech Stack

| Layer | Technologies |
|-------|-------------|
| **Frontend / UI** | Streamlit, Custom CSS, Session-based Auth UI |
| **ML** | Scikit-learn, Logistic Regression, Joblib |
| **Data** | Pandas, NumPy, CSV Dataset |
| **Backend Logic** | Python, Feature Engineering, Model Inference |
| **Security** | Session authentication, role-based access |

---

## 🚀 Installation

### Prerequisites
- Python 3.10+
- pip

### Steps

```bash
# Clone the repository
git clone https://github.com/shri695/phishingDetection.git
cd phishingDetection

# Install dependencies
pip install -r requirements.txt

# Train the ML model (first time only)
python train_model.py

# Launch the dashboard
streamlit run app.py
```

Open **http://localhost:8501** in your browser.

---

## 🔑 Demo Login Credentials

| User ID | Password | Role |
|---------|----------|------|
| `admin` | `admin123` | Administrator |
| `analyst` | `scan123` | Analyst |
| `demo` | `demo` | Viewer |

---

## 📖 Usage

1. **Login** with any demo account above
2. Navigate to **URL Scanner** and enter a URL (or use sample URLs)
3. View **threat verdict**, feature analysis, and confidence breakdown
4. Check **Analytics** for model performance metrics
5. Review past scans in **Scan History**

### Sample URLs to Test

| Label | Example URL |
|-------|-------------|
| ✅ Legitimate | `https://www.google.com` |
| ✅ Legitimate | `https://www.github.com` |
| ⚠️ Suspicious | `https://paytm-secure-login-free.xyz` |
| ⚠️ Suspicious | `http://amazon-security-check.ml/signin` |

---

## 📂 Project Structure

```
phishingDetection/
├── app.py              # Main Streamlit dashboard + UI
├── auth.py             # Session login/logout logic
├── config.py           # App config and demo users
├── url_features.py     # 19 URL feature extractors
├── preprocess.py       # Data loading and normalization
├── model_utils.py      # Model loading, prediction, explainability
├── train_model.py      # ML model training pipeline
├── requirements.txt    # Python dependencies
├── dataset/
│   └── url_dataset.csv # Labeled URL dataset
└── models/
    ├── url_model.pkl   # Trained classifier
    └── metrics.json    # Model performance metrics
```

---

## 🧠 ML Pipeline

1. **Feature Extraction** — 19 URL-based features (length, special chars, IP usage, HTTPS, etc.)
2. **Preprocessing** — URL normalization and dataset loading
3. **Training** — Logistic Regression on labeled dataset
4. **Inference** — Real-time prediction with explainable feature breakdown
5. **Dashboard** — Visual threat reporting for end users

---

## 📊 Dataset

`dataset/url_dataset.csv` contains:
- `url` — Full URL string
- `label` — `legitimate` or `suspicious`

---

## 📸 Screenshots

> Add screenshots after running `streamlit run app.py`.
> Save images in `screenshots/` and update paths below.

```markdown
![Login Dashboard](./screenshots/login.png)
![URL Scanner](./screenshots/scanner.png)
![Analytics](./screenshots/analytics.png)
```

---

## 👩‍💻 Author

**Shrilakshmi Doijode**

- GitHub: [@shri695](https://github.com/shri695)
- LinkedIn: [shrilakshmidoijode](https://linkedin.com/in/shrilakshmidoijode)
- Email: shrilakshmidoijode1@gmail.com

---

<div align="center">

⭐ If you found this project useful, consider giving it a star!

</div>
