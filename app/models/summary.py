from typing import Any

from pydantic import BaseModel, Field


class PatientSummaryRequest(BaseModel):
    patient_id: str = Field(..., description="Unique patient identifier")
    member_id: str | None = Field(default=None, description="Optional member identifier")
    assessment_reference: str | None = Field(
        default=None,
        description="Path, URL, or external identifier for an assessment document",
    )


class PatientSummaryResponse(BaseModel):
    patient_id: str
    overview: str
    current_condition: list[str]
    changes_since_last_assessment: list[str]
    recommended_actions: list[str]
    contributing_agents: list[str]
    metadata: dict[str, Any]
