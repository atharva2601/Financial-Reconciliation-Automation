import uuid

class PlannerAgent:
    def plan(self, request):
        run_id = str(uuid.uuid4())
        return {
            "run_id": run_id,
            "tasks": ["erp_pull", "bank_pull", "validate", "communicate"]
        }
