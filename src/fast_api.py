# run from the repo root:  python src/fast_api.py
# then open http://localhost:8000 (and http://localhost:8000/docs)
from fastapi import FastAPI
import uvicorn

app = FastAPI()

@app.get("/")
def read_root():
    return {"Hello": "World"}


if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)
