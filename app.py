from fastapi import FastAPI
from pydantic import BaseModel
from transformers import pipeline

app = FastAPI(
    title="BANKING77 Intent Classification API",
    description="Fine-tuned DistilBERT model for banking intent classification"
)


classifier = pipeline(
    "text-classification",
    model="./banking777_model",
    tokenizer="./banking777_model",
    top_k=3
)


class Query(BaseModel):
    text: str


@app.get("/")
def home():

    return {
        "message": "BANKING77 Intent Classification API is running"
    }


@app.post("/predict")
def predict(query: Query):

    results = classifier(query.text)[0]

    return {
        "text": query.text,
        "predictions": [
            {
                "intent": result["label"],
                "confidence": round(result["score"], 4)
            }
            for result in results
        ]
    }
@app.get("/health")
def health():
    return {"status": "ok"}