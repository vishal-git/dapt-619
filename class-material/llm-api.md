# Calling an LLM from Python

The scripts use **OpenAI's API** through the `openai` Python library. The API is not free: OpenAI asks for a payment card and a small prepaid credit before the first call works. The scripts below cost well under a cent per run.

## 1. Create a key

1. Sign in at [platform.openai.com](https://platform.openai.com) (or create an account).
2. Under **Billing**, add a payment method and a small prepaid credit.
3. Under **API keys**, click **Create new secret key** and copy it (it starts with `sk-`). OpenAI shows it only once.

## 2. Save it in a `.env` file

In the repo root (`dapt-619/`), create a file named `.env`:

```bash
echo "OPENAI_API_KEY=sk-paste_yours_here" > .env
cat .env
```

`.env` is listed in `.gitignore`, so git will not commit it. Never paste a key into a script you commit: bots scan GitHub for leaked keys within minutes.

To try a different model, add a line `LLM_MODEL=...` to `.env` with the model's name.

Other providers, some with free tiers (Google Gemini, Groq), accept the same code: `OpenAI(base_url="<their address>", api_key=...)`.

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
- **`GitHub Models was shut down`**: an older version of these notes used a GitHub token. Replace the `GITHUB_TOKEN=...` line in `.env` with `OPENAI_API_KEY=...`.
- **`401 Unauthorized`**: the key is wrong, was copied with a missing character, or was deleted. Create a new one.
- **`429` with "insufficient_quota"**: the account has no prepaid credit left. Add credit under **Billing**.
- **`429 Too Many Requests`** (without "quota"): too many calls in a short time. Wait a minute and try again.
