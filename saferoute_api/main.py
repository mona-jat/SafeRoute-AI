from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import pickle
import pandas as pd
import numpy as np

with open('saferoute_model.pkl', 'rb') as f:
    saved = pickle.load(f)

model    = saved['model']
FEATURES = saved['features']

app = FastAPI(title="SafeRoute AI", version="1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class RouteInput(BaseModel):
    visibility  : str
    traffic     : str
    is_peak_hour: int
    weather     : str
    temperature : int
    peak_high_traffic: int = 0

visibility_map = {'high': 0, 'medium': 1, 'low': 2}
traffic_map    = {'low': 0, 'medium': 1, 'high': 2}
weather_map    = {'clear': 0, 'rain': 1, 'fog': 2}

def risk_label(score: float) -> str:
    if score > 0.6:  return "HIGH"
    if score > 0.35: return "MEDIUM"
    return "LOW"

@app.get("/")
def root():
    return {"message": "SafeRoute AI is running"}

@app.post("/predict")
def predict_risk(data: RouteInput):
    vis_enc  = visibility_map.get(data.visibility, 1)
    traf_enc = traffic_map.get(data.traffic, 1)
    weat_enc = weather_map.get(data.weather, 0)
    peak_ht  = 1 if (data.is_peak_hour == 1 and traf_enc == 2) else 0

    features = pd.DataFrame([{
        'visibility_enc'   : vis_enc,
        'traffic_enc'      : traf_enc,
        'is_peak_hour'     : data.is_peak_hour,
        'weather_enc'      : weat_enc,
        'casualties'       : 0,
        'peak_high_traffic': peak_ht,
        'vehicles_involved': 0,
        'temperature'      : data.temperature
    }])

    score = model.predict(features)[0]
    score = round(float(np.clip(score, 0.0, 1.0)), 3)

    return {
        "risk_score" : score,
        "risk_level" : risk_label(score),
        "inputs_used": data.model_dump()
    }
