from fastapi import FastAPI
from app.mcp.registry import MCPRegistry
from app.mcp.postgres_adapter import PostgresAdapter

app = FastAPI()
registry = MCPRegistry()

registry.register("db", PostgresAdapter(dsn="postgresql://postgres:postgres@postgres:5432/finance"))

@app.get("/health")
def health():
    return {"status": "ok"}
