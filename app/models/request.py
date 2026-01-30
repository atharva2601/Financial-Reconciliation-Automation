from pydantic import BaseModel
from datetime import date
from typing import List

class ReconciliationRequest(BaseModel):
    entity: str
    start_date: date
    end_date: date
    abs_tolerance: float
    pct_tolerance: float
    recipients: List[str]
