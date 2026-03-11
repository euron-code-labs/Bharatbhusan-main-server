class AlcoholUseAgent:
    name = "alcohol_use"

    def analyze(self, patient_data: dict) -> dict:
        return {"agent": self.name, "status": "pending"}
