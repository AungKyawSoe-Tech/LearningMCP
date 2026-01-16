
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List
import numpy as np

app = FastAPI(title="TimesFM MCP Server")

# Placeholder for TimesFM model loading
def load_timesfm_model():
    # TODO: Integrate TimesFM model loading here
    return None

model = load_timesfm_model()

class ForecastRequest(BaseModel):
    series: List[float]
    horizon: int = 12

class ForecastResponse(BaseModel):
    point_forecast: List[float]

@app.post("/forecast", response_model=ForecastResponse)
def forecast(req: ForecastRequest):
    # TODO: Replace with TimesFM model inference
    # For now, return last N values as dummy forecast
    if len(req.series) < req.horizon:
        raise HTTPException(status_code=400, detail="Input series too short for requested horizon.")
    point_forecast = [float(x) for x in req.series[-req.horizon:]]
    return ForecastResponse(point_forecast=point_forecast)

@app.get("/get_model_info")
def get_model_info():
    # TODO: Update with real model status/config
    return {"model_loaded": model is not None, "model_type": "TimesFM (integration placeholder)"}

# To run: uvicorn server:app --reload
