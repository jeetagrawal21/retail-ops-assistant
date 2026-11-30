from fastapi import APIRouter, HTTPException
from app.schemas.incident import Incident, IncidentUpdate
from app.services import incident_service


router = APIRouter(
    prefix="/incidents",
    tags=["Incidents"]
)


@router.post("", status_code=201)
def create_incident(incident: Incident):
    return incident_service.create_incident(incident)    

@router.get("")
def get_incidents():
    return incident_service.get_incidents()


@router.get("/{incident_id}")
def get_incident(incident_id: int):
    incident = incident_service.get_incident(incident_id)

    if incident is None:
        raise HTTPException(
            status_code=404,
            detail="Incident not found"
        )

    return incident


@router.patch("/{incident_id}")
def update_incident(incident_id: int, update: IncidentUpdate):
    incident = incident_service.update_incident(
        incident_id, update
    )

    if incident is None:
        raise HTTPException(
            status_code=404,
            detail="Incident not found"
        )

    return incident


@router.delete("/{incident_id}", status_code=204)
def delete_incident(incident_id: int):
    deleted = incident_service.delete_incident(incident_id)

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Incident not found"
        )