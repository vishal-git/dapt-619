# The same search as optuna_1.py, but each trial is scored with 3-fold cross-validation
# instead of one split.
# run from the repo root:  python src/optuna_2_cv.py
#
# Why: with one validation split, 30 trials can find settings that happen to suit *those*
# 1,000 rows. Averaging over 3 folds makes a lucky split much less likely to win.
import pandas as pd
import optuna
import xgboost as xgb
from sklearn.model_selection import StratifiedKFold, cross_val_score

SEED = 314  # the same seed everywhere, so every run gives the same trials

df = pd.read_csv("./data/credit_default_model_data.csv")
df_sample = df.sample(n=5000, random_state=SEED)
X = df_sample.drop(columns=["default payment next month", "group"])
y = df_sample["default payment next month"]

folds = StratifiedKFold(n_splits=3, shuffle=True, random_state=SEED)

study2 = optuna.create_study(
    study_name="credit_default_cross_validation",
    direction="maximize",
    storage="sqlite:///optuna_credit.db",
    load_if_exists=True,
    sampler=optuna.samplers.TPESampler(seed=SEED),
)

def objective(trial):
    params = {
        "max_depth": trial.suggest_int("max_depth", 2, 8),
        "min_child_weight": trial.suggest_int("min_child_weight", 1, 10),
        "learning_rate": trial.suggest_float("learning_rate", 0.01, 0.3, step=0.01),
        "subsample": trial.suggest_float("subsample", 0.5, 1.0, step=0.1),
        "objective": "binary:logistic",
        "n_estimators": 100,
        "random_state": SEED,
    }
    model = xgb.XGBClassifier(**params)
    # three AUCs, one per fold; the trial's score is their average
    aucs = cross_val_score(model, X, y, cv=folds, scoring="roc_auc")
    trial.set_user_attr("fold_aucs", [round(a, 4) for a in aucs])
    return aucs.mean()

study2.optimize(objective, n_trials=30)

print("Best mean AUC:", round(study2.best_value, 4))
print("AUC on each fold:", study2.best_trial.user_attrs["fold_aucs"])
print("Best params:", study2.best_params)
