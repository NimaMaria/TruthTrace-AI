from url.validate import validate_url
from url.fetch import fetch_url
from url.extract import extract_content
from text.preprocess import clean_text


async def process_url(url: str) -> str:

    # Step 1: Validate URL
    if not validate_url(url):
        raise ValueError("Invalid URL")

    # Step 2: Fetch webpage HTML
    html = await fetch_url(url)

    # Step 3: Extract main webpage content
    extracted_text = extract_content(html)

    # Step 4: Clean extracted text
    cleaned_text = clean_text(extracted_text)

    return cleaned_text