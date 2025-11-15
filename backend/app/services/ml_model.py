import pandas as pd
from sqlalchemy.orm import Session
from app.data.database import SessionLocal
from app.models import TickerAggregates
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, roc_auc_score, confusion_matrix, precision_recall_fscore_support
import joblib
import os

MODEL_DIR = "models"
MODEL_PATH = os.path.join(MODEL_DIR, "model.pkl")
METRICS_PATH = os.path.join(MODEL_DIR, "metrics.json")

def train_model():
    db: Session = SessionLocal()
    try:
        data = pd.read_sql(db.query(TickerAggregates).statement, db.bind)

        if data.empty or data.shape[0] < 10:
            print("Not enough data to train model.")
            return

        # Feature engineering
        data['target'] = (data['return_1d'] > 0).astype(int)
        features = ['avg_sentiment', 'pos_share', 'neg_share', 'article_count']

        X = data[features]
        y = data['target']

        # Time-based split
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, shuffle=False)

        # Train model
        model = RandomForestClassifier(n_estimators=100, random_state=42)
        model.fit(X_train, y_train)

        # Evaluate model
        y_pred = model.predict(X_test)
        y_proba = model.predict_proba(X_test)[:, 1]

        accuracy = accuracy_score(y_test, y_pred)
        roc_auc = roc_auc_score(y_test, y_proba)
        conf_matrix = confusion_matrix(y_test, y_pred).tolist()
        precision, recall, f1, _ = precision_recall_fscore_support(y_test, y_pred, average='binary')

        metrics = {
            "accuracy": accuracy,
            "roc_auc": roc_auc,
            "confusion_matrix": conf_matrix,
            "precision": precision,
            "recall": recall,
            "f1_score": f1
        }

        # Save model and metrics
        os.makedirs(MODEL_DIR, exist_ok=True)
        joblib.dump(model, MODEL_PATH)
        pd.Series(metrics).to_json(METRICS_PATH)

        print(f"Model trained and saved. Accuracy: {accuracy:.2f}")

    finally:
        db.close()

def predict(ticker: str, date: str):
    # This is a placeholder for a prediction endpoint.
    # In a real application, you would fetch the latest features for the given ticker and date,
    # load the model, and return the prediction.
    if not os.path.exists(MODEL_PATH):
        return {"error": "Model not found. Train a model first."}

    model = joblib.load(MODEL_PATH)
    # You would need to fetch the features for the given ticker and date here
    # For now, we'll return a dummy prediction
    return {"prediction": "positive", "probability": 0.75}

def get_metrics():
    if not os.path.exists(METRICS_PATH):
        return {"error": "Metrics not found. Train a model first."}
    return pd.read_json(METRICS_PATH, typ='series').to_dict()

if __name__ == "__main__":
    train_model()
