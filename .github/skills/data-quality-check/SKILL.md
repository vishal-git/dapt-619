---
name: data-quality-check
description: Check a CSV file for data-quality problems (duplicates, missing values, impossible values, inconsistent labels) and write the findings as a short report plus pytest tests. Use when the user asks whether a dataset can be trusted, asks for a data-quality check, or adds a new raw data file.
---

# Data-quality check

Follow these steps for the CSV file the user names. If they don't name one, ask which file.

1. **Load it with Polars** (`pl.read_csv`) and report the number of rows and columns and each column's type.
2. **Look for these problems**, one column at a time, and count the rows affected:
   - duplicate rows, and duplicate values in any column that looks like an ID
   - missing values (also empty strings, `"NA"`, `"?"`, `-1` or `999` used as placeholders)
   - impossible values (negative ages or charges, dates in the future, percentages above 100)
   - the same category written different ways (`"Yes"`, `"yes"`, `"Y"`)
   - a target column with unexpected values
3. **Do not change the data file.** Raw data is read-only.
4. **Write the report** to `reports/data_quality_<file name>.md` with one table:
   `| # | Problem | Column | Rows affected | How it was found |`
   Then list the decisions a person has to make (drop, fix, or keep), without making them.
5. **Write pytest tests** in `tests/test_<file name>_quality.py`, one test per problem, stating what the data *should* look like. They are expected to fail on the raw file.
6. **Run the tests** with `pytest -v` and paste the summary line into the report.
7. Finish with a three-line summary in the chat: how many problems, the worst one, and what needs a human decision.
