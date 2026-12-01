# Your first LLM API call (tutorial: fill in each step).
# run from the repo root:  python src/openai_api_text_tutorial.py
# needs GITHUB_TOKEN=... (free, GitHub Models) or OPENAI_API_KEY=... in .env (see llm_client.py)
from llm_client import get_client

# step 1: create the client (get_client reads the key from .env and picks the model)
# --

# step 2: send one user message with client.chat.completions.create(model=..., messages=[...])
# --

# step 3: print the reply: response.choices[0].message.content
# --
