# Turn free-text customer comments into table columns.
# run from the repo root:  python src/llm_extract.py
from typing import Literal

import pandas as pd
from pydantic import BaseModel

from llm_client import get_client

client, MODEL = get_client()


# the columns we want, and the only values each one may take
class CommentInfo(BaseModel):
    reason: Literal["price", "service", "competitor", "coverage", "moving", "no_longer_needed", "other"]
    sentiment: Literal["negative", "neutral", "positive"]
    mentions_competitor: bool
    competitor_name: str | None


INSTRUCTIONS = (
    "You label notes from telecom customers who are cancelling. "
    "Pick the single main reason. If a competitor's offer is the main reason, use 'competitor'. "
    "Use competitor_name only if a competitor is named in the note."
)

comments = pd.read_csv("data/customer_comments.csv")
rows = []
for _, c in comments.iterrows():
    response = client.chat.completions.parse(
        model=MODEL,
        messages=[
            {"role": "system", "content": INSTRUCTIONS},
            {"role": "user", "content": c["comment"]},
        ],
        response_format=CommentInfo,   # the model must answer in exactly this shape
        temperature=0,
    )
    info = response.choices[0].message.parsed   # a CommentInfo object, already checked by Pydantic
    rows.append({"customer_id": c["customer_id"], **info.model_dump(), "comment": c["comment"]})

labeled = pd.DataFrame(rows)
labeled.to_csv("data/customer_comments_labeled.csv", index=False)

pd.set_option("display.width", 160, "display.max_colwidth", 60)
print(labeled.drop(columns="comment"))
print("\nReasons:\n", labeled["reason"].value_counts())
