# MITRE ATT&CK Mapping

## Purpose

Map observed behavior to relevant MITRE ATT&CK concepts for investigation and detection planning.

Reference:
https://attack.mitre.org/

## Potential Mapping

| Observed Behavior | Potential Technique | Reason |
|---|---|---|
| Failed authentication attempts | T1110 - Brute Force | Repeated authentication failures may warrant investigation |
| IAM policy modification | T1098 - Account Manipulation | Permission or account changes may be relevant to account manipulation |

## Important Notes

- A technique mapping is a hypothesis, not proof of an attack.
- Failed logins alone do not confirm brute force.
- A legitimate administrator may modify an IAM policy.
- Additional evidence is required to establish malicious behavior.

## Investigation Requirements

1. Validate the identity and source of the activity.
2. Confirm whether the change was approved.
3. Review related events.
4. Document evidence and uncertainty.
