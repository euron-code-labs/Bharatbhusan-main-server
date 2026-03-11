from fastapi import APIRouter

from app.models.summary import PatientSummaryRequest, PatientSummaryResponse
from app.services.patient_summary_service import PatientSummaryService

router = APIRouter(prefix="/api/v1/summaries", tags=["summaries"])
service = PatientSummaryService()


@router.post("", response_model=PatientSummaryResponse)
def create_summary(payload: PatientSummaryRequest) -> PatientSummaryResponse:
    return service.build_summary(payload)
