# PHISH-SHIELD — URL Threat Detection Dashboard

Cyber-style dashboard with **login**, **URL scanner**, **analytics**, **dataset explorer**, and **activity log**.

## Run

```powershell
cd c:\Users\Asus\Downloads\project\Phishing
pip install -r requirements.txt
python train_model.py
streamlit run app.py
```

Open: **http://localhost:8501**

## Demo login

| User ID | Password | Role |
|---------|----------|------|
| `admin` | `admin123` | Administrator |
| `analyst` | `scan123` | Analyst |
| `demo` | `demo` | Viewer |

## Dashboard modules

1. **Command Center** — KPIs, quick scan, activity terminal, scan history  
2. **URL Scanner** — full analysis + threat breakdown  
3. **Analytics** — charts + model metrics  
4. **Dataset** — browse `url_dataset.csv`  
5. **Profile** — user info + demo password change  

## Files

```text
Phishing/
├── app.py              # Dashboard + login UI
├── auth.py             # Session login/logout
├── config.py           # Demo users
├── url_features.py
├── preprocess.py
├── train_model.py
├── dataset/url_dataset.csv
└── models/url_model.pkl
```

## Dataset

`dataset/url_dataset.csv` — columns: `url`, `label` (`legitimate` | `suspicious`)

Examples: `https://www.google.com` · `https://paytm-secure-login-free.xyz`
