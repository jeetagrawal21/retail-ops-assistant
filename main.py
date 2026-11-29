from fastapi import FastAPI
from pydantic import BaseModel
from typing import Literal

# Create our FastAPI application
app = FastAPI(
    title="RetailOps AI",
    description="AI-powered retail operations assistant",
    version="1.0.0"
)

# First API endpoint
@app.get("/")
def home():
    return {
        "message": "Welcome to RetailOps AI!",
        "status": "running"
    }

# Second API endpoint
@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "application": "RetailOps AI"
    }


# Define the structure of an incident
class Incident(BaseModel):

    store_id: int
    issue: str
    priority: Literal["low", "medium", "high"]

incidents = []


# Create an incident
@app.post("/incidents", status_code=201)
def create_incident(incident: Incident):
    incident_data = incident.model_dump()
    incident_data["id"] = len(incidents) + 1

    incidents.append(incident_data)

    return incident_data

