CREATE OR REPLACE VIEW analytics.customer_features AS
SELECT
    c.*,
    (  (online_security   = 'Yes')::int
     + (online_backup     = 'Yes')::int
     + (device_protection = 'Yes')::int
     + (tech_support      = 'Yes')::int
     + (streaming_tv      = 'Yes')::int
     + (streaming_movies  = 'Yes')::int )          AS num_addon_services,
    (internet_service <> 'No')::int                AS has_internet,
    (payment_method LIKE '%(automatic)')::int      AS is_autopay,
    CASE
        WHEN tenure <= 12 THEN '0-12'
        WHEN tenure <= 24 THEN '13-24'
        WHEN tenure <= 48 THEN '25-48'
        ELSE '49-72'
    END                                            AS tenure_group,
    ROUND(COALESCE(total_charges / NULLIF(tenure, 0), monthly_charges), 2) AS avg_monthly_spend
FROM analytics.customers_clean AS c;
