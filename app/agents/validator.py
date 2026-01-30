from app.reconciliation.matches import exact_match, date_proximity_match
from app.reconciliation.scoring import score_match
from app.reconciliation.tolerances import within_tolerance

class ValidatorAgent:
    def __init__(self, llm_client=None, llm_confidence_threshold=0.75):
        self.llm_client = llm_client
        self.llm_confidence_threshold = llm_confidence_threshold

    def validate(self, erp_rows, bank_rows, abs_tol, pct_tol):
        matched = []
        unmatched_erp = []
        unmatched_bank = bank_rows.copy()
        duplicates = []

        for erp in erp_rows:
            candidates = []

            for bank in unmatched_bank:
                if exact_match(erp, bank):
                    candidates.append((bank, 1.0, "exact"))
                elif date_proximity_match(erp, bank):
                    candidates.append((bank, 0.9, "date_proximity"))
                else:
                    score = score_match(erp, bank) / 100
                    if score >= 0.6:
                        candidates.append((bank, score, "fuzzy"))

            if not candidates:
                unmatched_erp.append(erp)
                continue

            candidates.sort(key=lambda x: x[1], reverse=True)
            bank, score, reason = candidates[0]

            if not within_tolerance(
                erp["amount"], bank["amount"], abs_tol, pct_tol
            ):
                unmatched_erp.append(erp)
                continue

            # Mid-confidence → optional LLM escalation
            if 0.6 <= score < 0.85 and self.llm_client:
                llm_decision = self._llm_escalation(erp, bank)
                if not llm_decision["accept"]:
                    unmatched_erp.append(erp)
                    continue

            matched.append({
                "erp": erp,
                "bank": bank,
                "reason": reason,
                "score": score
            })
            unmatched_bank.remove(bank)

        return {
            "matched": matched,
            "unmatched_erp": unmatched_erp,
            "unmatched_bank": unmatched_bank,
            "duplicates": duplicates
        }

    def _llm_escalation(self, erp, bank):
        """
        LLM is advisory-only. Must return:
        { accept: bool, confidence: float, rationale: str }
        """
        response = self.llm_client.analyze({
            "erp": self._redact(erp),
            "bank": self._redact(bank)
        })

        return (
            response["confidence"] >= self.llm_confidence_threshold
            and response["accept"]
        )

    def _redact(self, row):
        return {
            k: v for k, v in row.items()
            if k not in {"account_number", "iban"}
        }
