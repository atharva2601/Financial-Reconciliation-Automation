from decimal import Decimal
from datetime import datetime

def normalize_row(row: dict) -> dict:
    out = {}
    for k, v in row.items():
        if isinstance(v, datetime):
            out[k] = v.date()
        elif isinstance(v, float):
            out[k] = Decimal(str(v))
        else:
            out[k] = v
    return out
