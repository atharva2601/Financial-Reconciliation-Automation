SELECT *
FROM erp_gl
WHERE entity = $1
AND txn_date BETWEEN $2 AND $3
ORDER BY txn_date
LIMIT $4 OFFSET $5;
