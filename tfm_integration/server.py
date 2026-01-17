

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List
import numpy as np
import timesfm

app = FastAPI(title="TimesFM MCP Server")

def load_timesfm_model():
    # Load the TimesFM 2.5 200M PyTorch model from HuggingFace
    model = timesfm.TimesFM_2p5_200M_torch.from_pretrained("google/timesfm-2.5-200m-pytorch")
    model.compile(timesfm.ForecastConfig(
        max_context=1024,
        max_horizon=256,
        normalize_inputs=True,
        use_continuous_quantile_head=True,
        force_flip_invariance=True,
        infer_is_positive=True,
        fix_quantile_crossing=True,
    ))
    return model

model = load_timesfm_model()

class ForecastRequest(BaseModel):
    series: List[float]
    horizon: int = 12

class ForecastResponse(BaseModel):
    point_forecast: List[float]

@app.post("/forecast", response_model=ForecastResponse)
def forecast(req: ForecastRequest):
    if len(req.series) < req.horizon:
        raise HTTPException(status_code=400, detail="Input series too short for requested horizon.")
    # Prepare input for TimesFM: batch of 1 series
    input_series = np.array([req.series], dtype=np.float32)
    try:
        point_forecast, _ = model.forecast(horizon=req.horizon, inputs=input_series)
        # point_forecast shape: (batch, horizon)
        return ForecastResponse(point_forecast=point_forecast[0].tolist())
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"TimesFM inference error: {e}")

@app.get("/get_model_info")
def get_model_info():
    return {"model_loaded": model is not None, "model_type": str(type(model))}

# To run: uvicorn server:app --reload
