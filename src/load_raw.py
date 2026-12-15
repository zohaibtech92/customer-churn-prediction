import pandas as pd
from sqlalchemy import text

from src.db import get_engine

CSV_PATH = "data/raw/telco_churn.csv"

COLUMNS = [
    "customer_id", "gender", "senior_citizen", "partner", "dependents",
    "tenure", "phone_service", "multiple_lines", "internet_service",
    "online_security", "online_backup", "device_protection", "tech_support",
    "streaming_tv", "streaming_movies", "contract", "paperless_billing",
    "payment_method", "monthly_charges", "total_charges", "churn",
]


def main():
    # dtype=str and keep_default_na=False keep every value exactly as in the file
    df = pd.read_csv(CSV_PATH, dtype=str, keep_default_na=False)
    assert df.shape[1] == len(COLUMNS), f"Expected {len(COLUMNS)} columns, got {df.shape[1]}"
    df.columns = COLUMNS

    engine = get_engine()
    with engine.begin() as conn:
        conn.execute(text("TRUNCATE raw.telco_customers"))
        df.to_sql(
            "telco_customers",
            conn,
            schema="raw",
            if_exists="append",
            index=False,
            method="multi",
            chunksize=1000,
        )
    print(f"Loaded {len(df)} rows into raw.telco_customers")


if __name__ == "__main__":
    main()
