from typing import Any


class AgentCore:
    def run(self, patient_context: dict[str, Any]) -> dict[str, Any]:
        return {
            "status": "placeholder",
            "message": "Google ADK and Bedrock orchestration will be added here.",
            "patient_context": patient_context,
        }
