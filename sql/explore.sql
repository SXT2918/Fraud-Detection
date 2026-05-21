-- ─────────────────────────────────────────────────────────────
-- Fraud Detection — Investigative SQL Queries
-- Run against: data/fraud.db  (table: transactions)
-- ─────────────────────────────────────────────────────────────


-- 1. Overall class breakdown
SELECT
    Class,
    COUNT(*)                                          AS count,
    ROUND(COUNT(*) * 100.0 / SUM(COUNT(*)) OVER(), 4) AS pct
FROM transactions
GROUP BY Class;


-- 2. Amount statistics: fraud vs legitimate
SELECT
    CASE Class WHEN 1 THEN 'Fraud' ELSE 'Legitimate' END AS type,
    ROUND(AVG(Amount), 2)  AS avg_amount,
    ROUND(MIN(Amount), 2)  AS min_amount,
    ROUND(MAX(Amount), 2)  AS max_amount,
    -- median approximation
    ROUND(AVG(Amount), 2)  AS approx_median
FROM transactions
GROUP BY Class;


-- 3. Fraud rate by hour of day (card fraud spikes at certain hours)
SELECT
    hour,
    COUNT(*)                                             AS total,
    SUM(Class)                                           AS fraud_count,
    ROUND(SUM(Class) * 100.0 / COUNT(*), 4)              AS fraud_rate_pct
FROM transactions
GROUP BY hour
ORDER BY fraud_rate_pct DESC;


-- 4. Card-testing pattern: micro-charges under $1.00
--    Fraudsters often charge $0.01–$0.99 first to test if a card is active
SELECT
    'Under $1 (card testing)' AS amount_bucket,
    COUNT(*)                  AS total,
    SUM(Class)                AS fraud_count,
    ROUND(SUM(Class) * 100.0 / COUNT(*), 3) AS fraud_rate_pct
FROM transactions WHERE Amount < 1.00

UNION ALL

SELECT '$1 – $100', COUNT(*), SUM(Class),
    ROUND(SUM(Class) * 100.0 / COUNT(*), 3)
FROM transactions WHERE Amount BETWEEN 1.00 AND 100.00

UNION ALL

SELECT '$100 – $1000', COUNT(*), SUM(Class),
    ROUND(SUM(Class) * 100.0 / COUNT(*), 3)
FROM transactions WHERE Amount BETWEEN 100.00 AND 1000.00

UNION ALL

SELECT 'Over $1000 (high-value)', COUNT(*), SUM(Class),
    ROUND(SUM(Class) * 100.0 / COUNT(*), 3)
FROM transactions WHERE Amount > 1000.00;


-- 5. What fraction of ALL fraud is micro-charges?
SELECT
    ROUND(
        SUM(CASE WHEN Amount < 1.00 THEN 1 ELSE 0 END) * 100.0 / COUNT(*),
        1
    ) AS pct_of_fraud_under_1_dollar
FROM transactions
WHERE Class = 1;


-- 6. Top 10 riskiest hours (for Tableau dashboard)
SELECT hour, fraud_count, total_transactions, fraud_rate_pct
FROM hourly_summary
ORDER BY fraud_rate_pct DESC
LIMIT 10;


-- 7. Cumulative fraud value at risk
SELECT
    ROUND(SUM(CASE WHEN Class = 1 THEN Amount ELSE 0 END), 2) AS total_fraud_amount,
    ROUND(AVG(CASE WHEN Class = 1 THEN Amount END), 2)         AS avg_fraud_amount,
    COUNT(CASE WHEN Class = 1 THEN 1 END)                      AS fraud_transactions
FROM transactions;
