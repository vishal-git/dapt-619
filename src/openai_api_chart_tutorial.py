# Send a chart image to a vision-capable model and ask it to explain the chart (tutorial).
# run from the repo root:  python src/openai_api_chart_tutorial.py
# needs GITHUB_TOKEN=... (free, GitHub Models) or OPENAI_API_KEY=... in .env (see llm_client.py)
import base64

from llm_client import get_client

chart_path = "./data/optuna_chart.png"

# step 1: create the client
# --

# step 2: read the image file in binary mode and base64-encode it to a string
# --

# step 3: send one user message whose content is a list: a "text" part with your question,
#         and an "image_url" part with url f"data:image/png;base64,{base64_image}"
# --

# step 4: print the reply
# --
