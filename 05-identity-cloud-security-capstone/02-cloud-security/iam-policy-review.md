# AWS IAM Policy Review

## Objective

Review a simulated CloudTrail event involving an IAM policy modification.

## Event

Event Name: PutUserPolicy
Actor: ops-admin
Target User: finance-user
Policy Name: TemporaryAdminPolicy
Region: ap-southeast-1

## Observation

The simulated record indicates that an inline IAM policy was added to a user account.

## Security Concerns

- The permission change may exceed the target user's job requirements.
- The business approval for the change is unknown.
- The policy's actual permissions have not been supplied.
- The actor's authorization has not been independently verified.

## Recommended Investigation

1. Review the complete policy document.
2. Confirm the change request and approval.
3. Verify the actor's authorized role.
4. Determine whether the target user needed the permissions.
5. Review subsequent activity by the affected identity.

## Recommendation

Apply least privilege and remove unnecessary permissions only after validating the business requirement and following an approved change process.

## Scope

This is an analysis of a synthetic CloudTrail record. No AWS account or IAM policy was modified.
