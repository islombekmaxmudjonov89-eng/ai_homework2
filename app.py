import os
import pickle
import pandas as pd
from flask import Flask, jsonify, request

app = Flask(__name__)

MODEL_PATH = os.getenv("MODEL_PATH", "models/model.pkl")

with open(MODEL_PATH, "rb") as f:
    model = pickle.load(f)


@app.get("/")
def index():
    return jsonify({
        "message": "Churn API ishlayapti",
        "endpoints": ["/health", "/predict"],
    })


@app.get("/health")
def health():
    return jsonify({"status": "ok", "model_path": MODEL_PATH})


@app.post("/predict")
def predict():
    payload = request.get_json(silent=True)
    if not payload:
        return jsonify({"error": "JSON ma'lumot yuboring"}), 400

    # Bitta obyekt yoki obyektlar ro'yxatini qo'llab-quvvatlash
    records = payload["records"] if isinstance(payload, dict) and "records" in payload else [payload]

    try:
        df = pd.DataFrame(records)
        preds = model.predict(df).tolist()

        result = {"predictions": preds}
        if hasattr(model, "predict_proba"):
            result["probabilities"] = model.predict_proba(df).tolist()

        return jsonify(result)
    except Exception as e:
        return jsonify({"error": str(e)}), 400


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)