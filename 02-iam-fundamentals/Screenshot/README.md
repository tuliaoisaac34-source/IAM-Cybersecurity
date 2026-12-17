
# 01 — IDENTITY, AUTHENTICATION & AUTHORIZATION

## Identity
A digital identity represents a person, service, or system that needs access to company resources.

**Example: Employee Identity**

| Attribute | Information |
|---|---|
| Username | john.smith |
| Department | Finance |
| Job Title | Finance Analyst |
| Email | john@company.com |
| Status | Active |

## Authentication — WHO ARE YOU?
The process of verifying a user's identity before allowing access.

Examples:
- Password
- PIN
- Authenticator application
- Fingerprint
- Security key

## Authorization — WHAT CAN YOU ACCESS?
The process of determining what resources and actions an authenticated user is permitted to use.

Examples:
- View financial reports
- Edit company documents
- Access HR records
- Reset user passwords

## Practical Scenario

John successfully logs into the company system but cannot access the HR database.

- Authentication: SUCCESS — his identity was verified.
- Authorization: DENIED — he does not have permission to access HR records.

## KEY DIFFERENCE

| Authentication | Authorization |
|---|---|
| Verifies identity | Determines permissions |
| Who are you? | What can you do? |
| Happens before access decisions | Determines resource access |

**KEY TAKEAWAY:** A successful login does not automatically mean a user has permission to access every resource.
