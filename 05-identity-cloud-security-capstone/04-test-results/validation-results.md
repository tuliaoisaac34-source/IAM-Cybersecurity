# Project Validation Results

## Environment

- Windows:
- PowerShell version:
- Python version:
- Execution date:

## IAM Validation

| Test | Result | Evidence |
|---|---|---|
| Employee CSV imported | [Pass/Fail] | PowerShell output |
| RBAC mapping checked | [Pass/Fail] | Audit output |
| Excess access detected | [Pass/Fail] | E005 finding |
| Terminated identity detected | [Pass/Fail] | E004 finding |
| CSV exported | [Pass/Fail] | Output file |

## Cloud Validation

| Test | Result | Evidence |
|---|---|---|
| JSON loaded | [Pass/Fail] | Python output |
| Four events analyzed | [Pass/Fail] | Terminal output |
| Two failed logins detected | [Pass/Fail] | Findings CSV |
| IAM policy change detected | [Pass/Fail] | Findings CSV |
| S3 retrieval detected | [Pass/Fail] | Findings CSV |

## Limitations

- Synthetic employee identities.
- Synthetic CloudTrail events.
- Local PowerShell and Python execution.
- No live identity provider integration.
- No production AWS environment.
- No confirmed malicious incident.

## Conclusion

The project demonstrates local access auditing, basic cloud log analysis, and structured security investigation using reproducible sample data.
