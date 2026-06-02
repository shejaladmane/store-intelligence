import streamlit as st
import pandas as pd

st.title("Purplle Store Intelligence Dashboard")

df = pd.read_csv("output/store_metrics.csv")

st.metric(
    "Maximum Footfall",
    int(df["person_count"].max())
)

st.metric(
    "Average Footfall",
    round(df["person_count"].mean(), 2)
)

st.metric(
    "High Traffic Events",
    len(df[df["person_count"] >= 3])
)

st.line_chart(df["person_count"])