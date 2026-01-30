SELECT *
FROM bank_txns
WHERE entity = $1
AND value_date BETWEEN $2 AND $3
ORDER BY value_date
LIMIT $4 OFFSET $5;
