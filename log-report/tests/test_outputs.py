import json
import re
from collections import Counter
from pathlib import Path

import pytest


REPORT_PATH = Path("/app/report.json")
ACCESS_LOG_PATH = Path("/app/access.log")
EXPECTED_KEYS = {"total_requests", "unique_ips", "top_path"}


def _expected_report() -> dict[str, object]:
    total_requests = 0
    unique_ips = set()
    paths = Counter()

    for line in ACCESS_LOG_PATH.read_text().splitlines():
        line = line.strip()
        if not line:
            continue

        total_requests += 1
        unique_ips.add(line.split()[0])

        match = re.search(r'"[A-Z]+ (\S+) HTTP/[^"]+"', line)
        assert match, f"could not parse request line: {line!r}"
        paths[match.group(1)] += 1

    return {
        "total_requests": total_requests,
        "unique_ips": len(unique_ips),
        "top_path": paths.most_common(1)[0][0],
    }


def _load_report() -> dict[str, object]:
    assert REPORT_PATH.exists(), "no report.json found"
    raw = REPORT_PATH.read_text()
    assert raw.strip(), "report.json is empty"

    try:
        report = json.loads(raw)
    except json.JSONDecodeError as exc:
        pytest.fail(f"report.json is not valid JSON: {exc}")

    assert isinstance(report, dict), "report.json must contain a JSON object"
    return report


def test_valid_json():
    """Valid JSON."""
    _load_report()


def test_exact_keys():
    """Exactly the required keys."""
    report = _load_report()
    assert set(report) == EXPECTED_KEYS, f"expected keys {sorted(EXPECTED_KEYS)}"


def test_total_requests():
    """Correct total_requests."""
    report = _load_report()
    expected = _expected_report()
    assert isinstance(report["total_requests"], int), "total_requests must be an integer"
    assert report["total_requests"] == expected["total_requests"]


def test_unique_ips():
    """Correct unique_ips."""
    report = _load_report()
    expected = _expected_report()
    assert isinstance(report["unique_ips"], int), "unique_ips must be an integer"
    assert report["unique_ips"] == expected["unique_ips"]


def test_top_path():
    """Correct top_path."""
    report = _load_report()
    expected = _expected_report()
    assert isinstance(report["top_path"], str), "top_path must be a string"
    assert report["top_path"] == expected["top_path"]
