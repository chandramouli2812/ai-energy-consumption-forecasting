````markdown
# AI-Based Energy Consumption Forecasting & Optimization System

## Project Overview
This repository contains a full-stack AI-driven energy analytics platform built with:

- Backend: Python + FastAPI
- Frontend: React
- ML Libraries: scikit-learn, Prophet, statsmodels, IsolationForest
- Data Source: CSV-based energy and climate datasets
- Deployment: Docker / Docker Compose

The platform is designed to forecast future energy consumption, detect anomalies, predict peak usage periods, generate optimization recommendations, and simulate energy-saving scenarios.

---

# Core Features

## 1. Energy Consumption Forecasting

The system forecasts future energy consumption using machine learning and time-series analysis techniques.

### Features
- Daily energy consumption forecasting
- Historical trend analysis
- Forecast horizons up to 30 days
- Time-series prediction support

### Supported Forecasting
- Next 24 Hours
- Next 7 Days
- Next 30 Days

### API Endpoint
```http
GET /forecast/?periods=<n>
```

### Response Format
```json
[
  {
    "ds": "2026-05-20",
    "yhat": 2450.22
  }
]
```

### Forecasting Methodology
- Uses Linear Regression on time-series consumption data
- Converts timestamps into numeric sequential features
- Predicts future energy consumption trends
- Includes forecast accuracy metrics:
  - RMSE
  - R² Score

---

## 2. Peak Usage Prediction

The system predicts peak energy consumption periods and identifies high-load usage windows.

### Features
- Detects peak energy usage hours
- Identifies maximum consumption periods
- Forecasts future peak usage

### Example Alerts
- "Expected peak consumption between 6 PM – 9 PM"
- "Device X may exceed normal energy threshold tomorrow"

### Peak Detection Logic
- Maximum energy consumption analysis
- Historical peak comparison
- Forecasted peak estimation

---

## 3. AI-Based Optimization Recommendations

The optimization engine generates intelligent recommendations to reduce energy waste.

### Recommendation Examples
- Shift heavy load devices to off-peak hours
- Enable automatic device shutdown during idle periods
- Reduce HVAC usage during low occupancy
- Balance operational loads efficiently

### API Endpoint
```http
GET /optimize/
```

### Optimization Strategy
- Compares average vs peak consumption
- Identifies inefficient usage periods
- Generates heuristic-based energy-saving suggestions

---

## 4. Consumption Anomaly Detection

The platform detects abnormal energy consumption behavior using machine learning.

### Features
- Sudden energy spike detection
- Faulty device behavior identification
- Unexpected night-time usage detection
- Sensor anomaly analysis

### ML Technique Used
- IsolationForest

### API Endpoint
```http
GET /anomaly/
```

### Detection Methodology
- Trains IsolationForest on historical consumption data
- Flags outliers as anomalies
- Returns anomalous energy records

---

## 5. Scenario Simulation System

The simulation engine estimates energy savings under different operational scenarios.

### Supported Simulations
- Energy reduction scenarios
- Device shutdown scenarios
- Load balancing simulations
- Consumption reduction analysis

### API Endpoint
```http
GET /simulation/?current_consumption=<value>&reduction_percent=<value>
```

### Example Response
```json
{
  "current_consumption": 5000,
  "reduction_percent": 20,
  "optimized_consumption": 4000,
  "energy_saved": 1000
}
```

---

## 6. Backend ML Integration

The backend uses a modular machine learning architecture.

### ML Modules
- Forecasting Engine
- Anomaly Detection Engine
- Optimization Engine
- Simulation Engine

### Backend Structure
```text
backend/app/models/
├── forecasting.py
├── anomaly.py
├── optimization.py
└── simulation.py
```

### Preprocessing Layer
```text
backend/app/services/preprocessing.py
```

### Features
- Data cleaning
- Missing value handling
- Column normalization
- Deduplication
- Time-series preprocessing

---

## 7. Advanced Analytics Dashboard

The frontend dashboard provides interactive analytics and visualizations.

### Dashboard Features
- Historical vs Predicted Consumption
- Forecast Trend Charts
- Anomaly Highlights
- Device Analytics
- Optimization Recommendations
- Forecast Accuracy Metrics

### Frontend Stack
- React
- Chart.js / Recharts
- Axios

---

# Data Files

## Primary Dataset
```text
backend/app/data/global_climate_energy_2020_2024.csv
```

Used for:
- Forecasting
- Anomaly Detection
- Optimization

## Sample Device Dataset
```text
backend/app/data/sample_energy.csv
```

Used for:
- Device analytics
- Insights API

---

# Architecture Overview

## System Architecture

```text
Frontend (React)
       |
       v
FastAPI Backend
       |
       +----------------------+
       |                      |
       v                      v
Forecasting Engine     Optimization Engine
       |                      |
       v                      v
Anomaly Detection      Simulation System
       |
       v
CSV Dataset Storage
```

---

# Backend Architecture

## Entry Point
```text
backend/app/main.py
```

### Features
- FastAPI application setup
- CORS configuration
- Router mounting

## Routes
```text
backend/app/routes/
```

Contains:
- Forecast routes
- Anomaly routes
- Optimization routes
- Simulation routes
- Upload routes
- Insights routes

## Models
```text
backend/app/models/
```

Contains:
- Forecasting models
- Optimization logic
- Simulation engine
- Anomaly detection models

---

# Frontend Architecture

## Main App
```text
frontend/src/App.js
```

## Components
```text
frontend/src/components/
```

Contains:
- Forecast charts
- Analytics widgets
- Dashboard panels

## API Services
```text
frontend/src/services/api.js
```

Handles:
- Backend API calls
- Axios integration

---

# API Documentation

## Health Check

### Endpoint
```http
GET /
```

### Response
```json
{
  "message": "API is running"
}
```

---

# Forecasting API

### Endpoint
```http
GET /forecast/?periods=<n>
```

### Parameters
| Parameter | Description |
|---|---|
| periods | Number of days to forecast |

---

# Anomaly Detection API

### Endpoint
```http
GET /anomaly/
```

### Features
- Detects abnormal consumption behavior
- Returns anomalous records

---

# Optimization API

### Endpoint
```http
GET /optimize/
```

### Features
- Returns AI-generated optimization recommendations

---

# Simulation API

### Endpoint
```http
GET /simulation/?current_consumption=<value>&reduction_percent=<value>
```

### Features
- Simulates consumption reduction scenarios
- Returns estimated energy savings

---

# Insights API

### Endpoint
```http
GET /insights/?periods=<n>
```

### Returns
- Historical consumption series
- Forecasted consumption series
- Accuracy metrics
- Anomaly highlights
- Device analytics
- Optimization recommendations

---

# Setup Instructions

# Backend Setup

## 1. Navigate to Backend
```bash
cd backend
```

## 2. Install Dependencies
```bash
pip install -r requirements.txt
```

## 3. Run FastAPI Server
```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

---

# Frontend Setup

## 1. Navigate to Frontend
```bash
cd frontend
```

## 2. Install Dependencies
```bash
npm install
```

## 3. Start React Application
```bash
npm start
```

---

# Docker Deployment

## Run Using Docker Compose
```bash
docker-compose up --build
```

### Services
| Service | URL |
|---|---|
| Backend | http://localhost:8000 |
| Frontend | http://localhost:3000 |

---

# Forecasting Methodology

## Current Model
- Linear Regression-based forecasting pipeline

## Feature Engineering
- Converts date fields into sequential numeric values
- Uses time-based ordering for prediction

## Accuracy Metrics
- RMSE
- R² Score

---

# Optimization Strategy

The optimization engine:
- Computes average energy consumption
- Detects unusually high peak loads
- Generates heuristic-based recommendations
- Suggests off-peak scheduling opportunities

---

# Anomaly Detection Approach

The anomaly detector:
- Uses IsolationForest
- Detects outliers in historical consumption
- Flags unusual energy spikes
- Identifies abnormal usage behavior

---

# Known Limitations

- Forecasting currently uses Linear Regression instead of full Prophet/ARIMA/LSTM pipelines
- Device-wise forecasting is partially implemented
- CSV storage is used instead of production-grade databases
- Upload validation is currently minimal
- Real-time streaming support is not yet implemented

---

# Future Enhancements

- Prophet and ARIMA integration
- LSTM deep learning forecasting
- Real-time IoT monitoring
- PostgreSQL integration
- Automated model retraining
- Notification and alert system
- User authentication
- PDF/CSV report exports
- Advanced device-wise forecasting

---

# Tech Stack

| Layer | Technology |
|---|---|
| Frontend | React |
| Backend | FastAPI |
| ML Libraries | scikit-learn, Prophet, statsmodels |
| Visualization | Recharts / Chart.js |
| Data Processing | Pandas, NumPy |
| Deployment | Docker |

---

# Project Structure

```text
energy-forecasting-system/
│
├── backend/
│   ├── app/
│   │   ├── data/
│   │   ├── models/
│   │   ├── routes/
│   │   ├── services/
│   │   └── main.py
│   │
│   ├── requirements.txt
│   └── Dockerfile
│
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   ├── services/
│   │   └── App.js
│   │
│   └── Dockerfile
│
├── docker-compose.yml
└── README.md
```

---

# Conclusion

The AI-Based Energy Consumption Forecasting & Optimization System provides a scalable and modular platform for energy analytics, forecasting, anomaly detection, and operational optimization.

The project demonstrates:
- Full-stack ML application development
- Time-series forecasting
- AI-driven optimization
- Anomaly detection systems
- Interactive analytics dashboards
- Modular backend architecture

This platform is structured to support future enhancements including advanced forecasting models, real-time monitoring, and enterprise-scale deployment.
````
