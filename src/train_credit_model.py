# Train the credit-default model that src/credit_api.py serves.
# run from the repo root:  python src/train_credit_model.py
#
# The Optuna scripts (optuna_1.py, optuna_2_cv.py) tune XGBoost on all 55 columns. For the API
# we keep six columns a person can actually fill in, and pick the settings by hand.
import json
from pathlib import Path

import pandas as pd
import xgboost as xgb
from sklearn.metrics import roc_auc_score
from sklearn.model_selection import train_test_split

ROOT = Path(__file__).resolve().parent.parent
SEED = 314

# readable name in the API  ->  column name in the data
FEATURES = {
    "credit_limit": "LIMIT_BAL",             # credit limit in NT dollars
    "age": "AGE",
    "avg_utilization": "utilization_avg",    # average bill / credit limit over 6 months
    "pay_to_bill_ratio": "pay_to_billed_ratio",  # total paid / total billed over 6 months
    "total_paid_6m": "pay_amt_total",        # total paid over 6 months
    "months_2_late": "pay_bucket_2_count",   # months (out of 6) with a payment 2 months late
}

# hand-picked settings: shallow trees and a small learning rate, like the ones optuna_2_cv.py
# preferred. They were not tuned on these six columns.
PARAMS = {
    "max_depth": 3,
    "min_child_weight": 0.03,
    "learning_rate": 0.05,
    "subsample": 0.8,
    "n_estimators": 200,
    "objective": "binary:logistic",
    "eval_metric": "auc",
    "random_state": SEED,
}

df = pd.read_csv(ROOT / "data" / "credit_default_model_data.csv")
X = df[list(FEATURES.values())]
y = df["default payment next month"]

X_train, X_val, y_train, y_val = train_test_split(
    X, y, test_size=0.2, stratify=y, random_state=SEED
)

model = xgb.XGBClassifier(**PARAMS)
model.fit(X_train, y_train, verbose=False)
auc = roc_auc_score(y_val, model.predict_proba(X_val)[:, 1])
print(f"Validation AUC with {len(FEATURES)} features: {auc:.3f}")

# save the model and a small description of it next to each other
models_dir = ROOT / "models"
models_dir.mkdir(exist_ok=True)
model.save_model(models_dir / "credit_model.json")
meta = {"features": FEATURES, "validation_auc": round(auc, 4), "params": PARAMS}
(models_dir / "credit_model_meta.json").write_text(json.dumps(meta, indent=2))
print("Saved models/credit_model.json and models/credit_model_meta.json")
