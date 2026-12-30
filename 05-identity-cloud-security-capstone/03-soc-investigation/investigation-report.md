# SOC Investigation Report

## Case Information

Case ID: CAP-001
Environment: Simulated AWS environment
Analyst Role: Junior Security Analyst
Data Source: Synthetic CloudTrail events

## Executive Summary

A simulated cloud audit dataset contains repeated failed console login events, an IAM policy modification, and an S3 object retrieval.

The activity requires further validation to determine whether it was authorized.

## Evidence Reviewed

- cloudtrail-events.json
- cloudtrail-findings.csv
- incident-timeline.md
- rbac-access-matrix.csv
- employees.csv

## Findings

### Finding 1: Failed Authentication

Two failed console login events were recorded for finance-user.

Assessment:
Repeated failed authentication warrants review but does not independently prove account compromise.

### Finding 2: IAM Policy Modification

A PutUserPolicy event indicates a policy modification targeting finance-user.

Assessment:
The policy document, approval, and actor authorization need verification.

### Finding 3: S3 Object Retrieval

A GetObject event indicates an attempt to retrieve a file from a simulated finance bucket.

Assessment:
The user's business role and data access approval must be checked.

## Impact Assessment

Potential concerns:
- Unauthorized access
- Excessive permissions
- Exposure of confidential business data

Confirmed impact:
Not established from the supplied synthetic records.

## Recommended Actions

1. Verify the IAM policy modification.
2. Confirm the user's approved access.
3. Review related authentication and S3 events.
4. Escalate any unauthorized activity.
5. Document the final disposition.

## Conclusion

The available synthetic evidence identifies suspicious activity requiring investigation. Additional context is necessary before confirming a security incident.
