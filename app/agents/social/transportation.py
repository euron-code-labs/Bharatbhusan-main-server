class TransportationAgent:
    name = "transportation"

    def analyze(self, patient_data: dict) -> dict:
        return {"agent": self.name, "status": "pending"}
