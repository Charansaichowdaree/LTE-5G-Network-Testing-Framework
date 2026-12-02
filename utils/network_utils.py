import platform
import socket
import subprocess
import time
from typing import Any
import requests

def resolve_dns(host: str, timeout: float = 5) -> dict[str, Any]:
    started = time.perf_counter()
    try:
        # getaddrinfo uses the operating system resolver on Windows and Linux.
        results = socket.getaddrinfo(host, None, type=socket.SOCK_STREAM)
        addresses = sorted({item[4][0] for item in results})
        return {"success": True, "host": host, "addresses": addresses,
                "duration_ms": round((time.perf_counter() - started) * 1000, 2),
                "error": None}
    except (socket.gaierror, OSError) as exc:
        return {"success": False, "host": host, "addresses": [],
                "duration_ms": round((time.perf_counter() - started) * 1000, 2),
                "error": str(exc)}

def ping_host(host: str, count: int = 4, timeout: int = 5) -> dict[str, Any]:
    system = platform.system().lower()
    if system == "windows":
        command = ["ping", "-n", str(count), "-w", str(timeout * 1000), host]
    else:
        command = ["ping", "-c", str(count), "-W", str(timeout), host]
    started = time.perf_counter()
    try:
        completed = subprocess.run(
            command, capture_output=True, text=True, timeout=count * timeout + 5,
            check=False
        )
        output = (completed.stdout or "") + (completed.stderr or "")
        return {"success": completed.returncode == 0, "host": host,
                "return_code": completed.returncode, "output": output[-4000:],
                "duration_ms": round((time.perf_counter() - started) * 1000, 2),
                "error": None if completed.returncode == 0 else "Ping command failed"}
    except (FileNotFoundError, subprocess.TimeoutExpired, OSError) as exc:
        return {"success": False, "host": host, "return_code": None,
                "output": "", "duration_ms": round((time.perf_counter() - started) * 1000, 2),
                "error": str(exc)}

def check_tcp_port(host: str, port: int, timeout: float = 5) -> dict[str, Any]:
    started = time.perf_counter()
    try:
        with socket.create_connection((host, int(port)), timeout=timeout):
            return {"success": True, "host": host, "port": int(port),
                    "duration_ms": round((time.perf_counter() - started) * 1000, 2),
                    "error": None}
    except (OSError, ValueError) as exc:
        return {"success": False, "host": host, "port": int(port),
                "duration_ms": round((time.perf_counter() - started) * 1000, 2),
                "error": str(exc)}

def check_http(url: str, timeout: float = 5) -> dict[str, Any]:
    started = time.perf_counter()
    try:
        response = requests.get(url, timeout=timeout, allow_redirects=True,
                                headers={"User-Agent": "NetworkTestingFramework/1.0"})
        return {"success": 200 <= response.status_code < 400, "url": url,
                "status_code": response.status_code,
                "duration_ms": round((time.perf_counter() - started) * 1000, 2),
                "final_url": response.url, "error": None}
    except requests.RequestException as exc:
        return {"success": False, "url": url, "status_code": None,
                "duration_ms": round((time.perf_counter() - started) * 1000, 2),
                "final_url": None, "error": str(exc)}
