from app.models.summary import PatientSummaryRequest, PatientSummaryResponse


class PatientSummaryService:
    def build_summary(self, request: PatientSummaryRequest) -> PatientSummaryResponse:
        agents = [
            "cardiac",
            "diabetes",
            "cancer",
            "pulmonary",
            "renal",
            "housing",
            "food_security",
            "transportation",
            "depression",
            "substance_use",
            "alcohol_use",
        ]

        return PatientSummaryResponse(
            patient_id=request.patient_id,
            overview="Patient summary generation is scaffolded and ready for domain logic.",
            current_condition=[
                "No clinical extraction logic is connected yet.",
                "Assessment parsing and source normalization are pending.",
            ],
            changes_since_last_assessment=[
                "Comparison logic will be added after ingestion is implemented.",
            ],
            recommended_actions=[
                "Connect document parsing and ADK orchestration.",
                "Map specialist agents to diagnosis and SDoH triggers.",
            ],
            contributing_agents=agents,
            metadata={
                "assessment_reference": request.assessment_reference,
                "member_id": request.member_id,
                "status": "scaffolded",
            },
        )
