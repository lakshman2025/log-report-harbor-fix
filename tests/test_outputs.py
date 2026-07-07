import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")


def _load_report() -> dict:
    assert REPORT_PATH.exists(), "no report.json found"
    return json.loads(REPORT_PATH.read_text())


def test_report_exists_and_valid_json():
    """Criterion 1: /app/report.json exists and contains valid JSON."""
    data = _load_report()
    assert isinstance(data, dict)


def test_total_requests():
    """Criterion 2: total_requests equals the number of non-empty log lines."""
    data = _load_report()
    assert data["total_requests"] == 6


def test_unique_ips():
    """Criterion 3: unique_ips equals the count of distinct client IP addresses."""
    data = _load_report()
    assert data["unique_ips"] == 3


def test_top_path():
    """Criterion 4: top_path equals the most-requested URL path."""
    data = _load_report()
    assert data["top_path"] == "/index.html"
