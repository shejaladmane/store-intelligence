# Store Intelligence System


## Overview


This project analyzes store surveillance video and provides real-time store insights such as:


- Customer Footfall
- Average Store Occupancy
- High Traffic Events
- Store Analytics Dashboard
- REST API Access


The solution uses YOLOv8 for person detection, FastAPI for API services, and Streamlit for dashboard visualization.


---


## Tech Stack


- Python
- YOLOv8
- OpenCV
- Pandas
- FastAPI
- Streamlit


---


## Project Workflow


Video Input
↓
YOLOv8 Person Detection
↓
Footfall Metrics Generation
↓
CSV Storage
↓
FastAPI Service
↓
Streamlit Dashboard


---


## Metrics Generated


Example Results:


- Maximum Footfall: 5
- Average Footfall: 0.98
- High Traffic Events: 23


---


## API Endpoints


### Home


GET /


Response:


```json
{
  "project": "Store Intelligence System",
  "status": "running"
}
```


### Metrics


GET /metrics


Returns store analytics metrics.


---


## Dashboard


The Streamlit dashboard displays:


- Maximum Footfall
- Average Footfall
- High Traffic Events
- Footfall Trend Graph


---


## Run Project


### Install Dependencies


```bash
pip install -r requirements.txt
```


### Run Detection


```bash
python pipeline/store_analytics.py
```


### Generate Metrics


```bash
python pipeline/generate_metrics.py
```


### Run API


```bash
uvicorn app.main:app --reload
```


### Run Dashboard


```bash
streamlit run dashboard/app.py
```


---


## Results


Maximum Footfall: 5


Average Footfall: 0.98


High Traffic Events: 23

## Dataset

Due to hackathon rules, CCTV video files and datasets are not included in this repository.

Place CCTV footage inside:

videos/

before running the pipeline.