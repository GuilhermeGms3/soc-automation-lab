# SOC Automation Lab

Practical SOC lab with Wazuh + Elastic and automated alerting flows.

## Goals

- Detect suspicious behavior from system logs.
- Trigger actionable alerts (Slack/webhook).
- Document response steps with a playbook.
- Keep everything reproducible via Docker Compose.

## Architecture

1. Event source generates logs.
2. Wazuh manager parses and correlates events.
3. Custom rules classify severity and context.
4. Alert worker forwards critical events.
5. Response playbook guides analyst actions.

## Quick Start

```bash
cp .env.example .env
docker compose up -d
python scripts/alert_forwarder.py --input samples/alerts.json --dry-run
```

## Repo Layout

- `docker-compose.yml`: local SOC stack bootstrap.
- `wazuh/rules/local_rules.xml`: custom detection rules.
- `wazuh/decoders/local_decoder.xml`: custom decoder examples.
- `scripts/alert_forwarder.py`: sends alerts to webhook/Slack.
- `docs/playbook.md`: incident response flow.
- `kibana/soc-dashboard-base.ndjson`: baseline Kibana dashboard export.
- `docs/kibana-import.md`: dashboard import walkthrough.

## Roadmap

- Add Sigma-to-Wazuh conversion examples.
- Add unit tests for alert routing logic.
- Add GitHub Actions CI for lint and tests.
