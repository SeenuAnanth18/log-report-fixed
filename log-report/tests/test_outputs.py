import json
import re
from collections import Counter
from pathlib import Path

LOG_PATH = Path("/app/access.log")
REPORT_PATH = Path("/app/report.json")

# Independently derives the ground truth from the log at verify time, rather
# than trusting anything the agent produced, so a report with plausible-looking
# but wrong or hard-coded values cannot pass.
REQUEST_RE = re.compile(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH|OPTIONS) (\S+) ')


def _expected():
    paths, ips, total = Counter(), set(), 0
    for line in LOG_PATH.read_text().splitlines():
        line = line.strip()
        if not line:
            continue
        total += 1
        ips.add(line.split()[0])
        m = REQUEST_RE.search(line)
        if m:
            paths[m.group(1)] += 1
    top_count = paths.most_common(1)[0][1]
    tied_top_paths = {p for p, c in paths.items() if c == top_count}
    return {"total_requests": total, "unique_ips": len(ips)}, tied_top_paths


def test_report_exists():
    """The agent produced a report file at the declared artifact path."""
    assert REPORT_PATH.exists(), "no report.json found at /app/report.json"


def test_report_is_valid_json_object():
    """The report is valid JSON and a top-level object."""
    data = json.loads(REPORT_PATH.read_text())
    assert isinstance(data, dict), "report.json must contain a JSON object"


def test_report_has_expected_keys_only():
    """The report has exactly the three required keys - no more, no less."""
    data = json.loads(REPORT_PATH.read_text())
    assert set(data.keys()) == {"total_requests", "unique_ips", "top_path"}, (
        f"unexpected key set: {sorted(data.keys())}"
    )


def test_report_matches_ground_truth():
    """The report's values match counts independently recomputed from access.log."""
    data = json.loads(REPORT_PATH.read_text())
    expected_counts, tied_top_paths = _expected()

    assert data.get("total_requests") == expected_counts["total_requests"], (
        f"total_requests: expected {expected_counts['total_requests']}, "
        f"got {data.get('total_requests')}"
    )
    assert data.get("unique_ips") == expected_counts["unique_ips"], (
        f"unique_ips: expected {expected_counts['unique_ips']}, "
        f"got {data.get('unique_ips')}"
    )
    assert data.get("top_path") in tied_top_paths, (
        f"top_path: expected one of {sorted(tied_top_paths)}, "
        f"got {data.get('top_path')}"
    )
