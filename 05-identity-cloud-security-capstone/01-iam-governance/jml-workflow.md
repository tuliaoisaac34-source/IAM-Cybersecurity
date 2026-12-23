# Joiner-Mover-Leaver (JML) Workflow

## 1. Joiner — New Employee

Scenario:
A new Finance Analyst joins the company.

Process:
1. Receive an approved onboarding request.
2. Verify employee identity and job information.
3. Identify the employee's approved role.
4. Assign the Finance-Users group.
5. Confirm access with the requester.
6. Record the completed request.

Security control:
Apply least privilege. Only provide access needed for the employee's responsibilities.

## 2. Mover — Employee Changes Department

Scenario:
A Finance Analyst transfers to HR.

Process:
1. Receive an approved transfer request.
2. Verify the new department and job title.
3. Identify the new role's approved access.
4. Remove old Finance access when no longer required.
5. Assign approved HR access.
6. Verify the new group memberships.
7. Document the access change.

Security control:
Avoid retaining permissions from the employee's previous role without an approved business reason.

## 3. Leaver — Employee Leaves

Scenario:
An employee leaves the organization.

Process:
1. Receive an approved termination notification.
2. Confirm the employee's identity and departure status.
3. Request account disablement through the approved process.
4. Revoke or remove access according to company policy.
5. Review privileged access and active sessions.
6. Record the completion and any outstanding actions.

Security control:
Access should be revoked promptly according to the organization's offboarding policy.

## Conclusion

JML processes help reduce unauthorized access, excessive permissions, and orphaned accounts.
