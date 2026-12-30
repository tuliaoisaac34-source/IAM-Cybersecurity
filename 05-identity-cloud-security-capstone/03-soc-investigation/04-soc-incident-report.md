# Security Incident Timeline & SOC Investigation Report

## Case Information

- **Case ID:** CAP-001
- **Environment:** Simulated AWS environment
- **Analyst Role:** Junior Security Analyst
- **Data Source:** Synthetic CloudTrail events
- **Scenario:** Simulated suspicious identity and cloud activity

---

## Security Incident Timeline

| Time (UTC) | Activity | Observation |
|---|---|---|
| 09:00 | `ConsoleLogin` failure | First failed login |
| 09:05 | `ConsoleLogin` failure | Second failed login |
| 09:12 | `PutUserPolicy` | IAM policy modification |
| 09:18 | `GetObject` | S3 object retrieval |

### Key Identities
- `finance-user`
- `ops-admin`

### Affected Resources
- `finance-reports-demo`
- `confidential/report.csv`

### Initial Assessment
The records show authentication failures followed by an IAM policy modification and an S3 object retrieval. These events require correlation and validation; their sequence alone does not establish that the activity was malicious.

---

## SOC Investigation Report

### Executive Summary
A simulated cloud audit dataset contains repeated failed console login events, an IAM policy modification, and an S3 object retrieval. The activity requires further validation to determine whether it was authorized.

### Evidence Reviewed
- `cloudtrail-events.json`
- `cloudtrail-findings.csv`
- `incident-timeline.md`
- `rbac-access-matrix.csv`
- `employees.csv`

### Findings

#### Finding 1: Failed Authentication
- **Observation:** Two failed console login events were recorded for `finance-user`.
- **Assessment:** Repeated failed authentication warrants review but does not independently prove account compromise.

#### Finding 2: IAM Policy Modification
- **Observation:** A `PutUserPolicy` event indicates a policy modification targeting `finance-user`.
- **Assessment:** The policy document, approval, and actor authorization need verification.

#### Finding 3: S3 Object Retrieval
- **Observation:** A `GetObject` event indicates an attempt to retrieve a file from a simulated finance bucket.
- **Assessment:** The user's business role and data access approval must be checked.

### Impact Assessment
- **Potential Concerns:**
  - Unauthorized access
  - Excessive permissions
  - Exposure of confidential business data
- **Confirmed Impact:** Not established from the supplied synthetic records.

### Recommended Actions
1. Verify the IAM policy modification and review the actual policy permissions.
2. Verify the actor's (`ops-admin`) identity and authorization.
3. Confirm the user's (`finance-user`) approved access and whether S3 retrieval was expected.
4. Review related authentication and S3 events.
5. Escalate any unauthorized activity through the appropriate incident response process and document the final disposition.

### Conclusion
The available synthetic evidence identifies suspicious activity requiring investigation. Additional context is necessary before confirming a security incident.
