# Incident Response Playbook

## Trigger

This playbook starts when a high-severity alert (level >= 10) is generated.

## Triage (0-15 min)

1. Validate alert metadata (rule ID, source IP, affected host).
2. Check if source IP is known/allowlisted.
3. Correlate with recent authentication and process execution events.

## Containment (15-45 min)

1. Isolate impacted endpoint if lateral movement is suspected.
2. Block malicious source IP at firewall level.
3. Disable compromised user credentials when needed.

## Eradication and Recovery

1. Remove malicious artifacts and persistence mechanisms.
2. Patch exposed vulnerabilities.
3. Re-enable services and monitor closely for recurrence.

## Post-Incident

1. Document timeline and root cause.
2. Update detection rules to reduce false negatives.
3. Add automation improvements for future handling.
