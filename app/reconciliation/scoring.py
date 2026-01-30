from rapidfuzz import fuzz

def score_match(erp, bank):
    score = 0
    if erp["amount"] == bank["amount"]:
        score += 50
    score += fuzz.partial_ratio(
        erp["counterparty"].lower(),
        bank["counterparty"].lower()
    ) * 0.5
    return score
