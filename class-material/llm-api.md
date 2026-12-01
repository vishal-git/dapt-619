# Calling an LLM from Python

We'll use **GitHub Models**: free, rate-limited access to several LLMs (including OpenAI's) with your GitHub account. No credit card is needed. The scripts use the `openai` Python library, which works with GitHub Models by pointing it at a different URL.

## 1. Create a token (about 2 minutes)

1. On GitHub, click your profile picture → **Settings** → **Developer settings** (bottom of the left menu) → **Personal access tokens** → **Fine-grained tokens** → **Generate new token**.
2. Name it `dapt619-models`, set an expiration (30 days is fine), and under **Permissions** find **Models** and set it to **Read-only**. Nothing else is needed.
3. Click **Generate token** and copy it (it starts with `github_pat_`). GitHub shows it only once.

## 2. Save it in a `.env` file

In the repo root (`dapt-619/`), create a file named `.env`:

```bash
echo "GITHUB_TOKEN=github_pat_paste_yours_here" > .env
cat .env
```

`.env` is listed in `.gitignore`, so git will not commit it. Never paste a token into a script you commit: bots scan GitHub for leaked keys within minutes.

If you have an OpenAI API key with credit instead, put `OPENAI_API_KEY=sk-...` in `.env`; the scripts use whichever key they find.

## 3. Run the scripts

From the repo root, with `conda activate dapt619`:

| Script | What it shows |
|---|---|
| `python src/openai_api_text.py` | your first call |
| `python src/llm_memory.py` | the model forgets everything between calls unless you send the conversation again |
| `python src/llm_extract.py` | turns customer comments into table columns (`reason`, `sentiment`, …) with a fixed schema |
| `python src/openai_api_chart.py` | sends a chart image and asks the model to explain it |

`src/llm_client.py` creates the client for all of them. `data/customer_comments.csv` is made-up data (`python src/make_customer_comments.py` recreates it).

## If something goes wrong

- **`No API key found`**: `.env` is missing, misspelled, or not in the folder you ran the script from. Run scripts from the repo root.
- **`401 Unauthorized`**: the token is wrong or expired, or it doesn't have **Models: Read-only**.
- **`429 Too Many Requests`**: the free tier has per-minute and per-day limits. Wait a minute and try again.
