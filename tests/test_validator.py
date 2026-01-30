from app.agents.validator import ValidatorAgent

def test_exact_match():
    erp = [{
        "doc_id": "A1",
        "amount": 100,
        "date": "2024-04-01",
        "counterparty": "Amazon"
    }]

    bank = [{
        "ref": "A1",
        "amount": 100,
        "date": "2024-04-01",
        "counterparty": "AMZN"
    }]

    agent = ValidatorAgent()
    result = agent.validate(erp, bank, abs_tol=0, pct_tol=0)

    assert len(result["matched"]) == 1
    assert len(result["unmatched_erp"]) == 0
    assert len(result["unmatched_bank"]) == 0
