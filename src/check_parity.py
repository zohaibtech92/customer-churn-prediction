import numpy as np
import pandas as pd

from src.db import get_engine
from src.features import add_features

COMPARE = ["num_addon_services", "has_internet", "is_autopay", "tenure_group", "avg_monthly_spend"]


def main():
    engine = get_engine()
    sql = pd.read_sql("SELECT * FROM analytics.customer_features ORDER BY customer_id", engine)
    clean = pd.read_sql("SELECT * FROM analytics.customers_clean ORDER BY customer_id", engine)
    py = add_features(clean.drop(columns=["customer_id", "churn"]))

    ok = True
    for col in COMPARE:
        if col == "avg_monthly_spend":
            same = np.allclose(sql[col], py[col], atol=0.0051, equal_nan=True)
        else:
            same = (sql[col].to_numpy() == py[col].to_numpy()).all()
        print(f"{col:<20} {'MATCH' if same else 'DIFFERENT'}")
        ok = ok and same
    print("\nSQL and Python features agree." if ok else "\nMISMATCH: fix before continuing.")


if __name__ == "__main__":
    main()
