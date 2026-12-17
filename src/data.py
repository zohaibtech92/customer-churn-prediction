import pandas as pd
from sklearn.model_selection import train_test_split

from src.db import get_engine

RANDOM_STATE = 42


def load_clean() -> pd.DataFrame:
    return pd.read_sql("SELECT * FROM analytics.customers_clean ORDER BY customer_id", get_engine())


def split_data(df: pd.DataFrame):
    X = df.drop(columns=["customer_id", "churn"])
    y = df["churn"]
    return train_test_split(
        X, y, test_size=0.2, stratify=y, random_state=RANDOM_STATE
    )
