# 📊 Review Sentiment Dashboard & Contract Entity Analyzer

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?logo=streamlit&logoColor=white)
![Hugging Face](https://img.shields.io/badge/🤗%20DistilBERT-SST--2-FFD21E)
![spaCy](https://img.shields.io/badge/spaCy-NER-09A3D5)

A two-tier NLP app. A **FastAPI** backend serves transformer-based sentiment analysis and spaCy entity extraction, and a **Streamlit + Plotly** dashboard visualizes sentiment over time.

## Features

- **`GET /analyze_reviews`**: classifies product reviews with `distilbert-base-uncased-finetuned-sst-2-english` and returns date, text, sentiment and confidence.
- **Dashboard** (`streamlit.py`): review table, **sentiment trend over time** (line chart) and **sentiment distribution** (pie chart).
- **`POST /analyze_contract`**: upload a PDF contract and get back the sentences that contain named entities (organizations, dates, money, people), as a first pass at clause extraction.

`data/sample_reviews.csv` is a small illustrative sample. Replace it with your own reviews (`date,review` columns).

## Run

```bash
pip install -r requirements.txt
python -m spacy download en_core_web_sm
uvicorn main:app --reload        # API: http://localhost:8000/docs
streamlit run streamlit.py       # dashboard
```

## Architecture

```
reviews CSV ─► FastAPI /analyze_reviews ─► DistilBERT SST-2 ─► JSON ─► Streamlit + Plotly charts
PDF ─► FastAPI /analyze_contract ─► PyMuPDF text ─► spaCy NER ─► entity-bearing clauses
```

## Author

**Ahmed Ashraf AbdelTawab**, AI Engineer · [LinkedIn](https://www.linkedin.com/in/ahmed-ashraf-aa00b5304) · [Kaggle](https://www.kaggle.com/ahmedashraf299)

MIT License.
