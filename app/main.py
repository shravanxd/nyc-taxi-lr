from fastapi import FastAPI
import pickle
import sqlite3
import pandas as pd
from pydantic import BaseModel

# Load Model
model = pickle.load(open("app/model.pkl", "rb"))

# Define FastAPI App
app = FastAPI()

# Define Input Schema
class FareInput(BaseModel):
    trip_distance: float
    duration_min: float
    pickup_hour: int
    pickup_day: int
    speed_mph: float
    Airport_fee: float
    congestion_surcharge: float
    cbd_congestion_fee: float
    PULocationID: int
    DOLocationID: int
    passenger_count: float

# Predict Endpoint
@app.post("/predict_fare")
def predict_fare(data: FareInput):

    # convert to DataFrame
    df = pd.DataFrame([data.dict()])

    # Ensure columns are in the exact order the model expects
    feature_cols = [
        'trip_distance',
        'duration_min',
        'pickup_hour',
        'pickup_day',
        'speed_mph',
        'PULocationID',
        'DOLocationID',
        'passenger_count',
        'Airport_fee',
        'congestion_surcharge',
        'cbd_congestion_fee'
    ]
    df = df[feature_cols]

    # model prediction
    pred = model.predict(df)[0]

    # log into SQLite
    # Changed to sql/taxi.db to match the actual location of the database
    conn = sqlite3.connect("sql/taxi.db")
    df["predicted_fare"] = pred
    df.to_sql("predictions", conn, if_exists="append", index=False)
    conn.close()

    return {"predicted_fare": round(float(pred), 2)}
