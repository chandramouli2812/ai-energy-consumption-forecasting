from fastapi import APIRouter

from app.services.preprocessing import preprocess_data
from app.models.optimization import OptimizationEngine

router = APIRouter(prefix="/optimize")


@router.get("/")
def optimize():

    df = preprocess_data(
        "app/data/global_climate_energy_2020_2024.csv"
    )

    engine = OptimizationEngine()

    recommendations = engine.generate(df)

    return {
        "recommendations": recommendations
    }