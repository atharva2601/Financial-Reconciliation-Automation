import asyncpg
import jsonschema

class PostgresAdapter:
    def __init__(self, dsn):
        self.dsn = dsn

    async def query(self, sql: str, params: dict, limit=5000, offset=0):
        conn = await asyncpg.connect(self.dsn)
        try:
            rows = await conn.fetch(sql, **params, limit=limit, offset=offset)
            return [dict(r) for r in rows]
        finally:
            await conn.close()
