from url.validate import validate_url


def test_valid_https_url():
    assert validate_url("https://www.bbc.com/news") == True


def test_valid_http_url():
    assert validate_url("http://example.com") == True


def test_url_without_scheme():
    assert validate_url("www.bbc.com") == False


def test_invalid_scheme():
    assert validate_url("ftp://example.com") == False


def test_invalid_url():
    assert validate_url("hello") == False

def test_block_localhost():
    assert validate_url("http://localhost") == False


def test_block_private_ip():
    assert validate_url("http://192.168.1.1") == False


def test_block_loopback_ip():
    assert validate_url("http://127.0.0.1") == False


def test_block_credentials():
    assert validate_url("https://user:pass@example.com") == False


def test_block_unsupported_port():
    assert validate_url("https://example.com:8080") == False