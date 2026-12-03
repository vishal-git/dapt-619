# Coding with an AI agent: GitHub Copilot in VS Code

The prompts from class, ready to copy. They use the repo's credit-default API (`src/credit_api.py`).

## Setup (once)

1. Install the **GitHub Copilot** and **GitHub Copilot Chat** extensions in VS Code, and sign in with your GitHub account.
2. Install the **Python** extension (by Microsoft). Without it, the agent can't find Python and can't run your tests.
3. Open the `dapt-619` folder (File → Open Folder).
4. Tell VS Code which Python to use: `Ctrl+Shift+P` → **Python: Select Interpreter** → pick the `dapt619` conda environment.
5. Open a terminal in VS Code (`` Ctrl+` ``) and check: `python -m pytest -q src/test_credit_api.py` should end with `7 passed`. If `python` isn't found, make Git Bash the default terminal (`Ctrl+Shift+P` → **Terminal: Select Default Profile** → **Git Bash**), open a new terminal, and run `conda activate dapt619`.
6. Open the chat: `Ctrl+Alt+I` (Mac: `Ctrl+Cmd+I`). The mode picker at the bottom of the chat box switches between **Plan**, **Agent** and the other modes.

In a prompt, type `#` and pick a file to attach it. The agent then reads that file without you having to open it.

## Add a feature: plan → build → test → review

Work on a branch, so `main` stays untouched:

```bash
git switch -c predict-batch
```

**1. Plan.** Switch the mode picker to **Plan** and send:

```
#file:src/credit_api.py #file:src/test_credit_api.py
I want a new endpoint: POST /predict_batch that takes a list of applicants and returns one prediction per applicant, in the same order. Show me your plan: what you'll change, how you'll handle an empty list, and which tests you'll add.
```

If the two files don't show up as attachments above the prompt, type `#` and pick them.

**2. Push back.** Read the plan. Change at least one decision you disagree with, for example a limit on the batch size, and say why.

**3. Build and test.** Switch to **Agent** and send:

```
Go ahead with the plan, including my change. Then run pytest on src/test_credit_api.py and show me the result.
```

When the agent asks to run a command, read it before you click **Allow**.

**4. Review.** Open a **new chat** (the **+** at the top), pick a different model if you can, and send:

```
#file:src/credit_api.py #file:src/test_credit_api.py
Review the uncommitted changes in these files against this requirement: POST /predict_batch takes a list of applicants and returns one prediction per applicant, in the same order. List bugs, missed cases, and anything you would not approve.
```

If it finds something real, paste it into the first chat and let the agent fix it.

**5. Check the evidence.** Look at the test results, start the server (`python src/credit_api.py`) and try `/predict_batch` in `http://localhost:8000/docs` with two applicants, then with an empty list. Then commit:

```bash
git add -A && git commit -m "Add /predict_batch"
```

To throw the change away instead: `git restore .` (and `git clean -n` to see new files before deleting them with `git clean -f`).

## Build a skill, then use it

A skill is a short instruction file the agent loads when a task matches its description. This repo already has one: `.github/skills/data-quality-check/SKILL.md`. The prompt below writes a new one in the same place, replacing it; `git restore .github/skills` brings the repo's copy back. In **Agent** mode:

```
In the homework, we checked whether the churn data could be trusted. I want to reuse that process on any CSV. Create an agent skill in .github/skills/data-quality-check/SKILL.md: frontmatter with a name and a description that says when to use it, then numbered steps: load with Polars, look for duplicates, missing values and placeholders, impossible values, inconsistent labels; never edit the raw file; write a markdown report and pytest tests. Keep it under 40 lines.
```

Read the **description** it wrote: the agent uses it to decide when the skill applies. Then open a **new chat** and ask:

```
Can data/heart.csv be trusted?
```

If the agent doesn't pick up the skill on its own, attach it (`#` → `SKILL.md`) and add "follow this skill".
