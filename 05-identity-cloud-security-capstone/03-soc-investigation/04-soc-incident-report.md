# Case CAP-001: Incident Timeline & SOC Investigation

> **Lab Note:** Simulated AWS CloudTrail walkthrough using synthetic logs — no real accounts or live infrastructure involved.

| Case ID | Environment | Analyst | Source Data | Status |
|---|---|---|---|---|
| **CAP-001** | Simulated AWS | Junior Security Analyst | Synthetic CloudTrail | Needs Validation |

## What Happened (UTC)

| Time | Event | What We Saw |
|---|---|---|
| `09:00` | `ConsoleLogin` failure | First failed sign-in for `finance-user` |
| `09:05` | `ConsoleLogin` failure | Second failed sign-in for `finance-user` |
| `09:12` | `PutUserPolicy` | `ops-admin` added an inline policy to `finance-user` |
| `09:18` | `GetObject` | `finance-user` pulled `confidential/report.csv` |

- **Accounts involved:** `finance-user`, `ops-admin`
- **Target asset:** `finance-reports-demo` / `confidential/report.csv`
- **Files checked:** `cloudtrail-events.json`, `cloudtrail-findings.csv`, `incident-timeline.md`, `rbac-access-matrix.csv`, `employees.csv`

## Analyst Takeaway

Two failed logins followed by a policy change and a sensitive file read looks alarming on paper, but sequence alone doesn't prove an attack. We need change tickets and role context before calling it a confirmed incident.

### Findings at a Glance

- **Repeated sign-in failures:** Worth checking for typos, lockouts, or credential guessing — not proof of takeover on their own.
- **IAM policy change:** Confirm the actual permissions, business ticket, and whether `ops-admin` had approval to modify `finance-user`.
- **S3 file retrieval:** Verify whether `finance-user`'s role and data owner approved reading `confidential/report.csv`.

### Risk & Impact

- **Possible impact:** Unauthorized access, privilege creep, or exposure of confidential finance data.
- **Confirmed impact:** None verified from these synthetic logs alone.

### Next Steps

1. Pull the change request and inspect the inline policy attached to `finance-user`.
2. Confirm `ops-admin`'s authorization and check for any prior approvals.
3. Verify whether `finance-user` should have access to `confidential/report.csv`.
4. Correlate surrounding sign-in, IAM, and S3 logs.
5. Escalate if unauthorized, then record the final disposition.
