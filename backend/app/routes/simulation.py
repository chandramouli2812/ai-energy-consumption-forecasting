from fastapi import APIRouter

from app.models.simulation import SimulationEngine

router = APIRouter(prefix="/simulation")


@router.get("/")
def simulation(
    current_consumption: float,
    reduction_percent: float
):

    engine = SimulationEngine()

    result = engine.simulate(
        current_consumption,
        reduction_percent
    )

    return result