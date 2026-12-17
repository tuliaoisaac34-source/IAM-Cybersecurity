# WEEK 2 — IAM FUNDAMENTALS

## Project: Identity and Access Management Fundamentals

### Objective

Understand how organizations manage digital identities, authenticate users, authorize access, assign permissions, protect privileged accounts, and manage employee access throughout the employee lifecycle.

**Learning approach:** Learn → Understand → Apply → Document → GitHub

---

# DAY 1 — IDENTITY, AUTHENTICATION, AND AUTHORIZATION

**Duration:** 1 hour

## 1. Identity

An identity represents a person, service, or system that needs access to an organization's resources.

Examples:
- Employee account
- IT administrator account
- Service account
- Application identity

An employee identity may contain:
- Username
- Employee ID
- Department
- Job title
- Email address
- Assigned groups
- Account status

### Practical Example

An employee named John works in the Finance Department.

| Attribute | Value |
|---|---|
| Username | john.smith |
| Department | Finance |
| Job Title | Finance Analyst |
| Email | john.smith@company.com |
| Account Status | Active |

## 2. Authentication

Authentication answers:

**"Who are you?"**

It is the process of verifying a user's identity before granting access.

Common authentication methods:
- Password
- Security key
- Authenticator application
- Biometric verification
- One-time passcode

Example:

John enters his username and password. The system verifies his credentials before allowing him to continue.

## 3. Authorization

Authorization answers:

**"What are you allowed to access or do?"**

After authentication, authorization determines what resources and actions the user is permitted to use.

Examples:
- View files
- Edit documents
- Access financial records
- Create accounts
- Delete resources
- Manage users

### Important Difference

Authentication verifies identity.

Authorization determines permissions.

A user can successfully authenticate but still be denied access to a particular application or file.

## 4. Practical Exercise

Scenario:

John is a Finance Analyst. He successfully logs into the company system but cannot access the HR employee database.

Answer:
1. Was John authenticated?
2. Was he authorized to access the HR database?
3. Why might the system deny his request?

## What I Must Understand

- What is a digital identity?
- What is the difference between authentication and authorization?
- Can a user log in successfully but still be denied access?
- Why should organizations maintain accurate employee identity information?

## Screenshot Evidence

Save as: `01-identity-authentication-authorization.png`

Capture your completed scenario, identity example, and comparison table.

---

# DAY 2 — RBAC, MFA, AND SSO

**Duration:** 1 hour

## 1. Role-Based Access Control (RBAC)

RBAC assigns permissions based on a user's job role rather than assigning every permission individually.

Example:

| Role | Permissions |
|---|---|
| HR Staff | Access HR employee records |
| Finance Staff | Access financial records |
| IT Support | Troubleshoot user accounts and devices |

Instead of manually assigning permissions to every employee, administrators assign users to appropriate roles.

### Why RBAC Matters

- Simplifies permission management.
- Reduces unnecessary access.
- Makes access assignments consistent.
- Supports the principle of least privilege.

## 2. Multi-Factor Authentication (MFA)

MFA requires users to provide more than one authentication factor.

Three common factor categories:

1. Something you know — password or PIN.
2. Something you have — security key or authenticator device.
3. Something you are — fingerprint or facial recognition.

Example:

An employee logs in using a password and approves a sign-in request through an authenticator application.

This provides an additional layer of protection beyond the password alone.

**Important:** Two passwords are not necessarily two different authentication factors.

## 3. Single Sign-On (SSO)

SSO allows a user to authenticate once through an identity provider and access multiple connected applications without separately entering credentials into each application.

Example:

An employee signs in through the company identity provider and can then access:
- Microsoft 365
- ServiceNow
- Company HR portal
- Other approved applications

The identity provider communicates with connected applications using federation protocols such as SAML or OpenID Connect.

**Important:** SSO does not automatically mean every application has the same permissions. Each application can still enforce its own authorization rules.

## 4. Practical Exercise

Create an access matrix:

| Employee | Department | Role | Application Access |
|---|---|---|---|
| John | Finance | Finance Staff | Finance System |
| Sarah | HR | HR Staff | HR Portal |
| Mark | IT | IT Support | Service Desk |

Answer:
1. Why should John not automatically receive access to the HR Portal?
2. How does RBAC simplify access management?
3. How does MFA protect an account?
4. How does SSO improve the employee sign-in experience?
5. Does SSO automatically grant administrator privileges?

## What I Must Understand

- How does RBAC work?
- What are the three authentication factor categories?
- What is the difference between MFA and SSO?
- Why does SSO not replace authorization?
- Why should employees receive permissions based on their responsibilities?

## Screenshot Evidence

Save as: `02-rbac-mfa-sso.png`

Capture your completed RBAC access matrix and explanations of MFA and SSO.

---

# DAY 3 — IAM POLICIES AND PRIVILEGED ACCESS

**Duration:** 1 hour

## 1. IAM Policies

An IAM policy is a set of rules that defines what actions an identity or role is allowed or denied to perform on specific resources.

Policies commonly define:

- Principal or identity: Who is requesting access?
- Action: What operation is being requested?
- Resource: What system or data is being accessed?
- Effect: Is the action allowed or denied?
- Conditions: Under what circumstances is access permitted?

Example:

A company policy allows Finance Staff to view financial reports but does not allow them to modify administrator settings.

## 2. Example Access Policy

| Role | Resource | Allowed Action | Restricted Action |
|---|---|---|---|
| Finance Staff | Finance Reports | View | Delete |
| HR Staff | HR Records | View and Update | Administer IT |
| IT Support | User Accounts | Reset Password | Access Payroll |
| IT Administrator | Identity Platform | Manage Accounts | Unrestricted access should remain controlled |

A policy should grant only the access required for a person's responsibilities.

**Important:** A written access matrix is a design document. It is not an executable IAM policy.

## 3. Privileged Access

Privileged access refers to permissions that allow users to perform sensitive administrative or security-related operations.

Examples:
- Creating and deleting user accounts
- Assigning administrator roles
- Changing security configurations
- Managing authentication settings
- Modifying access policies

A privileged account can cause significant damage if compromised or misused.

## 4. Privileged Access Management (PAM)

PAM refers to practices and technologies used to secure, control, and monitor privileged accounts.

Common security practices:
- Use separate administrator and standard user accounts.
- Require MFA for privileged accounts.
- Restrict administrator permissions.
- Monitor privileged activities.
- Review privileged access regularly.
- Avoid using administrator accounts for everyday tasks.
- Use temporary or just-in-time elevated access where supported.

## 5. Practical Exercise

Scenario:

An IT Support Analyst needs to reset an employee's password.

Answer:
1. What permission does the analyst actually need?
2. What permissions are unnecessary?
3. Why should privileged accounts be protected by MFA?
4. Why should administrator activities be logged?

## What I Must Understand

- What is an IAM policy?
- What are identity, action, resource, and effect?
- What is privileged access?
- What is PAM?
- Why should administrator access be restricted?
- Why should standard and administrator accounts be separated?

## Screenshot Evidence

Save as: `03-iam-policies-privileged-access.png`

Capture your completed access policy matrix and privileged-access security practices.

---

# DAY 4 — JOINER, MOVER, AND LEAVER (JML)

**Duration:** 1 hour

## 1. What is Joiner, Mover, and Leaver?

Joiner, Mover, and Leaver (JML) is an identity lifecycle process used by organizations to manage employee access when someone joins, changes roles, or leaves the company.

It helps ensure employees receive appropriate access and unnecessary access is removed.

## 2. JOINER — New Employee

A Joiner is someone who has recently joined the organization.

Example:

Sarah joins the company as an HR Analyst.

Typical IT/IAM tasks:
- Receive an approved onboarding request.
- Create her company identity.
- Assign her username and email account.
- Add her to the appropriate HR group.
- Grant access to approved applications.
- Enroll her in MFA.
- Confirm that she can access the resources required for her job.

**Goal:** Give the new employee the correct access needed to perform her responsibilities.

## 3. MOVER — Employee Changes Roles

A Mover is an employee whose department, job title, or responsibilities change.

Example:

Sarah transfers from HR to Finance.

Typical IT/IAM tasks:
- Receive an approved role-change request.
- Identify permissions that are no longer required.
- Remove old HR access when appropriate.
- Assign approved Finance permissions.
- Update group memberships.
- Verify that the new access works.
- Document the changes.

**Important:** Do not simply add new permissions and leave all old permissions in place. This can create excessive access.

## 4. LEAVER — Employee Leaves the Company

A Leaver is an employee who has resigned, been terminated, or otherwise left the organization.

Typical IT/IAM tasks:
- Receive an authorized offboarding notification.
- Disable or suspend the account according to company policy and timing.
- Revoke active sessions and tokens where supported.
- Remove or revoke application access.
- Revoke VPN and remote-access permissions.
- Recover company devices and assets.
- Transfer ownership of business data when authorized.
- Document completed offboarding actions.

**Goal:** Prevent unauthorized access after employment ends while preserving company data according to retention policies.

## 5. Practical Exercise

Complete this lifecycle table:

| Employee Event | IAM Action | Security Purpose |
|---|---|---|
| New employee joins HR | Create identity and assign approved HR access | Provide appropriate access |
| HR employee transfers to Finance | Remove unnecessary HR access and assign approved Finance access | Prevent excessive permissions |
| Employee resigns | Disable access and revoke sessions according to policy | Prevent unauthorized access |

## What I Must Understand

- What is the JML process?
- What happens when an employee joins?
- Why must access be reassessed when someone changes roles?
- What should happen when an employee leaves?
- Why is timely offboarding important?
- Why should JML activities be documented and approved?

## Screenshot Evidence

Save as: `04-joiner-mover-leaver.png`

Capture your completed JML lifecycle table and steps for each employee event.

---

# DAY 5 — ACCESS REVIEWS AND IAM CASE STUDY

**Duration:** 1 hour

## 1. What are Access Reviews?

An access review is a periodic process of checking whether users still need the permissions assigned to them.

Organizations conduct access reviews to identify:
- Unnecessary permissions
- Former employees with active accounts
- Employees with outdated group memberships
- Excessive administrator privileges
- Inappropriate access to sensitive information
- Dormant or unused accounts

## 2. Example Access Review

| Employee | Current Role | Existing Access | Review Decision |
|---|---|---|---|
| John | Finance Analyst | Finance Reports | Retain |
| Sarah | Finance Analyst | HR Records | Remove if no approved business need |
| Mark | IT Support | User Account Management | Retain |
| David | Former Employee | Company Email | Disable or revoke according to offboarding policy |

The review should be performed by authorized reviewers, such as managers, application owners, or designated access administrators.

Access should not be retained simply because a user already has it.

## 3. Access Review Process

1. Identify the users and systems to review.
2. Collect current user permissions.
3. Compare access with job responsibilities.
4. Identify excessive or outdated permissions.
5. Obtain approval from the appropriate reviewer.
6. Remove or adjust unnecessary access.
7. Record the decision and evidence.
8. Verify that the changes were completed.

## 4. Practical Exercise — IAM Case Study

You are an IT Support Analyst reviewing access for a fictional company.

You discover:

- John works in Finance but has access to HR records.
- Sarah recently moved from HR to Finance but still belongs to the HR access group.
- Mark is an IT Support Analyst with access to password resets.
- David resigned last week, but his company account is still active.
- Peter is a standard employee but has administrator privileges.

For each case, identify:
1. The IAM problem.
2. The security risk.
3. The recommended action.
4. Who should approve or validate the change?

## 5. Weekly Assessment

Answer these questions without copying the definitions:

1. What is an identity?
2. What is the difference between authentication and authorization?
3. How does RBAC work?
4. Why is MFA important?
5. What problem does SSO solve?
6. What is an IAM policy?
7. Why should privileged access be restricted?
8. What happens during Joiner, Mover, and Leaver processes?
9. Why are access reviews necessary?
10. How does IAM help protect an organization?

## What I Must Understand

By the end of this week, I should be able to explain how an organization:

- Creates and manages employee identities.
- Verifies users through authentication.
- Controls access through authorization.
- Assigns permissions through RBAC.
- Protects accounts with MFA.
- Uses SSO for connected applications.
- Defines access using IAM policies.
- Secures privileged accounts.
- Manages employee access through JML.
- Reviews and removes unnecessary access.

## Screenshot Evidence

Save as: `05-access-review-iam-case-study.png`

Capture your completed access review table, case study decisions, and weekly assessment.

---

# FINAL PROJECT SUMMARY

## Project Deliverables

- [ ] Identity, Authentication, and Authorization
- [ ] RBAC Access Matrix
- [ ] MFA and SSO Explanation
- [ ] IAM Policy Access Matrix
- [ ] Privileged Access Security Practices
- [ ] Joiner, Mover, and Leaver Process
- [ ] Access Review Table
- [ ] IAM Case Study
- [ ] Weekly Assessment

## Learning Outcome

I can explain the fundamentals of Identity and Access Management and describe how an organization manages user identities, authentication, authorization, permissions, privileged accounts, and employee access throughout the identity lifecycle.

## Project Limitations

This project is an IAM fundamentals and access-management design exercise. It does not represent a live identity provider configuration, actual employee account provisioning, production IAM policy deployment, or a completed enterprise access audit.

The examples use fictional employees and permissions for learning purposes.
