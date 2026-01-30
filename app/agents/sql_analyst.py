class SQLAnalystAgent:
    def __init__(self, db):
        self.db = db

    async def pull(self, sql, params):
        all_rows = []
        offset = 0
        while True:
            rows = await self.db.query(sql, params, offset=offset)
            if not rows:
                break
            all_rows.extend(rows)
            offset += len(rows)
        return all_rows
