# Identity Access Review Report

## Review Objective

Identify inactive identities and group memberships that may exceed approved job responsibilities.

## Dataset

Source: employees.csv
Reference: rbac-access-matrix.csv

## Findings

### Finding 1 — Terminated Employee

Employee: E004
Status: Terminated
Group: Sales-Users

Observation:
The sample register shows a terminated employee with an existing group membership.

Risk:
The account may retain access after employment ends.

Recommendation:
Verify the account status and confirm access revocation through the authorized identity administration process.

### Finding 2 — Excessive Group Membership

Employee: E005
Role: Finance Analyst
Groups: Finance-Users; Admin-Users

Observation:
Admin-Users is not listed as an approved group for the Finance Analyst role.

Risk:
Excessive privileges may increase the impact of account compromise or accidental changes.

Recommendation:
Validate business justification and approval. Remove unauthorized privileges through the authorized process.

## Conclusion

The sample review identified two access governance issues requiring verification and corrective action.

Scope:
This review uses fictional CSV records and does not verify real accounts or production access.
