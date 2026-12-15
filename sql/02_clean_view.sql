CREATE OR REPLACE VIEW analytics.customers_clean AS
SELECT
    customer_id,
    gender,
    senior_citizen::int                          AS senior_citizen,
    partner,
    dependents,
    tenure::int                                  AS tenure,
    phone_service,
    multiple_lines,
    internet_service,
    online_security,
    online_backup,
    device_protection,
    tech_support,
    streaming_tv,
    streaming_movies,
    contract,
    paperless_billing,
    payment_method,
    monthly_charges::numeric(8,2)                AS monthly_charges,
    NULLIF(TRIM(total_charges), '')::numeric(10,2) AS total_charges,
    (churn = 'Yes')::int                         AS churn
FROM raw.telco_customers;
