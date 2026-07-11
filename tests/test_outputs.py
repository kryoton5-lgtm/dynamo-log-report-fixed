import hashlib
import json
from pathlib import Path

REPORT = Path("/app/report.json")
ACCESS_LOG = Path("/app/access.log")
EXPECTED_KEYS = {"total_requests", "unique_ips", "top_path"}
ORIGINAL_ACCESS_LOG_SHA256 = (
    "e83c0cb8dd9c33cbe0954cc038bd0ff90834cf48747e257d931dce5b2408d38e"
)


def _unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate JSON key: {key}")
        result[key] = value
    return result


def _reject_non_json_number(token):
    raise ValueError(f"{token} is not a valid JSON number")


def _load_report(*, reject_duplicate_keys=True):
    assert REPORT.is_file(), "/app/report.json is missing or is not a regular file"

    try:
        text = REPORT.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as exc:
        raise AssertionError("/app/report.json must be readable UTF-8") from exc

    try:
        kwargs = {"parse_constant": _reject_non_json_number}
        if reject_duplicate_keys:
            kwargs["object_pairs_hook"] = _unique_object
        report = json.loads(text, **kwargs)
    except (json.JSONDecodeError, ValueError) as exc:
        raise AssertionError("/app/report.json must contain valid JSON") from exc

    assert type(report) is dict, "the JSON root must be an object"
    return report


def test_success_criterion_1_report_is_json_object():
    """Success criterion 1: report.json is a regular UTF-8 JSON object file."""
    _load_report(reject_duplicate_keys=False)


def test_success_criterion_2_exact_keys():
    """Success criterion 2: the report contains exactly the three required keys."""
    report = _load_report()
    assert set(report) == EXPECTED_KEYS, (
        f"expected exactly {sorted(EXPECTED_KEYS)}, got {sorted(report)}"
    )


def test_success_criterion_3_total_requests():
    """Success criterion 3: total_requests is the integer count of all six lines."""
    value = _load_report()["total_requests"]
    assert type(value) is int, "total_requests must be a JSON integer"
    assert value == 6, f"expected 6, got {value!r}"


def test_success_criterion_4_unique_ips():
    """Success criterion 4: unique_ips is the integer count of three client IPs."""
    value = _load_report()["unique_ips"]
    assert type(value) is int, "unique_ips must be a JSON integer"
    assert value == 3, f"expected 3, got {value!r}"


def test_success_criterion_5_top_path():
    """Success criterion 5: top_path is the uniquely most frequent request target."""
    value = _load_report()["top_path"]
    assert type(value) is str, "top_path must be a JSON string"
    assert value == "/index.html", f"expected /index.html, got {value!r}"


def test_success_criterion_6_input_unchanged():
    """Success criterion 6: access.log remains byte-for-byte unchanged."""
    actual = hashlib.sha256(ACCESS_LOG.read_bytes()).hexdigest()
    assert actual == ORIGINAL_ACCESS_LOG_SHA256, "/app/access.log was modified"
