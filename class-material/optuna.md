# Hyperparameter tuning with Optuna

All scripts use `data/credit_default_model_data.csv` (30,000 credit-card customers; the target is `default payment next month`). Run them from the repo root with the course environment active (`conda activate dapt619`).

## The three rounds

| Script | What it searches | Trials |
|---|---|---|
| `src/optuna_1.py` | wide ranges for `max_depth`, `min_child_weight`, `learning_rate` | 30 |
| `src/optuna_2.py` | narrower ranges, around what round 1 found | 30 |
| `src/optuna_3.py` | fixes `max_depth` and `min_child_weight`; tunes `learning_rate` and `subsample` | 20 |

```bash
python src/optuna_1.py
python src/optuna_2.py
python src/optuna_3.py
```

Each script stores its trials in `optuna_credit.db` (a SQLite file in the folder you run from), so you can look at every trial afterwards.

## Round 4: cross-validation inside the objective

```bash
python src/optuna_4_cv.py
```

Same search as round 3, but each trial trains on three different splits (3-fold cross-validation) and reports the average AUC. The script also prints the AUC on each fold: notice how much they differ. With a single split, the winning settings can just be the ones that happen to suit those particular rows.

## The dashboard

```bash
optuna-dashboard sqlite:///optuna_credit.db
```

Open the link it prints (http://127.0.0.1:8080). Pick a study on the left and look at:

- **History**: the score of every trial, and the best so far.
- **Slice** and **Contour**: which values of each hyperparameter did well.
- **Hyperparameter importance**: which settings mattered most.

Press `Ctrl+C` in the terminal to stop the dashboard.

## The pieces in every script

```python
def objective(trial):                     # one trial = one set of settings
    lr = trial.suggest_float("learning_rate", 0.01, 0.05, step=0.01)
    ...                                   # train a model with these settings
    return auc                            # the number Optuna tries to improve

study = optuna.create_study(direction="maximize", storage="sqlite:///optuna_credit.db")
study.optimize(objective, n_trials=20)
print(study.best_params)
```
