
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from text.preprocess import clean_text
from url.process import process_url

app = FastAPI(title="TruthTrace AI - Text Verification")


class TextInput(BaseModel):
    text: str

class URLInput(BaseModel):
    url: str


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



@app.post("/verify/url")
async def verify_url(data: URLInput):

    try:
        extracted_text = await process_url(data.url)

        return {
            "original_url": data.url,
            "extracted_text": extracted_text
        }

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )
@app.get("/")
def home():
    return {"message": "TruthTrace AI Backend is running"}
