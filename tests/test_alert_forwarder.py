import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))

from scripts.alert_forwarder import format_message, should_send


def test_should_send_respects_min_level() -> None:
    alert = {"rule": {"level": 12}}
    assert should_send(alert, 10) is True
    assert should_send(alert, 15) is False


def test_format_message_contains_core_fields() -> None:
    alert = {
        "rule": {"id": "100201", "level": 12, "description": "Brute force pattern"},
        "agent": {"name": "web-01"},
        "data": {"srcip": "1.2.3.4"},
    }
    msg = format_message(alert)
    assert "Level: 12" in msg
    assert "Rule ID: 100201" in msg
    assert "Source IP: 1.2.3.4" in msg
