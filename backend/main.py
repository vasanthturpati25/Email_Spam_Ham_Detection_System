from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import joblib
from gmail_fetcher import fetch_emails

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

model = joblib.load("model/spam_model.pkl")
vectorizer = joblib.load("model/vectorizer.pkl")


class EmailText(BaseModel):
    text: str


@app.post("/predict")
def predict_email(data: EmailText):
    vec = vectorizer.transform([data.text])
    pred = model.predict(vec)[0]

    return {"prediction": pred, "confidence": 99.0}


@app.get("/scan_gmail")
def scan_gmail(limit: int = 5):
    emails = fetch_emails("INBOX", limit)
    results = []

    for e in emails:
        vec = vectorizer.transform([e["body"]])
        pred = model.predict(vec)[0]

        results.append({
            "subject": e["subject"],
            "prediction": pred,
            "confidence": 99.0,
            "body": e["body"][:300] + "..."
        })

    return results
