# Metrics

- Incident triage score: severity rank multiplied by 25.
- Root cause confidence: 88 when matched to historical memory, otherwise 70.
- Remediation confidence: root-cause confidence adjusted for action safety.
- Recovery safety score: share of recommended actions safe to execute.
- Overall runtime score: average of triage, root-cause, remediation, safety, and operator effectiveness scores.
