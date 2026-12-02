from utils.network_utils import check_http

def test_example_http_service():
    result = check_http("https://example.com", timeout=5)
    assert result["success"], f"HTTP check failed: {result['error']}"

def test_configured_http_urls(config):
    for url in config["http_urls"]:
        result = check_http(url, config["timeout_seconds"])
        assert result["success"], f"{url} failed: {result['error']}"
