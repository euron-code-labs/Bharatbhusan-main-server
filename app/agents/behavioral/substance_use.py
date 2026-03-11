class SubstanceUseAgent:
    name = "substance_use"

    def analyze(self, patient_data: dict) -> dict:
        return {"agent": self.name, "status": "pending"}
