class FoodSecurityAgent:
    name = "food_security"

    def analyze(self, patient_data: dict) -> dict:
        return {"agent": self.name, "status": "pending"}
