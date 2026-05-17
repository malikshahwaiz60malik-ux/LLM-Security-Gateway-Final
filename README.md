# LLM Security Gateway Final Project

## Features

- Prompt Injection Detection
- Semantic ML Detection
- PII Masking
- Language Detection
- Policy Engine
- Logging System
- Evaluation Metrics

---

## Installation

```bash
py -m pip install -r requirements.txt
```

---

## Run Project

```bash
py -m uvicorn app.main:app --reload
```

---

## API Endpoint

POST:

```bash
http://127.0.0.1:8000/secure-chat
```

---

## Run Evaluation

```bash
py run_evaluation.py
```

---

## Technologies Used

- FastAPI
- Scikit-learn
- TF-IDF
- Logistic Regression
- Presidio
- Python