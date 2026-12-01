# run from the repo root:  pytest -v src/test_credit_api.py
# TestClient calls the API in memory: no server, no port, no browser.
import pytest
from fastapi.testclient import TestClient

from credit_api import app

client = TestClient(app)

GOOD = {
    "credit_limit": 50000,
    "age": 35,
    "avg_utilization": 0.4,
    "pay_to_bill_ratio": 0.1,
    "total_paid_6m": 12000,
    "months_2_late": 0,
}


def test_root():
    response = client.get("/")
    assert response.status_code == 200


def test_predict_returns_a_probability():
    response = client.post("/predict", json=GOOD)
    assert response.status_code == 200
    body = response.json()
    assert 0 <= body["default_probability"] <= 1
    assert body["risk"] in {"low", "medium", "high"}


def test_late_payments_raise_the_risk():
    on_time = client.post("/predict", json=GOOD).json()["default_probability"]
    late = client.post("/predict", json={**GOOD, "months_2_late": 4}).json()["default_probability"]
    assert late > on_time


@pytest.mark.parametrize("field, bad_value", [
    ("age", "thirty-five"),      # wrong type
    ("credit_limit", -5000),     # out of range
    ("months_2_late", 9),        # only 6 months of history
])
def test_bad_input_is_rejected(field, bad_value):
    response = client.post("/predict", json={**GOOD, field: bad_value})
    assert response.status_code == 422


def test_missing_field_is_rejected():
    incomplete = {k: v for k, v in GOOD.items() if k != "age"}
    response = client.post("/predict", json=incomplete)
    assert response.status_code == 422
