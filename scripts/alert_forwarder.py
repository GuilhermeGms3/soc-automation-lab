import argparse
import json
import os
from typing import Any, Dict, Iterable

def load_alerts(path: str) -> Iterable[Dict[str, Any]]:
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
    if isinstance(data, dict):
        return [data]
    if isinstance(data, list):
        return data
    raise ValueError("Input JSON must be an object or a list of objects")


def should_send(alert: Dict[str, Any], min_level: int) -> bool:
    level = int(alert.get("rule", {}).get("level", 0))
    return level >= min_level


def format_message(alert: Dict[str, Any]) -> str:
    rule = alert.get("rule", {})
    agent = alert.get("agent", {})
    srcip = alert.get("data", {}).get("srcip", "unknown")
    return (
        "SOC ALERT\n"
        f"- Level: {rule.get('level', 'n/a')}\n"
        f"- Rule ID: {rule.get('id', 'n/a')}\n"
        f"- Description: {rule.get('description', 'n/a')}\n"
        f"- Agent: {agent.get('name', 'n/a')}\n"
        f"- Source IP: {srcip}"
    )


def post_webhook(url: str, text: str, dry_run: bool) -> None:
    if dry_run:
        print("[DRY-RUN] Would send webhook payload:")
        print(text)
        return

    import requests

    response = requests.post(url, json={"text": text}, timeout=10)
    response.raise_for_status()
    print(f"Alert sent successfully: HTTP {response.status_code}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Forward Wazuh alerts to webhook/Slack")
    parser.add_argument("--input", required=True, help="Path to JSON alert file")
    parser.add_argument("--min-level", type=int, default=int(os.getenv("ALERT_MIN_LEVEL", "10")))
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    webhook_url = os.getenv("WEBHOOK_URL", "")
    if not webhook_url and not args.dry_run:
        raise RuntimeError("WEBHOOK_URL env var is required unless --dry-run is used")

    alerts = list(load_alerts(args.input))
    sent = 0

    for alert in alerts:
        if should_send(alert, args.min_level):
            msg = format_message(alert)
            post_webhook(webhook_url, msg, args.dry_run)
            sent += 1

    print(f"Processed alerts: {len(alerts)} | Sent: {sent}")


if __name__ == "__main__":
    main()
