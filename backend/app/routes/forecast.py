from fastapi import APIRouter
from app.models.forecasting import EnergyForecaster
from app.services.preprocessing import preprocess_data

router = APIRouter(prefix="/forecast")

@router.get("/")
def get_forecast(periods: int = 30):

    df = preprocess_data(
        "app/data/global_climate_energy_2020_2024.csv"
    )

    model = EnergyForecaster()

    model.train(df)

    forecast = model.predict(periods)

    return forecast