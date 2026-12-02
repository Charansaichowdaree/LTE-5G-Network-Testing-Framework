import pytest
from utils.network_utils import ping_host

@pytest.mark.parametrize("host", ["1.1.1.1"])
def test_ping_connectivity(host):
    result = ping_host(host, count=2, timeout=3)
    assert result["success"], (
        f"Ping failed for {host}. ICMP may be blocked or ping unavailable. "
        f"Details: {result['error'] or result['output']}"
    )

def test_configured_ping_targets(config):
    for host in config["ping_hosts"]:
        result = ping_host(host, config["ping_count"], config["timeout_seconds"])
        assert result["success"], f"Ping failed for {host}"
