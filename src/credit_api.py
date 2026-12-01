# A small API that serves the credit-default model.
# run from the repo root:  python src/credit_api.py
# then open http://localhost:8000/docs in a browser
import json
from pathlib import Path

import pandas as pd
import uvicorn
import xgboost as xgb
from fastapi import FastAPI
from pydantic import BaseModel, Field

ROOT = Path(__file__).resolve().parent.parent   # works no matter which folder you start from

# load the model once, when the server starts (not on every request)
model = xgb.XGBClassifier()
model.load_model(ROOT / "models" / "credit_model.json")
FEATURES = json.loads((ROOT / "models" / "credit_model_meta.json").read_text())["features"]

app = FastAPI(title="Credit Default API", description="Will this customer miss next month's payment?")


# the "order form": what a request must contain, with types and allowed ranges
class Applicant(BaseModel):
    credit_limit: float = Field(gt=0, description="Credit limit (NT dollars)", examples=[50000])
    age: int = Field(ge=18, le=100, examples=[35])
    avg_utilization: float = Field(ge=0, description="Average bill / credit limit, last 6 months", examples=[0.4])
    pay_to_bill_ratio: float = Field(ge=0, description="Total paid / total billed, last 6 months", examples=[0.1])
    total_paid_6m: float = Field(ge=0, description="Total paid, last 6 months", examples=[12000])
    months_2_late: int = Field(ge=0, le=6, description="Months (out of 6) with a payment 2 months late", examples=[0])


class Prediction(BaseModel):
    default_probability: float
    risk: str


def risk_label(p: float) -> str:
    if p < 0.2:
        return "low"
    if p < 0.5:
        return "medium"
    return "high"


@app.get("/")
def root():
    return {"message": "Credit Default API. POST an applicant to /predict, or open /docs."}


@app.post("/predict")
def predict(applicant: Applicant) -> Prediction:
    values = applicant.model_dump()
    row = pd.DataFrame([{col: values[name] for name, col in FEATURES.items()}])
    p = float(model.predict_proba(row)[0, 1])
    return Prediction(default_probability=round(p, 4), risk=risk_label(p))


if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)
