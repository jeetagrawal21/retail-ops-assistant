from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.schemas.incident import (
    Incident,
    IncidentUpdate,
    IncidentResponse
)
from app.services import incident_service


router = APIRouter(
    prefix="/incidents",
    tags=["Incidents"]
)

DatabaseSession = Annotated[Session, Depends(get_db)]

@router.post("", status_code=201, response_model=IncidentResponse)
def create_incident(incident: Incident, db: DatabaseSession):
    return incident_service.create_incident(db, incident)


@router.get("", response_model=list[IncidentResponse])
def get_incidents(db: DatabaseSession):
    return incident_service.get_incidents(db)


@router.get("/{incident_id}", response_model=IncidentResponse)
def get_incident(incident_id: int, db: DatabaseSession):
    incident = incident_service.get_incident(db, incident_id)

    if incident is None:
        raise HTTPException(
            status_code=404,
            detail="Incident not found"
        )

    return incident


@router.patch("/{incident_id}", response_model=IncidentResponse)
def update_incident(
    incident_id: int,
    update: IncidentUpdate,
    db: DatabaseSession
):
    incident = incident_service.update_incident(
        db, incident_id, update
    )

    if incident is None:
        raise HTTPException(
            status_code=404,
            detail="Incident not found"
        )

    return incident


@router.delete("/{incident_id}", status_code=204)
def delete_incident(incident_id: int, db: DatabaseSession):
    deleted = incident_service.delete_incident(db, incident_id)

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Incident not found"
        )