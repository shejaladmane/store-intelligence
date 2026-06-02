from fastapi import FastAPI
import pandas as pd

app = FastAPI(
    title="Store Intelligence API",
    description="Purplle Tech Challenge 2026",
    version="1.0"
)

@app.get("/")
def home():
    return {
        "project": "Store Intelligence System",
        "status": "running"
    }

@app.get("/metrics")
def metrics():

    df = pd.read_csv("output/store_metrics.csv")

    return {
        "maximum_footfall": int(df["person_count"].max()),
        "average_footfall": round(float(df["person_count"].mean()),2),
        "high_traffic_events": int(len(df[df["person_count"] >= 3]))
    }