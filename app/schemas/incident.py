from datetime import datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, model_validator


class Incident(BaseModel):
    store_id: int = Field(gt=0)
    issue: str = Field(min_length=1)
    priority: Literal["low", "medium", "high"]


class IncidentUpdate(BaseModel):
    store_id: int | None = Field(default=None, gt=0)
    issue: str | None = Field(default=None, min_length=1)
    priority: Literal["low", "medium", "high"] | None = None
    status: Literal["open", "in_progress", "resolved"] | None = None

    @model_validator(mode="after")
    def reject_null_updates(self):
        for field in self.model_fields_set:
            if getattr(self, field) is None:
                raise ValueError(f"{field} cannot be null")
        return self


class IncidentResponse(Incident):
    id: int
    status: Literal["open", "in_progress", "resolved"]
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)