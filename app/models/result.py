from pydantic import BaseModel
from typing import List, Dict

class ReconciliationResult(BaseModel):
    matched: List[Dict]
    unmatched_erp: List[Dict]
    unmatched_bank: List[Dict]
    duplicates: List[Dict]
