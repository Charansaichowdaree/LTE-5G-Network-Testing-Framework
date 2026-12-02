import json
from pathlib import Path
import pytest

@pytest.fixture(scope="session")
def config():
    path = Path("config/config.json")
    with path.open(encoding="utf-8") as file:
        return json.load(file)
