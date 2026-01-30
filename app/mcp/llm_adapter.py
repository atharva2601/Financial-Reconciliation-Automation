class LLMAdapter:
    """
    MCP-style adapter.
    Deterministic config, zero temperature, JSON-only response.
    """

    def analyze(self, payload: dict) -> dict:
        # Stubbed for public repo
        return {
            "accept": False,
            "confidence": 0.0,
            "rationale": "LLM disabled in public repo"
        }
