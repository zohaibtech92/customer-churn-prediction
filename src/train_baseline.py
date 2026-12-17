import joblib
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score, average_precision_score, confusion_matrix,
    f1_score, precision_score, recall_score, roc_auc_score,
)
from sklearn.model_selection import StratifiedKFold, cross_val_score

from src.data import RANDOM_STATE, load_clean, split_data
from src.pipeline import build_pipeline


def main():
    df = load_clean()
    X_train, X_test, y_train, y_test = split_data(df)
    print(f"Train: {X_train.shape}, Test: {X_test.shape}")
    print(f"Churn rate  train: {y_train.mean():.4f}  test: {y_test.mean():.4f}")

    pipe = build_pipeline(LogisticRegression(max_iter=1000))

    # Cross-validation on the training set only. The whole pipeline is refit
    # inside every fold, so imputing and scaling never see the validation fold.
    cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=RANDOM_STATE)
    cv_auc = cross_val_score(pipe, X_train, y_train, cv=cv, scoring="roc_auc")
    print(f"\n5-fold CV ROC-AUC: {cv_auc.mean():.4f} (+/- {cv_auc.std():.4f})")

    pipe.fit(X_train, y_train)
    proba = pipe.predict_proba(X_test)[:, 1]
    pred = (proba >= 0.5).astype(int)

    print("\nTest set, threshold 0.5:")
    print(f"  Accuracy : {accuracy_score(y_test, pred):.4f}")
    print(f"  Precision: {precision_score(y_test, pred):.4f}")
    print(f"  Recall   : {recall_score(y_test, pred):.4f}")
    print(f"  F1       : {f1_score(y_test, pred):.4f}")
    print(f"  ROC-AUC  : {roc_auc_score(y_test, proba):.4f}")
    print(f"  PR-AUC   : {average_precision_score(y_test, proba):.4f}")

    tn, fp, fn, tp = confusion_matrix(y_test, pred).ravel()
    print("\nConfusion matrix (test):")
    print(f"  stayed, predicted stayed  (TN): {tn}")
    print(f"  stayed, predicted churn   (FP): {fp}")
    print(f"  churned, predicted stayed (FN): {fn}")
    print(f"  churned, predicted churn  (TP): {tp}")

    joblib.dump(pipe, "models/baseline_logreg.joblib")
    print("\nSaved models/baseline_logreg.joblib")


if __name__ == "__main__":
    main()
