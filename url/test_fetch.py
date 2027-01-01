import pytest
from unittest.mock import patch

from url.fetch import fetch_url


class FakeContent:

    def __init__(self, body):
        self.body = body

    async def iter_chunked(self, size):
        yield self.body


class FakeResponse:

    def __init__(self, status=200, body=b"", headers=None):
        self.status = status
        self.headers = headers or {}
        self.charset = "utf-8"
        self.content = FakeContent(body)

    async def __aenter__(self):
        return self

    async def __aexit__(self, *args):
        pass

    def raise_for_status(self):
        pass


class FakeSession:

    def __init__(self, response):
        self.response = response

    async def __aenter__(self):
        return self

    async def __aexit__(self, *args):
        pass

    def get(self, *args, **kwargs):
        return self.response


@pytest.mark.asyncio
async def test_fetch_valid_url():

    response = FakeResponse(
        body=b"<html><body>Example website</body></html>"
    )

    with patch("url.fetch.validate_url", return_value=True):
        with patch("url.fetch.aiohttp.ClientSession", return_value=FakeSession(response)):

            result = await fetch_url("https://example.com")

            assert isinstance(result, str)
            assert "Example website" in result


@pytest.mark.asyncio
async def test_fetch_invalid_url():

    with patch("url.fetch.validate_url", return_value=False):

        with pytest.raises(ValueError):
            await fetch_url("hello")


@pytest.mark.asyncio
async def test_block_unsafe_redirect():

    response = FakeResponse(
        status=302,
        headers={"Location": "http://127.0.0.1"}
    )

    with patch(
        "url.fetch.validate_url",
        side_effect=lambda url: url == "https://example.com"
    ):
        with patch(
            "url.fetch.aiohttp.ClientSession",
            return_value=FakeSession(response)
        ):

            with pytest.raises(ValueError):
                await fetch_url("https://example.com")


@pytest.mark.asyncio
async def test_block_large_response():

    response = FakeResponse(
        headers={"Content-Length": str(6 * 1024 * 1024)}
    )

    with patch("url.fetch.validate_url", return_value=True):
        with patch("url.fetch.aiohttp.ClientSession", return_value=FakeSession(response)):

            with pytest.raises(ValueError, match="Webpage is too large"):
                await fetch_url("https://example.com")