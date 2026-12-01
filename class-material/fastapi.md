# Serving a model with FastAPI

Run everything from the repo root with the course environment active (`conda activate dapt619`). If you installed the packages before Dec 5, run `pip install -r requirements.txt` once more (it adds `httpx` and `requests`).

## Demo 1: Hello, API

```bash
python src/fast_api.py
```

Open http://localhost:8000 in a browser. You'll see `{"Hello": "World"}`. Then open http://localhost:8000/docs: FastAPI wrote that page for you. Stop the server with `Ctrl+C`.

## Demo 2: the credit-default API

The model file is already in the repo (`models/credit_model.json`). To retrain it yourself: `python src/train_credit_model.py`.

1. Start the API:

   ```bash
   python src/credit_api.py
   ```

2. Open http://localhost:8000/docs, click **POST /predict**, then **Try it out**, then **Execute**. Change the numbers and try again. Try `"age": "thirty-five"` and see the error.

3. In a **second** Git Bash terminal, call the API with `curl`:

   ```bash
   curl -X POST http://localhost:8000/predict \
     -H "Content-Type: application/json" \
     -d '{"credit_limit": 50000, "age": 35, "avg_utilization": 0.4, "pay_to_bill_ratio": 0.1, "total_paid_6m": 12000, "months_2_late": 0}'
   ```

4. Or from Python:

   ```python
   import requests

   applicant = {"credit_limit": 50000, "age": 35, "avg_utilization": 0.4,
                "pay_to_bill_ratio": 0.1, "total_paid_6m": 12000, "months_2_late": 0}
   r = requests.post("http://localhost:8000/predict", json=applicant)
   print(r.status_code, r.json())
   ```

## Demo 3: test the API with pytest

```bash
pytest -v src/test_credit_api.py
```

You don't need the server running for this. `TestClient` calls the app directly, in memory.

## Optional: an image classifier API

`src/cifar_api.py` takes an uploaded image and returns one of 10 classes. It needs PyTorch and `models/cifar10_model.pth`.

```bash
python src/cifar_api.py
curl -X POST http://localhost:8000/predict -F "file=@data/image_1.png"
```

## Words you'll see

| Term | Meaning |
|---|---|
| endpoint | one URL path + method the API answers, e.g. `POST /predict` |
| GET / POST | ask for something / send data to be processed |
| JSON | the text format requests and responses use |
| status code | `200` OK, `422` your request didn't match the expected shape, `500` the server broke |
| Pydantic model | a Python class that describes the expected request: field names, types, allowed ranges |
