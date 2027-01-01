import aiohttp
import asyncio
from urllib.parse import urljoin

from url.validate import validate_url
from url.safe_resolver import SafeResolver


MAX_SIZE = 5 * 1024 * 1024  # 5 MB
MAX_REDIRECTS = 5


async def fetch_url(url: str) -> str:

    if not validate_url(url):
        raise ValueError("Unsafe or invalid URL")

    timeout = aiohttp.ClientTimeout(total=15)

    connector = aiohttp.TCPConnector(
        resolver=SafeResolver(),
        use_dns_cache=False
    )

    try:
        async with aiohttp.ClientSession(
            connector=connector,
            timeout=timeout,
            headers={"User-Agent": "TruthTraceAI/1.0"}
        ) as session:

            current_url = url

            for _ in range(MAX_REDIRECTS + 1):

                if not validate_url(current_url):
                    raise ValueError("Unsafe redirect destination")

                async with session.get(
                    current_url,
                    allow_redirects=False
                ) as response:

                    # Handle redirects manually
                    if response.status in [301, 302, 303, 307, 308]:

                        location = response.headers.get("Location")

                        if not location:
                            raise ValueError("Invalid redirect")

                        current_url = urljoin(current_url, location)
                        continue

                    response.raise_for_status()

                    # Check declared response size
                    content_length = response.headers.get("Content-Length")

                    if content_length:
                        try:
                            if int(content_length) > MAX_SIZE:
                                raise ValueError("Webpage is too large")
                        except ValueError as error:
                            if str(error) == "Webpage is too large":
                                raise
                            raise ValueError("Invalid Content-Length")

                    # Download with a size limit
                    content = bytearray()

                    async for chunk in response.content.iter_chunked(65536):

                        content.extend(chunk)

                        if len(content) > MAX_SIZE:
                            raise ValueError("Webpage is too large")

                    return bytes(content).decode(
                        response.charset or "utf-8",
                        errors="replace"
                    )

            raise ValueError("Too many redirects")

    except (aiohttp.ClientError, asyncio.TimeoutError, OSError) as error:
        raise ValueError(f"Unable to fetch webpage: {error}") from error