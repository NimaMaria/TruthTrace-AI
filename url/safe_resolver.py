import socket
import ipaddress
import aiohttp


class SafeResolver(aiohttp.abc.AbstractResolver):

    def __init__(self):
        self.resolver = aiohttp.resolver.DefaultResolver()

    async def resolve(
        self,
        host,
        port=0,
        family=socket.AF_INET
    ):
        # Resolve the domain name
        addresses = await self.resolver.resolve(
            host,
            port,
            family
        )

        # Check every resolved IP address
        for address in addresses:
            ip = ipaddress.ip_address(address["host"])

            if not ip.is_global:
                raise OSError(
                    "Unsafe IP address detected"
                )

        # Return only validated addresses
        return addresses

    async def close(self):
        await self.resolver.close()