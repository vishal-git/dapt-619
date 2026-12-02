# Step 1: XGBoost with its default settings (no tuning).
# Step 2: 30 Optuna trials over wide ranges for four hyperparameters.
# run from the repo root:  python src/optuna_1.py
import pandas as pd
from sklearn.model_selection import train_test_split
import optuna
import xgboost as xgb
from sklearn.metrics import roc_auc_score

SEED = 314  # the same seed everywhere, so every run gives the same trials

# load the dataset
df = pd.read_csv("./data/credit_default_model_data.csv")

# for quick demo, take a 5000-sample subset
df_sample = df.sample(n=5000, random_state=SEED)

# set the target vector and features matrix
X = df_sample.drop(columns=['default payment next month', 'group'])
y = df_sample['default payment next month']

# split into train and validation sets
X_train, X_val, y_train, y_val = train_test_split(
    X, y, test_size=0.2, stratify=y, random_state=SEED
)
print(f"Training samples: {len(X_train)}, Validation samples: {len(X_val)}")

# the starting point: XGBoost with its default settings, no tuning
baseline = xgb.XGBClassifier(objective="binary:logistic", eval_metric="auc", random_state=SEED)
baseline.fit(X_train, y_train, verbose=False)
baseline_auc = roc_auc_score(y_val, baseline.predict_proba(X_val)[:, 1])
print("AUC with default settings (no tuning):", round(baseline_auc, 4))

# create a study object
study1 = optuna.create_study(
    study_name="credit_default_one_split",
    direction="maximize",
    storage="sqlite:///optuna_credit.db",  # store results in a database file
    load_if_exists=True,
    sampler=optuna.samplers.TPESampler(seed=SEED),  # same suggestions on every run
)

def objective(trial):
    # suggest hyperparameter values for this trial:
    params = {
        "max_depth": trial.suggest_int("max_depth", 2, 8),
        "min_child_weight": trial.suggest_int("min_child_weight", 1, 10),
        "learning_rate": trial.suggest_float("learning_rate", 0.01, 0.3, step=0.01),
        "subsample": trial.suggest_float("subsample", 0.5, 1.0, step=0.1),
        "objective": "binary:logistic",
        "eval_metric": "auc",
        "n_estimators": 100,
        "random_state": SEED,
    }
    # train the model
    model = xgb.XGBClassifier(**params)
    model.fit(X_train, y_train, verbose=False)
    # compute validation AUC for this trial
    y_pred = model.predict_proba(X_val)[:, 1]
    auc = roc_auc_score(y_val, y_pred)
    return auc

# run the optimization for a limited number of trials (for a demo)
study1.optimize(objective, n_trials=30)

print("AUC with default settings (no tuning):", round(baseline_auc, 4))
print("Best AUC after tuning:", round(study1.best_value, 4))
print("Best params:", study1.best_params)
