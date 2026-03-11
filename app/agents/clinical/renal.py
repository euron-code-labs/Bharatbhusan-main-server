class RenalAgent:
    name = "renal"

    def analyze(self, patient_data: dict) -> dict:
        return {"agent": self.name, "status": "pending"}
