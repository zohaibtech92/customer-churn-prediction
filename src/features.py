import numpy as np
import pandas as pd
from sklearn.preprocessing import FunctionTransformer

ADDON_COLUMNS = [
    "online_security", "online_backup", "device_protection",
    "tech_support", "streaming_tv", "streaming_movies",
]

NUMERIC_FEATURES = [
    "senior_citizen", "tenure", "monthly_charges", "total_charges",
    "num_addon_services", "has_internet", "is_autopay", "avg_monthly_spend",
]

CATEGORICAL_FEATURES = [
    "gender", "partner", "dependents", "phone_service", "multiple_lines",
    "internet_service", "online_security", "online_backup", "device_protection",
    "tech_support", "streaming_tv", "streaming_movies", "contract",
    "paperless_billing", "payment_method", "tenure_group",
]


def add_features(df: pd.DataFrame) -> pd.DataFrame:
    """Python version of the SQL view analytics.customer_features.

    Works on one row or many rows, and uses no fitted values, so it is safe to
    run on any data without leakage.
    """
    df = df.copy()
    df["num_addon_services"] = (df[ADDON_COLUMNS] == "Yes").sum(axis=1)
    df["has_internet"] = (df["internet_service"] != "No").astype(int)
    df["is_autopay"] = df["payment_method"].str.endswith("(automatic)").astype(int)
    df["tenure_group"] = pd.cut(
        df["tenure"],
        bins=[-1, 12, 24, 48, np.inf],
        labels=["0-12", "13-24", "25-48", "49-72"],
    ).astype(str)
    safe_tenure = df["tenure"].replace(0, np.nan)
    df["avg_monthly_spend"] = np.where(
        df["tenure"] > 0, df["total_charges"] / safe_tenure, df["monthly_charges"]
    )
    return df


def feature_adder() -> FunctionTransformer:
    return FunctionTransformer(add_features, validate=False)
