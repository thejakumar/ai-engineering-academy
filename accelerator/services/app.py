"""Trusted Day 1 lab API. Local development only; no arbitrary code execution."""
from fastapi import FastAPI
from pydantic import BaseModel, Field, field_validator
from uuid import uuid4
from review_model import ReviewModel, TRAIN

app = FastAPI(title="Academy Day 1 Lab", version="0.1.0")
model = ReviewModel().fit(TRAIN)
MODEL_VERSION = "reviews-nb-v1"

class ReviewRequest(BaseModel):
    text: str = Field(min_length=1, max_length=2000)

    @field_validator("text")
    @classmethod
    def nonblank(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("Text must not be blank")
        return value

@app.get("/health")
def health():
    return {"status": "ok", "model_version": MODEL_VERSION}

@app.post("/predict")
def predict(request: ReviewRequest):
    return {**model.predict(request.text), "model_version": MODEL_VERSION,
            "trace_id": str(uuid4()), "execution": "local-trained-model"}
