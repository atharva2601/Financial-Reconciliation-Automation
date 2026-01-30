def within_tolerance(erp_amt, bank_amt, abs_tol, pct_tol):
    diff = abs(erp_amt - bank_amt)
    pct = diff / erp_amt if erp_amt else 0
    return diff <= abs_tol or pct <= pct_tol
