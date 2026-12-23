# Telco Customer Churn API (Flask + Docker)

IBM Telco Customer Churn dataseti asosida o'qitilgan modelni Flask API (8000-port) va Docker orqali ishga tushirish loyihasi.

## Ishga tushirish (Docker)
docker build -t churn-api .
docker run -d --name churn-api -p 8000:8000 churn-api

## Endpointlar
- GET / — API holati
- GET /health — sog'lomlik tekshiruvi
- POST /predict — JSON (records yoki bitta obyekt) bo'yicha bashorat
