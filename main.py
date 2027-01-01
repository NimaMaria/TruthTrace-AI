
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from text.preprocess import clean_text

app = FastAPI(title="TruthTrace AI - Text Verification")


class TextInput(BaseModel):
    text: str


@app.post("/verify/text")
def process_text(data: TextInput):

    if not data.text.strip():
        raise HTTPException(
            status_code=400,
            detail="Text input cannot be empty"
        )

    cleaned_text = clean_text(data.text)

    return {
        "original_text": data.text,
        "cleaned_text": cleaned_text
    }


@app.get("/")
def home():
    return {"message": "TruthTrace AI Backend is running"}
