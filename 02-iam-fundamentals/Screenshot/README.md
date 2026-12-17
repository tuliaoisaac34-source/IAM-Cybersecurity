
# WEEK 2 — IAM FUNDAMENTALS

**Objective:** Understand how organizations manage identities, verify users, control permissions, and secure employee access.

## 1. IDENTITY, AUTHENTICATION & AUTHORIZATION

- **Identity:** Digital representation of a person, service, or system.
- **Authentication:** Verifies who you are.
- **Authorization:** Determines what you can access or do.

**Example:** An employee successfully logs in but cannot access the HR database because they lack permission.

## 2. RBAC, MFA & SSO

- **RBAC:** Assigns permissions based on job roles.
- **MFA:** Requires multiple authentication factors, such as a password and security key.
- **SSO:** Allows users to access multiple connected applications through one authentication process.

**Example:** Finance staff access financial reports, while HR staff access employee records.

## 3. IAM POLICIES & PRIVILEGED ACCESS

- **IAM Policies:** Define which actions users can perform on specific resources.
- **Privileged Access:** Permissions for sensitive administrative operations.
- **PAM:** Practices and tools used to secure and monitor privileged accounts.

**Security practices:**
- Require MFA for administrators.
- Use separate standard and administrator accounts.
- Apply least privilege.
- Monitor administrative activities.

## 4. JOINER, MOVER & LEAVER (JML)

| Lifecycle | IAM Responsibilities |
|---|---|
| Joiner | Create account and assign approved access. |
| Mover | Update permissions and remove outdated access. |
| Leaver | Disable account and revoke access according to policy. |

**Goal:** Ensure employees have appropriate access throughout their employment.

## 5. ACCESS REVIEWS

An access review checks whether employees still need their assigned permissions.

**Example findings:**
- Finance employee has unnecessary HR access.
- Transferred employee retains old department permissions.
- Former employee still has an active account.
- Standard employee has unnecessary administrator privileges.

**Recommended actions:** Review, obtain approval, remove unnecessary access, document changes, and verify completion.

---

## KEY TAKEAWAYS

| Concept | Main Purpose |
|---|---|
| Identity | Represents a user |
| Authentication | Verifies identity |
| Authorization | Controls permissions |
| RBAC | Assigns access by role |
| MFA | Strengthens sign-in security |
| SSO | Simplifies application access |
| IAM Policy | Defines access rules |
| PAM | Protects privileged accounts |
| JML | Manages employee access lifecycle |
| Access Review | Identifies unnecessary access |

**FINAL OBJECTIVE:** Ensure the right people have the right access to the right resources at the right time.

**Portfolio Scope:** Conceptual IAM exercise using fictional employees. No live identity provider or production accounts configured.
