# Define the structure of an incident
from pydantic import BaseModel
from typing import Literal

class Incident(BaseModel):

    store_id: int
    issue: str
    priority: Literal["low", "medium", "high"]

class IncidentUpdate(BaseModel):
    store_id: int | None = None
    issue: str | None = None
    priority: Literal["low", "medium", "high"] | None = None