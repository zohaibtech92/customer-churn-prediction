\echo '--- 1. Distinct values of the main categorical columns'
SELECT 'contract' AS col, contract AS value, COUNT(*) AS n FROM analytics.customers_clean GROUP BY contract
UNION ALL SELECT 'internet_service', internet_service, COUNT(*) FROM analytics.customers_clean GROUP BY internet_service
UNION ALL SELECT 'multiple_lines', multiple_lines, COUNT(*) FROM analytics.customers_clean GROUP BY multiple_lines
UNION ALL SELECT 'payment_method', payment_method, COUNT(*) FROM analytics.customers_clean GROUP BY payment_method
ORDER BY col, n DESC;

\echo '--- 2. Churn rate by contract'
SELECT contract, COUNT(*) AS customers, SUM(churn) AS churners, ROUND(100.0 * AVG(churn), 1) AS churn_pct
FROM analytics.customers_clean GROUP BY contract ORDER BY churn_pct DESC;

\echo '--- 3. Churn rate by internet service'
SELECT internet_service, COUNT(*) AS customers, SUM(churn) AS churners, ROUND(100.0 * AVG(churn), 1) AS churn_pct
FROM analytics.customers_clean GROUP BY internet_service ORDER BY churn_pct DESC;

\echo '--- 4. Churn rate by payment method'
SELECT payment_method, COUNT(*) AS customers, SUM(churn) AS churners, ROUND(100.0 * AVG(churn), 1) AS churn_pct
FROM analytics.customers_clean GROUP BY payment_method ORDER BY churn_pct DESC;

\echo '--- 5. Churn rate by tenure band (months)'
SELECT CASE WHEN tenure <= 12 THEN '0-12' WHEN tenure <= 24 THEN '13-24' WHEN tenure <= 48 THEN '25-48' ELSE '49-72' END AS tenure_band,
       COUNT(*) AS customers, SUM(churn) AS churners, ROUND(100.0 * AVG(churn), 1) AS churn_pct
FROM analytics.customers_clean GROUP BY 1 ORDER BY MIN(tenure);

\echo '--- 6. Averages: stayed (0) vs churned (1)'
SELECT churn, ROUND(AVG(monthly_charges), 2) AS avg_monthly, ROUND(AVG(tenure), 1) AS avg_tenure
FROM analytics.customers_clean GROUP BY churn ORDER BY churn;
