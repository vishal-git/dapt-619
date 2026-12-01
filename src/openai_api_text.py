# Your first LLM API call.
# run from the repo root:  python src/openai_api_text.py
# needs GITHUB_TOKEN=... (free, GitHub Models) or OPENAI_API_KEY=... in .env (see llm_client.py)
from llm_client import get_client

client, MODEL = get_client()

response = client.chat.completions.create(
    model=MODEL,
    messages=[
        {"role": "user", "content": "Describe an AI learning about humans for the first time, using only two silly sentences."}
    ],
)

print(response.choices[0].message.content)
