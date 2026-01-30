import asyncio
from app.agents.planner import PlannerAgent
from app.agents.sql_analyst import SQLAnalystAgent
from app.agents.validator import ValidatorAgent

async def run():
    planner = PlannerAgent()
    plan = planner.plan({"entity": "NA-001"})

    print("Run:", plan["run_id"])

asyncio.run(run())
