# Hyperparameter tuning with Optuna

All scripts use `data/credit_default_model_data.csv` (30,000 credit-card customers; the target is `default payment next month`). Run them from the repo root with the course environment active (`conda activate dapt619`).

## From untuned to tuned

```bash
python src/optuna_1.py
```

The script does two things:

1. Trains XGBoost with its default settings and prints the validation AUC (about 0.731). This is the starting point.
2. Runs 30 Optuna trials over wide ranges for `max_depth`, `min_child_weight`, `learning_rate` and `subsample`, and prints the best AUC (about 0.754) with the settings that gave it.

The script uses the same random seed (314) everywhere, so a run gives the same trials each time: the best is `max_depth` 6, `min_child_weight` 10, `learning_rate` 0.10, `subsample` 1.0. Your numbers may differ slightly on another operating system.

The trials are stored in `optuna_credit.db` (a SQLite file in the folder you run from), so you can look at every trial afterwards. Running the script a second time adds 30 more trials to the same study. To start over, delete `optuna_credit.db`.

## Cross-validation inside the objective

```bash
python src/optuna_2_cv.py
```

The same search as `optuna_1.py`, but each trial trains on three different splits (3-fold cross-validation) and reports the average AUC. The script also prints the AUC on each fold: notice how much they differ (about 0.05), which is more than the 0.02 that tuning gained. With a single split, the winning settings can just be the ones that happen to suit those particular rows.

## The dashboard

```bash
optuna-dashboard sqlite:///optuna_credit.db
```

Open the link it prints (http://127.0.0.1:8080). Pick a study on the left and look at:

- **History**: the score of every trial, and the best so far.
- **Slice** and **Contour**: which values of each hyperparameter did well.
- **Hyperparameter importance**: which settings mattered most.

Press `Ctrl+C` in the terminal to stop the dashboard.

## The pieces in both scripts

```python
def objective(trial):                     # one trial = one set of settings
    lr = trial.suggest_float("learning_rate", 0.01, 0.3, step=0.01)
    ...                                   # train a model with these settings
    return auc                            # the number Optuna tries to improve

study = optuna.create_study(direction="maximize", storage="sqlite:///optuna_credit.db")
study.optimize(objective, n_trials=30)
print(study.best_params)
```
