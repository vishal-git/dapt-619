# Send a chart image to a vision-capable model and ask it to explain the chart.
# run from the repo root:  python src/openai_api_chart.py
# needs GITHUB_TOKEN=... (free, GitHub Models) or OPENAI_API_KEY=... in .env (see llm_client.py)
import base64

from llm_client import get_client

client, MODEL = get_client()   # gpt-4.1-mini can read images

chart_path = "./data/optuna_chart.png"

# a local image is sent as text: base64-encode the bytes
with open(chart_path, "rb") as image_file:
    base64_image = base64.b64encode(image_file.read()).decode('utf-8')

chart_response = client.chat.completions.create(
    model=MODEL,
    messages=[
        {
            "role": "user",
            "content": [
                {
                    "type": "text",
                    "text": "Please analyze this Optuna hyperparameter optimization chart and provide a detailed explanation. Include: 1) What type of chart/visualization this is, 2) What hyperparameters are being shown, 3) What the trends and patterns indicate, 4) Any insights about the optimization process, and 5) Recommendations based on the results."
                },
                {
                    "type": "image_url",
                    "image_url": {
                        "url": f"data:image/png;base64,{base64_image}"
                    }
                }
            ]
        }
    ],
    max_tokens=1000
)

print("\n" + "="*80)
print("OPTUNA CHART ANALYSIS")
print("="*80)
print(chart_response.choices[0].message.content)