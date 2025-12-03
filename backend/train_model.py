import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.svm import LinearSVC
import joblib
import os

def train_model():

    df = pd.read_csv("spamhamcollection.csv")  # must contain text,label

    X = df["text"]
    y = df["label"]

    vectorizer = TfidfVectorizer(
        stop_words="english",
        ngram_range=(1, 2),
        max_df=0.9,
        min_df=2
    )

    X_vec = vectorizer.fit_transform(X)

    model = LinearSVC()
    model.fit(X_vec, y)

    os.makedirs("model", exist_ok=True)
    joblib.dump(model, "model/spam_model.pkl")
    joblib.dump(vectorizer, "model/vectorizer.pkl")

    print("Model trained and saved!")


if __name__ == "__main__":
    train_model()
