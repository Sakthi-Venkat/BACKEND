from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import pandas as pd

app = FastAPI(title="Political Transparency API")

# Enable CORS so frontend can access backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Load suspicious cases data
def load_data():
    df = pd.read_csv("output/suspicious_cases.csv")
    return df


# Home API
@app.get("/")
def home():
    return {"message": "Political Transparency System API running"}


# Get all suspicious cases
@app.get("/suspicious-cases")
def get_suspicious_cases():

    df = load_data()

    return df.to_dict(orient="records")


# Get summary statistics
@app.get("/summary")
def get_summary():

    df = load_data()

    total_cases = len(df)
    high_risk = len(df[df["risk_level"] == "HIGH"])
    medium_risk = len(df[df["risk_level"] == "MEDIUM"])

    return {
        "total_suspicious_cases": total_cases,
        "high_risk_cases": high_risk,
        "medium_risk_cases": medium_risk
    }


# Search company details
@app.get("/company/{company_name}")
def get_company(company_name: str):

    df = load_data()

    result = df[df["donor_company"].str.contains(company_name, case=False)]

    return result.to_dict(orient="records")


# Top risk companies
@app.get("/top-risk")
def top_risk():

    df = load_data()

    result = df.sort_values(
        by="risk_score",
        ascending=False
    ).head(5)

    return result.to_dict(orient="records")