class DepressionAgent:
    name = "depression"

    def analyze(self, patient_data: dict) -> dict:
        return {"agent": self.name, "status": "pending"}
