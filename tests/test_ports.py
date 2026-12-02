from utils.network_utils import check_tcp_port

def test_https_port_reachable():
    result = check_tcp_port("example.com", 443, timeout=5)
    assert result["success"], f"TCP 443 unavailable: {result['error']}"

def test_configured_tcp_targets(config):
    for target in config["tcp_targets"]:
        result = check_tcp_port(target["host"], target["port"],
                                config["timeout_seconds"])
        assert result["success"], (
            f"{target['host']}:{target['port']} failed: {result['error']}"
        )
