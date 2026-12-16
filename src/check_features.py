import pandas as pd

from src.db import get_engine


def load_features() -> pd.DataFrame:
    return pd.read_sql("SELECT * FROM analytics.customer_features", get_engine())


def main():
    df = load_features()
    print("Shape:", df.shape)
    print("\nColumn types:")
    print(df.dtypes.to_string())

    print("\nColumns with missing values:")
    nulls = df.isna().sum()
    print(nulls[nulls > 0].to_string())

    numeric = ["senior_citizen", "tenure", "monthly_charges", "total_charges",
               "num_addon_services", "has_internet", "is_autopay", "avg_monthly_spend"]
    print("\nCorrelation with churn:")
    print(df[numeric + ["churn"]].corr()["churn"].drop("churn").round(3)
          .sort_values().to_string())


if __name__ == "__main__":
    main()
