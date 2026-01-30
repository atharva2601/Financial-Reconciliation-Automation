def exact_match(erp, bank):
    return erp["amount"] == bank["amount"] and erp["doc_id"] == bank["ref"]

def date_proximity_match(erp, bank, days=3):
    delta = abs((erp["date"] - bank["date"]).days)
    return erp["amount"] == bank["amount"] and delta <= days
