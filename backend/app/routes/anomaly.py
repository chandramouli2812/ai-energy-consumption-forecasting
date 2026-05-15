from fastapi import APIRouter

from app.services.preprocessing import preprocess_data
from app.models.anomaly import AnomalyDetector

router = APIRouter(prefix="/anomaly")


@router.get("/")
def anomalies():

    df = preprocess_data(
        "app/data/global_climate_energy_2020_2024.csv"
    )

    detector = AnomalyDetector()

    anomaly_df = detector.detect(df)

    return anomaly_df.to_dict(orient="records")