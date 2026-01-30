from pydantic import BaseModel
from typing import List

class DBQueryRequest(BaseModel):
    template_id: str
    params: dict
    limit: int
    offset: int

class DBQueryResponse(BaseModel):
    rows: List[dict]
