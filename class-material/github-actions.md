# GitHub Actions: run your tests on every push

GitHub Actions gives you a fresh computer in the cloud that runs your tests every time you push. If a test fails, GitHub shows a red ✗ next to the commit; if everything passes, a green ✓.

We'll add it to your homework repo. Your homework is already submitted, so we work on a **new branch** and leave `main` exactly as you submitted it.

## Steps

1. In Git Bash, go to your homework repo and make sure it's up to date:

   ```bash
   cd dapt619-churn-<your-last-name>
   git status            # should say "nothing to commit, working tree clean"
   git pull
   ```

2. Create a branch for this exercise:

   ```bash
   git switch -c ci
   ```

3. Copy the workflow file from the course repo into a `.github/workflows/` folder:

   ```bash
   mkdir -p .github/workflows
   cp ../dapt-619/class-material/templates/tests.yml .github/workflows/tests.yml
   ```

   (Run `git pull` in `../dapt-619` first if the file isn't there.)

4. Open `.github/workflows/tests.yml` in VS Code and read it. It says: on every push, check out the repo, install Python 3.12, install four packages, and run `pytest -v tests/test_cleaning.py`.

5. Commit and push the branch:

   ```bash
   git add .github/workflows/tests.yml
   git commit -m "Run the cleaning tests on every push"
   git push -u origin ci
   ```

6. On GitHub, open your repo and click the **Actions** tab. You'll see a run called *tests*. Click it to watch each step. It takes about a minute.

7. Break it on purpose: change one expected value in `tests/test_cleaning.py`, commit, and push. The new run turns red, and the log shows which test failed. Undo the change, commit, push, and it turns green again.

## Why only `test_cleaning.py`?

`tests/test_raw_data.py` is *supposed* to fail: those failures are how you found the problems in the raw data. CI should guard your **code** (does `clean()` still do its job?), so it runs the cleaning tests.

## Why only four packages?

The runner starts from an empty computer every time, so every package is downloaded on every run. Your full `requirements.txt` includes PyTorch (for TabICL), which is about 2 GB on Linux. The cleaning tests only need Polars, pandas, PyArrow and pytest.

The `pip install` line has no version numbers, so each run installs the latest release of each package. The versions on the runner can therefore differ from the ones on your laptop. To make them match, pin each package the way `requirements.txt` does:

```yaml
        run: pip install polars==2.1.0 pandas==3.1.1 pyarrow==26.0.1 pytest==9.2.0
```

## If the run fails right away

- **`ModuleNotFoundError: No module named 'cleaning'`**: your `pyproject.toml` (with `pythonpath = ["src"]`) must be committed at the repo root.
- **`FileNotFoundError: data/raw/churn_raw.csv`**: a test reads the raw file, so the file must be committed.
- **`ModuleNotFoundError` for another package**: add it to the `pip install` line.
