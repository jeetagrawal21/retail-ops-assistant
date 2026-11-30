from fastapi import FastAPI, HTTPException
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
next_incident_id = 1


class IncidentUpdate(BaseModel):
    store_id: int | None = None
    issue: str | None = None
    priority: Literal["low", "medium", "high"] | None = None


# Create an incident
@app.post("/incidents", status_code=201)
def create_incident(incident: Incident):
    global next_incident_id

    incident_data = incident.model_dump()
    incident_data["id"] = next_incident_id

    next_incident_id += 1

    incidents.append(incident_data)

    return incident_data
 

@app.get("/incidents/{incident_id}")
def get_incident(incident_id: int):
    for incident in incidents:
        if incident["id"] == incident_id:
            return incident

    raise HTTPException(
        status_code=404,
        detail="Incident not found"
    )

@app.patch("/incidents/{incident_id}")
def update_incident(incident_id: int, update: IncidentUpdate):
    for incident in incidents:
        if incident["id"] == incident_id:
            update_data = update.model_dump(exclude_unset=True)
            incident.update(update_data)
            return incident

    raise HTTPException(
        status_code=404,
        detail="Incident not found"
    )

@app.delete("/incidents/{incident_id}", status_code=204)
def delete_incident(incident_id: int):
    for incident in incidents:
        if incident["id"] == incident_id:
            incidents.remove(incident)
            return

    raise HTTPException(
        status_code=404,
        detail="Incident not found"
    )