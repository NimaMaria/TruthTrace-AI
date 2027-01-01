import trafilatura


def extract_content(html: str) -> str:
    extracted_text = trafilatura.extract(
        html,
        include_comments=False,
        include_tables=True
    )

    if not extracted_text:
        raise ValueError("Unable to extract meaningful content from webpage")

    return extracted_text