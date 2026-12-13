from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.incident import Incident as IncidentModel
from app.schemas.incident import Incident, IncidentUpdate


def create_incident(db: Session, incident: Incident):
    db_incident = IncidentModel(**incident.model_dump())

    db.add(db_incident)
    db.commit()
    db.refresh(db_incident)

    return db_incident


def get_incidents(db: Session):
    statement = select(IncidentModel).order_by(IncidentModel.id)
    return db.scalars(statement).all()


def get_incident(db: Session, incident_id: int):
    return db.get(IncidentModel, incident_id)


def update_incident(
    db: Session,
    incident_id: int,
    update: IncidentUpdate
):
    incident = get_incident(db, incident_id)

    if incident is None:
        return None

    update_data = update.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(incident, key, value)

    db.commit()
    db.refresh(incident)

    return incident


def delete_incident(db: Session, incident_id: int):
    incident = get_incident(db, incident_id)

    if incident is None:
        return False

    db.delete(incident)
    db.commit()

    return True