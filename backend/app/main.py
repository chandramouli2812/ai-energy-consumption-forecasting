from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routes.upload import router as upload_router
from app.routes.forecast import router as forecast_router
from app.routes.anomaly import router as anomaly_router
from app.routes.optimize import router as optimize_router
from app.routes.simulation import router as simulation_router
from app.routes.insights import router as insights_router

app = FastAPI(title="AI Energy Forecasting System")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.include_router(upload_router)
app.include_router(forecast_router)
app.include_router(anomaly_router)
app.include_router(optimize_router)
app.include_router(simulation_router)
app.include_router(insights_router)


@app.get("/")
def home():
    return {
        "message": "AI Energy Forecasting Backend Running"
    }