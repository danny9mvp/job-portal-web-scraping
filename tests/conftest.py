import json
from pathlib import Path
import pytest


@pytest.fixture
def load_mock_dict():
    def _loader(file_name: str) -> dict:
        base_path = Path(__file__).parent / "resources"
        file_path = base_path / file_name

        with open(file_path, "r", encoding="utf-8") as f:
            return json.load(f)

    return _loader