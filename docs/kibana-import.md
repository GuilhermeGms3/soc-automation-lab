# Kibana Dashboard Import

## File

- `kibana/soc-dashboard-base.ndjson`

## Steps

1. Open Kibana at `http://localhost:5601`.
2. Go to **Stack Management > Saved Objects**.
3. Click **Import**.
4. Select `soc-dashboard-base.ndjson`.
5. Open **Dashboard** and search for `SOC Overview - Wazuh Alerts`.

## Recommended next widgets

- Alert volume by severity (last 24h)
- Top source IPs by failed authentication
- Top affected agents/hosts
- MITRE techniques frequency
- Alerts timeline with anomaly spikes
