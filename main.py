"""FastAPI backend for the Sentiment Dashboard.

Endpoints
---------
GET  /analyze_reviews   : classify every review in data/sample_reviews.csv with a
                          Hugging Face sentiment model and return date/text/sentiment/score.
POST /analyze_contract  : extract sentences containing named entities (parties, dates,
                          money, organizations) from an uploaded PDF using spaCy.
"""
from pathlib import Path

import fitz  # PyMuPDF
import pandas as pd
import spacy
from fastapi import FastAPI, File, UploadFile
from transformers import pipeline

REVIEWS_CSV = Path(__file__).parent / "data" / "sample_reviews.csv"

app = FastAPI(title="Sentiment Dashboard API")
nlp = spacy.load("en_core_web_sm")
sentiment = pipeline("sentiment-analysis", model="distilbert-base-uncased-finetuned-sst-2-english")


@app.get("/analyze_reviews")
def analyze_reviews():
    df = pd.read_csv(REVIEWS_CSV)
    preds = sentiment(df["review"].tolist(), truncation=True)
    df["sentiment"] = [p["label"].lower() for p in preds]
    df["score"] = [round(p["score"], 4) for p in preds]
    return df.to_dict(orient="records")


def extract_text_from_pdf(file_bytes: bytes) -> str:
    with fitz.open(stream=file_bytes, filetype="pdf") as doc:
        return "".join(page.get_text() for page in doc)


@app.post("/analyze_contract")
async def analyze_contract(file: UploadFile = File(...)):
    text = extract_text_from_pdf(await file.read())
    clauses = []
    for sent in nlp(text).sents:
        entities = [(ent.text, ent.label_) for ent in sent.ents]
        if entities:
            clauses.append({"text": sent.text.strip(), "entities": entities})
    return {"clauses": clauses}
