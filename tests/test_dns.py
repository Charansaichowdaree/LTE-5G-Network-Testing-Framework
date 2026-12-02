import pytest
from utils.network_utils import resolve_dns

@pytest.mark.parametrize("host", ["example.com", "google.com"])
def test_dns_resolution(host):
    result = resolve_dns(host)
    assert result["success"], f"DNS lookup failed for {host}: {result['error']}"
    assert result["addresses"], f"No IP addresses returned for {host}"

def test_configured_dns_hosts(config):
    for host in config["dns_hosts"]:
        result = resolve_dns(host, config["timeout_seconds"])
        assert result["success"], f"{host}: {result['error']}"
