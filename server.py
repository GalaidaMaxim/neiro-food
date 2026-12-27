from fastapi import FastAPI, Body
from predict import predictMy

app = FastAPI()


@app.get("/")
def main():
    return {"message": "API працює"}

@app.post("/predict")
def predict(data: dict = Body(...)):
    items = predictMy(data)
    return items