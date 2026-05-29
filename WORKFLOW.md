# PHISH-SHIELD — Project Workflow (Simple Guide)

## What this project does (one line)

You enter a **URL** → the system checks it → shows **LEGITIMATE** or **SUSPICIOUS** with a **threat score**.

---

## All files in the project

| File / folder | Simple job |
|---------------|------------|
| `dataset/url_dataset.csv` | Your data — URLs with labels (legitimate / suspicious) |
| `preprocess.py` | Reads and cleans the CSV |
| `url_features.py` | Converts each URL into numbers (19 features) |
| `train_model.py` | Trains the ML model and saves it |
| `model_utils.py` | Checks model and predicts safely |
| `config.py` | Demo login usernames and passwords |
| `auth.py` | Login, logout, scan history, activity log |
| `app.py` | Website dashboard (what you see in browser) |
| `requirements.txt` | List of libraries to install |
| `README.md` | How to run the project |
| `models/url_model.pkl` | Trained model (created after training) |
| `models/metrics.json` | Accuracy, F1, etc. (created after training) |
| `models/insights.json` | Important features (created after training) |

---

## Big picture (3 parts)

```text
PART 1 — DATA       →  url_dataset.csv
PART 2 — TRAINING   →  train_model.py (+ helper .py files)
PART 3 — DASHBOARD  →  app.py (Streamlit)
```

---

## Libraries used

| Library | Used in | Job |
|---------|---------|-----|
| **pandas** | preprocess.py, app.py | Read CSV, show tables |
| **numpy** | url_features.py | Number arrays |
| **scikit-learn** | train_model.py | Machine learning (train & predict) |
| **joblib** | train_model.py, model_utils.py | Save and load model file |
| **streamlit** | app.py | Web dashboard UI |

**Install once:**

```powershell
pip install -r requirements.txt
```

---

## STEP 0 — Install libraries (one time only)

**File used:** `requirements.txt`

**Command:**

```powershell
pip install -r requirements.txt
```

**What happens:** Python installs pandas, numpy, scikit-learn, streamlit, and joblib.

---

## STEP 1 — The dataset

**File:** `dataset/url_dataset.csv`

**Columns:**

| Column | Example | Meaning |
|--------|---------|---------|
| `url` | `https://www.google.com` | The website link |
| `label` | `legitimate` | Safe / real site |
| `label` | `suspicious` | Phishing / fake site |

**Examples in your data:**

- `https://www.google.com` → **legitimate**
- `https://paytm-secure-login-free.xyz` → **suspicious**

This is a **custom dataset** made for your project.

---

## STEP 2 — Load and clean data

**File:** `preprocess.py`

**What it does:**

1. Opens `url_dataset.csv`
2. Removes empty rows
3. Adds `https://` if the URL does not have it
4. Converts label to a number: legitimate = 0, suspicious = 1

**Main function:** `load_dataset()`

---

## STEP 3 — Convert URL to numbers

**File:** `url_features.py`

**What it does:**  
Takes one URL and creates **19 numbers** (features), for example:

- URL length
- Number of dots (`.`)
- Has HTTPS or not
- Uses IP address or not
- Suspicious domain ending (`.xyz`, `.tk`, etc.)
- Contains words like `login`, `verify`, `bank`

**Main functions:** `extract_url_features()`, `extract_batch()`

**Why:** Machine learning only understands numbers, not raw URL text.

---

## STEP 4 — Train the model

**File:** `train_model.py`

**What it does (in order):**

1. Uses `preprocess.py` → loads all URLs from CSV
2. Uses `url_features.py` → converts every URL to 19 numbers
3. Splits data: 80% for training, 20% for testing
4. Builds a pipeline:
   - **StandardScaler** → scales the numbers
   - **Logistic Regression** → learns legitimate vs suspicious
5. Trains on training data
6. Tests on test data
7. Saves these files:

| Saved file | What it is |
|------------|------------|
| `models/url_model.pkl` | The trained model (the "brain") |
| `models/metrics.json` | Accuracy, precision, recall, F1 score |
| `models/insights.json` | Which features matter most |

**Command:**

```powershell
python train_model.py
```

**Run again when:** You add new URLs to the CSV.

---

## STEP 5 — Open the dashboard

**File:** `app.py`

**Command:**

```powershell
streamlit run app.py
```

**What opens:** Browser at `http://localhost:8501`

---

## STEP 6 — User logs in

**Files:** `app.py` + `auth.py` + `config.py`

**Flow:**

1. User sees the login screen (`app.py`)
2. User enters username and password
3. `auth.py` checks password using `config.py`
4. If correct → user enters the dashboard
5. If wrong → "Access denied"

**Demo login accounts (`config.py`):**

| User ID | Password | Role |
|---------|----------|------|
| admin | admin123 | Administrator |
| analyst | scan123 | Analyst |
| demo | demo | Viewer |

---

## STEP 7 — User scans a URL (main feature)

**Files used:**  
`app.py` → `model_utils.py` → `url_features.py` → `models/url_model.pkl`

**Flow:**

```text
User types URL in the website (app.py)
        ↓
preprocess.py → cleans the URL (add https, etc.)
        ↓
url_features.py → URL becomes 19 numbers
        ↓
model_utils.py → loads url_model.pkl
        ↓
StandardScaler → scales the numbers
        ↓
Logistic Regression → predicts legitimate or suspicious
        ↓
Returns: probability + threat score (0–100) + label
        ↓
app.py → shows result on screen
        ↓
auth.py → saves scan in history and activity log
```

---

## STEP 8 — Show explanation to user

**Files:** `app.py`, `model_utils.py`, `url_features.py`

**What the user sees:**

- **Rule alerts** — e.g. "No HTTPS", "Suspicious TLD" (from `url_features.py`)
- **ML feature impact** — which numbers pushed the result toward suspicious (from `model_utils.explain_url()`)

---

## STEP 9 — Dashboard pages

| Page | Files used | What it shows |
|------|------------|----------------|
| Command Center | app.py, metrics.json, CSV | Quick scan, stats, activity log, recent scans |
| URL Scanner | app.py, model_utils.py | Full URL analysis |
| Analytics | app.py, metrics.json, insights.json | Charts and model performance |
| Dataset | app.py, preprocess.py, CSV | Browse all URLs in the dataset |
| Profile | app.py, auth.py | Logged-in user information |
| Logout | auth.py | Ends the session |

---

## Full workflow diagram (for PPT / report)

```text
┌─────────────────────────────────────────────────────────┐
│  dataset/url_dataset.csv  (URLs + labels)               │
└──────────────────────────┬──────────────────────────────┘
                           ↓
┌─────────────────────────────────────────────────────────┐
│  preprocess.py          → clean & load data             │
└──────────────────────────┬──────────────────────────────┘
                           ↓
┌─────────────────────────────────────────────────────────┐
│  url_features.py        → URL → 19 numbers              │
└──────────────────────────┬──────────────────────────────┘
                           ↓
┌─────────────────────────────────────────────────────────┐
│  train_model.py         → Logistic Regression training  │
└──────────────────────────┬──────────────────────────────┘
                           ↓
┌─────────────────────────────────────────────────────────┐
│  models/url_model.pkl   → saved trained model           │
│  models/metrics.json    → accuracy, F1, etc.            │
└──────────────────────────┬──────────────────────────────┘
                           ↓
┌─────────────────────────────────────────────────────────┐
│  app.py (Streamlit)     → user opens website            │
│  config.py + auth.py    → login system                  │
│  model_utils.py         → predict new URL               │
└──────────────────────────┬──────────────────────────────┘
                           ↓
                    RESULT ON SCREEN
              LEGITIMATE  or  SUSPICIOUS
                   + threat score
```

---

## Commands to run (in order)

```powershell
cd c:\Users\Asus\Downloads\project\Phishing

# Step 1 — Install libraries (first time only)
pip install -r requirements.txt

# Step 2 — Train model (after dataset changes)
python train_model.py

# Step 3 — Start dashboard
streamlit run app.py
```

---

## Algorithm (simple explanation)

| Item | Detail |
|------|--------|
| **Algorithm** | Logistic Regression |
| **Input** | 19 URL features (numbers) |
| **Output** | Legitimate (0) or Suspicious (1) |
| **UI** | Streamlit web dashboard |
| **Login** | Session-based demo login (no database) |

---

## 30-second viva answer

> We built a custom CSV of legitimate and suspicious URLs. `preprocess.py` loads the data. `url_features.py` converts each URL into 19 numeric features. `train_model.py` trains a Logistic Regression model and saves it as `url_model.pkl`. `app.py` is a Streamlit dashboard with login. When the user enters a URL, `model_utils.py` extracts features, runs the model, and displays whether the URL is legitimate or suspicious along with a threat score.

---

## Common problems

| Problem | Fix |
|---------|-----|
| Model not found | Run `python train_model.py` |
| Wrong model error (numpy .lower) | Delete `models/url_model.pkl`, run `python train_model.py` again |
| Login fails | Use admin / admin123 |
| Low accuracy | Add more URLs to `url_dataset.csv` and retrain |

---

*PHISH-SHIELD — URL Threat Detection Project*
