# SafeRoute AI - Smart Accident & Hazard Route Planner

## Project Overview
SafeRoute AI predicts accident risk for road segments using Machine Learning and visualizes the safest route between two cities on an interactive map. Instead of showing the shortest route, it shows the SAFEST route based on real road conditions.

---

## ML Model
- Dataset: 20,000 Indian road accident records
- Algorithm: Random Forest Regressor
- R2 Score: 0.918 | MAE: 0.037
- Features: visibility, traffic density, weather, peak hour, temperature

---

## How It Works
1. User selects Origin and Destination city plus road conditions
2. OSRM API fetches 3 real road routes
3. Each route is split into segments
4. ML model scores every segment from 0 to 100 risk
5. Map displays color-coded risk: Green Low to Red High
6. Safest route is automatically recommended

---

## Tech Stack

| Layer    | Technology               |
|----------|--------------------------|
| ML Model | Python, Random Forest    |
| Backend  | FastAPI, uvicorn         |
| Frontend | React.js, Leaflet.js     |
| Routing  | OSRM (free, open-source) |
| Map      | OpenStreetMap + CARTO    |

---

## Folder Structure

SafeRoute/
├── saferoute_api/
│   ├── main.py
│   └── saferoute_model.pkl
├── saferoute-frontend/
│   ├── src/
│   │   └── App.js
│   └── package.json
├── Notebook/
│   └── SafeRoute_model.ipynb
└── README.md

---

## Prerequisites
Make sure you have these installed on your system:
- Python 3.9+
- Node.js 16+
- npm
- pip

---

## Step 1 - Set Up the Backend (FastAPI)

Open a terminal and run:

    cd SafeRoute/saferoute_api
    pip install fastapi uvicorn scikit-learn pandas numpy
    uvicorn main:app --reload

You should see:
    INFO: Uvicorn running on http://127.0.0.1:8000

Keep this terminal open.

---

## Step 2 - Set Up the Frontend (React)

Open a new terminal tab and run:

    cd SafeRoute/saferoute-frontend
    npm install
    npm start

You should see:
    Compiled successfully!
    Local: http://localhost:3000

Browser will open automatically at http://localhost:3000

---

## Step 3 - Use the App

1. Open http://localhost:3000 in your browser
2. Select your Origin city (e.g. Jaipur)
3. Select your Destination city (e.g. Delhi)
4. Set the current conditions - Peak Hour and Temperature
5. Click Find Safest Route
6. Wait a few seconds - the AI will analyse 3 routes
7. The map shows all 3 routes color-coded by risk
8. The SAFEST route is highlighted automatically

---

## How to Read the Map

| Color     | Risk Level | Score  | Meaning                       |
|-----------|------------|--------|-------------------------------|
| Green     | Low        | 0-25   | Safe to drive                 |
| Yellow    | Low-Med    | 25-45  | Drive with mild caution       |
| Orange    | Medium     | 45-65  | Drive carefully               |
| Red       | High       | 65-100 | Dangerous - avoid if possible |

- Click any route segment on the map to see its detailed risk score
- Click route cards on the left panel to highlight that route on map
- The route legend bottom right shows all 3 routes and their scores

---

## Risk Score Explained

The AI model predicts risk based on:

| Feature         | Impact  |
|-----------------|---------|
| Visibility      | Highest |
| Traffic Density | High    |
| Peak Hour       | Medium  |
| Weather         | Medium  |
| Temperature     | Low     |

Example:
- Fog + High Traffic + Peak Hour = Risk Score 80 out of 100 - HIGH RISK
- Clear + Low Traffic + Daytime  = Risk Score 10 out of 100 - LOW RISK

---

## Quick Start

Terminal 1 - Backend:
    cd /Users/mona/SafeRoute/saferoute_api
    uvicorn main:app --reload

Terminal 2 - Frontend:
    cd /Users/mona/SafeRoute/saferoute-frontend
    npm start

Open browser at http://localhost:3000

---

## Troubleshooting

| Problem                      | Solution                                                        |
|------------------------------|-----------------------------------------------------------------|
| API error on Predict button  | Make sure uvicorn is running on port 8000                       |
| Map not loading              | Check internet connection - needs OpenStreetMap                 |
| npm start fails              | Run npm install first inside saferoute-frontend folder          |
| Model not found error        | Make sure saferoute_model.pkl is inside saferoute_api folder    |
