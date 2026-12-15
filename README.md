# Customer Churn Prediction

Predicting telecom customer churn with PostgreSQL, scikit-learn, SHAP, FastAPI and Docker.

## Progress
- Step 1: Project setup, virtual environment, database and raw data download
- Step 2: Loaded the raw CSV into PostgreSQL (`raw.telco_customers`, all TEXT) and created the typed view `analytics.customers_clean`; 11 blank `TotalCharges` values become NULL

## Data
IBM Telco Customer Churn (7,043 rows, 21 columns). Download it into `data/raw/telco_churn.csv` from
https://raw.githubusercontent.com/IBM/telco-customer-churn-on-icp4d/master/data/Telco-Customer-Churn.csv
