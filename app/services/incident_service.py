from app.schemas.incident import Incident, IncidentUpdate

incidents = []
next_incident_id = 1


def create_incident(incident: Incident):
    global next_incident_id

    incident_data = incident.model_dump()
    incident_data["id"] = next_incident_id

    next_incident_id += 1
    incidents.append(incident_data)

    return incident_data


def get_incidents():
    return incidents


def get_incident(incident_id: int):
    for incident in incidents:
        if incident["id"] == incident_id:
            return incident

    return None


def update_incident(incident_id: int, update: IncidentUpdate):
    incident = get_incident(incident_id)

    if incident is None:
        return None

    update_data = update.model_dump(exclude_unset=True)
    incident.update(update_data)

    return incident


def delete_incident(incident_id: int):
    incident = get_incident(incident_id)

    if incident is None:
        return False

    incidents.remove(incident)

    return True
