# Coding with an AI agent: GitHub Copilot CLI

The prompts from class, ready to copy. They use the repo's credit-default API (`src/credit_api.py`).

Copilot CLI runs inside your terminal (Git Bash), so it uses the same Python and conda environment you already use for the course.

## Setup

1. Install Copilot CLI from Git Bash (once):

   ```bash
   winget install GitHub.Copilot
   ```

   Then close Git Bash and open a new window, so it finds the `copilot` command.
2. In Git Bash, go to the repo and activate the course environment:

   ```bash
   cd dapt-619
   conda activate dapt619
   python -m pytest -q src/test_credit_api.py   # should end with 7 passed
   git switch -c predict-batch                  # work on a branch, so main stays untouched
   ```

3. Start Copilot: `copilot`. If it asks whether you trust the files in this folder, say yes.
4. Type `/login` and follow the steps to sign in with your GitHub account.

## The few commands you need

| What | How |
|---|---|
| Attach a file to a prompt | `@` followed by the path, e.g. `@src/credit_api.py` (Tab completes the path) |
| Switch to plan mode and back | `Shift+Tab` cycles the modes (shown below the prompt). Plan mode only plans; it doesn't edit files. |
| Pick a model | `/model` |
| Start a new conversation | `/new` |
| Run a shell command yourself | Start the line with `!`, e.g. `!git status` |
| See the available commands | `/help` |
| Quit | `/exit` |

When Copilot wants to run a command or edit a file, it asks first. Read the request before you choose **Yes**.

## Add a feature: plan → build → test → review

You should be on the `predict-batch` branch from the setup (`!git branch` shows it from inside Copilot).

**1. Plan.** Press `Shift+Tab` until plan mode is on, then paste the prompt below. Before you press Enter, add these two files at the end with `@`:

- `@src/credit_api.py`
- `@src/test_credit_api.py`

```
I would like to add a new endpoint: POST /predict_batch, which takes a list of applicants and returns one prediction per applicant, in the same order. Could you show me your plan first? Please also save the plan as an HTML file named plan.html in the repo root, so that I can review it in a browser, and give me its full Windows path.
```

To read the plan in a browser:

1. Copy the Windows path Copilot prints (it looks like `C:\Users\you\...\dapt-619\plan.html`).
2. Press `Windows + R`, paste the path, and press Enter.

`plan.html` is listed in `.gitignore`, so it won't end up in your commit. If you ask Copilot to change the plan, ask it to update `plan.html` too, then refresh the browser tab.

**2. Push back.** Read the plan and answer any questions it asks. Change at least one decision you disagree with, for example a limit on the batch size, and say why.

**3. Build and test.** Press `Shift+Tab` until you're back in the standard mode (not autopilot), then send:

```
Sounds good; please go ahead with the plan, including my change. Then run pytest on src/test_credit_api.py and show me the result.
```

**4. Review.** Type `/new` to start a fresh conversation, and `/model` to pick a different model if you can. Paste the prompt below. Before you press Enter, add these three files at the end with `@`:

- `@plan.html`
- `@src/credit_api.py`
- `@src/test_credit_api.py`

```
Could you check the uncommitted changes in these files against the attached plan? I would like to know if you find any mistakes or omissions. Also, if you were to recommend one improvement, what would it be?
```

If it finds something real, describe the problem in a prompt and let Copilot fix it.

**5. Check the evidence.** Look at the test results. In a **second** Git Bash window (with `dapt619` active), start the server with `python src/credit_api.py` and try `/predict_batch` at `http://localhost:8000/docs` with two applicants, then with an empty list. Then commit:

```bash
git add -A && git commit -m "Add /predict_batch"
```

To throw the change away instead: `git restore .` (and `git clean -n` to see new files before deleting them with `git clean -f`).

## To try at home: build a skill, then use it

A skill is a short instruction file the agent loads when a task matches its description. It does for instructions what a function does for code: if you give the agent the same instructions more than two times, write them down once as a skill. This repo already has one: `.github/skills/data-quality-check/SKILL.md`. The prompt below writes a new one in the same place, replacing it; `git restore .github/skills` brings the repo's copy back.

```
In the homework, we checked whether the churn data could be trusted. I would like to reuse that process on any CSV. Could you create an agent skill in .github/skills/data-quality-check/SKILL.md? It should have frontmatter with a name and a description that says when to use it, then numbered steps: load with Polars; look for duplicates, missing values and placeholders, impossible values, and inconsistent labels; never edit the raw file; write a markdown report and pytest tests. Please keep it under 40 lines.
```

Read the **description** it wrote: the agent uses it to decide when the skill applies. Then type `/new` (and `/skills reload` if `/skills list` doesn't show the new skill), and ask:

```
Can data/heart.csv be trusted?
```

If Copilot doesn't use the skill on its own, attach it (`@.github/skills/data-quality-check/SKILL.md`) and add "Please follow this skill."
