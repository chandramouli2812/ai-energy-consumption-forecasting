from fastapi import APIRouter
import pandas as pd

from app.models.forecasting import EnergyForecaster
from app.models.optimization import OptimizationEngine
from app.models.anomaly import AnomalyDetector
from app.services.preprocessing import preprocess_data

router = APIRouter(prefix="/insights")


def map_to_records(df, date_col, value_col, alias):
    return [
        {"ds": row[date_col].strftime("%Y-%m-%d"), alias: float(row[value_col])}
        for _, row in df.iterrows()
    ]


@router.get("/")
def get_insights(periods: int = 30):
    df = preprocess_data("app/data/global_climate_energy_2020_2024.csv")
    if df is None:
        return {"error": "Unable to load historical dataset."}

    forecast_model = EnergyForecaster()
    forecast_model.train(df.copy())
    forecast = forecast_model.predict(periods)

    historical_df = df[["date", "energy_consumption"]].tail(30).copy()
    historical_df["ds"] = historical_df["date"].dt.strftime("%Y-%m-%d")

    anomaly_detector = AnomalyDetector()
    anomaly_df = anomaly_detector.detect(df)
    anomaly_highlights = anomaly_df.sort_values("energy_consumption", ascending=False).head(5)

    optimization_engine = OptimizationEngine()
    recommendations = optimization_engine.generate(df)

    sample_df = preprocess_data("app/data/sample_energy.csv")
    if sample_df is None:
        device_analytics = []
    else:
        sample_df["timestamp"] = pd.to_datetime(sample_df["timestamp"])
        device_summary = sample_df.groupby("device_id").agg(
            total_usage=("energy_usage", "sum"),
            avg_usage=("energy_usage", "mean"),
            peak_usage=("energy_usage", "max")
        )
        device_summary = device_summary.reset_index().sort_values("total_usage", ascending=False)
        device_analytics = [
            {
                "device_id": row["device_id"],
                "total_usage": round(row["total_usage"], 2),
                "avg_usage": round(row["avg_usage"], 2),
                "peak_usage": round(row["peak_usage"], 2),
            }
            for _, row in device_summary.head(5).iterrows()
        ]

    peak_actual_row = df.loc[df["energy_consumption"].idxmax()]
    peak_prediction = max(forecast, key=lambda x: x["yhat"]) if forecast else {}

    return {
        "historical": map_to_records(historical_df, "date", "energy_consumption", "actual"),
        "forecast": forecast,
        "metrics": {
            "historical_total": round(df["energy_consumption"].sum(), 2),
            "historical_peak": round(float(peak_actual_row["energy_consumption"]), 2),
            "historical_peak_date": peak_actual_row["date"].strftime("%Y-%m-%d"),
            "forecast_total": round(sum(item["yhat"] for item in forecast), 2),
            "forecast_peak": round(float(peak_prediction.get("yhat", 0)), 2),
            "forecast_peak_date": peak_prediction.get("ds", ""),
            "forecast_accuracy_r2": round(forecast_model.r2_score, 3),
            "forecast_accuracy_rmse": round(forecast_model.rmse, 3),
            "anomaly_count": int(len(anomaly_df)),
        },
        "anomaly_highlights": [
            {
                "date": row["date"].strftime("%Y-%m-%d"),
                "energy_consumption": float(row["energy_consumption"]),
                "reason": "Detected deviation from expected consumption",
            }
            for _, row in anomaly_highlights.iterrows()
        ],
        "device_analytics": device_analytics,
        "recommendations": recommendations,
    }
