# Python-Based Network Testing & Automation Framework

A cross-platform intermediate project for repeatable network checks using Python, pytest and Streamlit. It checks DNS resolution, ICMP ping connectivity, TCP port reachability and HTTP/HTTPS service availability.

## Features

- DNS lookup using the operating system resolver
- Ping/ICMP checks with Windows and Linux command-line options
- TCP port connectivity checks using Python sockets
- HTTP/HTTPS checks with response status and timing
- pytest-based automated test suite
- JSON summary report and Streamlit dashboard
- Centralized file and console logging

## Requirements

- Python 3.10 or newer
- Windows 10/11 or Ubuntu/Linux
- Internet access for the default public test targets
- Linux: install `iputils-ping` if the `ping` command is missing

## Setup — Windows PowerShell

```powershell
git clone https://github.com/YOUR-USERNAME/network-testing-framework.git
cd network-testing-framework
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
pip install pytest-json-report
```

If PowerShell blocks activation, use:
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.venv\Scripts\Activate.ps1
```

## Setup — Ubuntu/Linux

```bash
git clone https://github.com/YOUR-USERNAME/network-testing-framework.git
cd network-testing-framework
sudo apt update
sudo apt install -y python3 python3-venv python3-pip iputils-ping
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
pip install pytest-json-report
```

## Run the tests

From the project root, with the virtual environment active:

```bash
python run_tests.py
```

You can also run pytest directly:

```bash
pytest -v
```

`run_tests.py` creates `reports/latest_report.json`, a dashboard-friendly `reports/summary.json`, and a self-contained `reports/report.html` test report. Logs are written to `logs/framework.log`.

## Start the dashboard

```bash
streamlit run dashboard/app.py
```

Streamlit prints a local URL (normally http://localhost:8501). Open it in your browser. Run `python run_tests.py` again to refresh the report, then refresh the dashboard page.

## Configure targets

Edit `config/config.json` to change:
- `dns_hosts`: hostnames to resolve
- `ping_hosts`: hosts to ping
- `tcp_targets`: host/port pairs to test
- `http_urls`: HTTP/HTTPS endpoints to request
- `timeout_seconds`: network timeout
- `ping_count`: number of echo requests

Only test systems you own or are authorized to assess. Public endpoints can block ICMP, rate-limit requests, or change availability. A failed ping alone does not prove a service is down.

## Project structure

```text
config/       Test target configuration
tests/        pytest test cases
utils/        Reusable DNS, ping, TCP and HTTP functions
dashboard/    Streamlit results dashboard
reports/      Generated JSON reports
logs/         Runtime log file
run_tests.py  Test runner and report writer
```

## Troubleshooting

- **Ping command not found:** install `iputils-ping` on Ubuntu; ensure `ping.exe` is available on Windows.
- **Ping fails but websites work:** ICMP may be filtered by the network or target.
- **DNS failures:** check DNS settings, VPN, firewall and internet access.
- **TCP/HTTP failures:** verify the target and port are reachable from your network.
- **Dashboard says no report:** run `python run_tests.py` from the project root.
- **JSON report missing:** install the dependencies from `requirements.txt` in the active virtual environment (including `pytest-json-report` and `pytest-html`).

## GitHub upload

Create an empty public repository named `network-testing-framework` on GitHub, then run:

```bash
git init
git add .
git commit -m "Initial network testing automation framework"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/network-testing-framework.git
git push -u origin main
```

Replace `YOUR-USERNAME` with your GitHub username. If `origin` already exists, update it with `git remote set-url origin <repository-url>`.

## Resume description

**Python-Based Network Testing & Automation Framework | Python, Linux, pytest, Streamlit**
- Developed a cross-platform network testing framework using Python and pytest to validate DNS resolution, ICMP connectivity, TCP port availability and HTTP/HTTPS services.
- Automated repeatable test execution with configurable targets, timeout handling, centralized logging and failure reporting.
- Generated JSON test reports and built a Streamlit dashboard to visualize execution summaries and individual test outcomes.

## Important implementation note

The test suite includes live network checks against public example endpoints. Results depend on your internet connection, firewall, DNS configuration and endpoint availability. Use approved internal test hosts for workplace or lab validation.
