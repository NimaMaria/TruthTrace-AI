import pytest
from unittest.mock import patch

from url.process import process_url


@pytest.mark.asyncio
async def test_process_valid_url():

    sample_html = """
    <html>
        <body>
            <article>
                <h1>Fact Checking</h1>
                <p>Fact checking helps verify information.</p>
            </article>
        </body>
    </html>
    """

    with patch(
        "url.process.fetch_url",
        return_value=sample_html
    ):

        result = await process_url("https://example.com")

        assert isinstance(result, str)
        assert "Fact Checking" in result


@pytest.mark.asyncio
async def test_process_invalid_url():

    with pytest.raises(ValueError):
        await process_url("hello")