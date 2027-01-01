import ipaddress
import socket
from urllib.parse import urlparse


def validate_url(url: str) -> bool:
    try:
        if not url or len(url) > 2048:
            return False

        parsed_url = urlparse(url)

        # Allow only HTTP and HTTPS
        if parsed_url.scheme not in ["http", "https"]:
            return False

        # Check hostname
        hostname = parsed_url.hostname

        if not hostname:
            return False

        # Reject usernames and passwords in URLs
        if parsed_url.username or parsed_url.password:
            return False

        # Allow only standard web ports
        if parsed_url.port not in [None, 80, 443]:
            return False

        # Reject localhost
        if hostname.lower() == "localhost":
            return False

        # Check whether hostname is an IP address
        try:
            ip = ipaddress.ip_address(hostname)

            if not ip.is_global:
                return False

        except ValueError:
            # Resolve domain name to IP addresses
            addresses = socket.getaddrinfo(
                hostname,
                None,
                type=socket.SOCK_STREAM
            )

            if not addresses:
                return False

            # Reject domains resolving to private or non-public IPs
            for address in addresses:
                ip = ipaddress.ip_address(address[4][0])

                if not ip.is_global:
                    return False

        return True

    except (ValueError, OSError, socket.gaierror):
        return False