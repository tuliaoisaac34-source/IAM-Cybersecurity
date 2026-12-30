# Security Risk Assessment

## Risk Scoring Method

Likelihood: 1 to 5
Impact: 1 to 5

Risk Score = Likelihood x Impact

| Score | Rating |
|---|---|
| 1–4 | Low |
| 5–9 | Moderate |
| 10–16 | High |
| 17–25 | Critical |

## Risk 1 — Repeated Failed Authentication

Likelihood: 3
Impact: 3
Risk Score: 9
Rating: Moderate

Recommendation:
Review authentication patterns and verify whether the activity was expected.

## Risk 2 — Unverified IAM Policy Modification

Likelihood: 3
Impact: 5
Risk Score: 15
Rating: High

Recommendation:
Validate policy permissions, actor authorization, and change approval.

## Risk 3 — Potentially Unauthorized S3 Access

Likelihood: 3
Impact: 5
Risk Score: 15
Rating: High

Recommendation:
Verify access requirements and data classification.

## Limitations

Scores are illustrative analyst assessments based on incomplete synthetic evidence. They are not measured probabilities or confirmed incident severity.
