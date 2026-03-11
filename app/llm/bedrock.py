from typing import Any


class BedrockClient:
    def summarize(self, payload: dict[str, Any]) -> dict[str, Any]:
        return {
            "provider": "amazon-bedrock",
            "model": "placeholder",
            "payload": payload,
        }
