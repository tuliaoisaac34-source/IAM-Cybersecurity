# Security Incident Timeline

## Case ID

CAP-001

## Scenario

Simulated suspicious identity and cloud activity.

## Timeline

| Time (UTC) | Activity | Observation |
|---|---|---|
| 09:00 | ConsoleLogin failure | First failed login |
| 09:05 | ConsoleLogin failure | Second failed login |
| 09:12 | PutUserPolicy | IAM policy modification |
| 09:18 | GetObject | S3 object retrieval |

## Key Identities

- finance-user
- ops-admin

## Affected Resource

- finance-reports-demo
- confidential/report.csv

## Initial Assessment

The records show authentication failures followed by an IAM policy modification and an S3 object retrieval.

These events require correlation and validation. Their sequence alone does not establish that the activity was malicious.

## Next Steps

1. Verify whether the policy change was approved.
2. Verify the actor's identity and authorization.
3. Review the actual policy permissions.
4. Confirm whether S3 access was expected.
5. Escalate findings through the appropriate incident response process.
