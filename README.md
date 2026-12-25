# Telco Customer Churn Prediction API

End-to-end ML service built with Python 3.12, Scikit-learn, Flask, Gunicorn, and Docker on the IBM Telco Customer Churn dataset.

## Files
- app.py: Flask app with /, /health, and /predict endpoints
- models/model.pkl: Serialized LogisticRegression model (30 features)
- Dockerfile: Gunicorn container on port 8000
- requirements.txt: Python dependencies

## Run with Docker
docker build -t churn-api .
docker run -d --name churn-api -p 8000:8000 churn-api

## Endpoints
- GET /
- GET /health
- POST /predict
# my_ai_project
