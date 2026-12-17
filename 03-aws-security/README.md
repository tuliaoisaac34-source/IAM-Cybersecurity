# WEEK 3 — AWS SECURITY FUNDAMENTALS

**Project:** AWS Cloud Security Fundamentals  
**Objective:** Understand how AWS protects identities, monitors activity, detects threats, encrypts data, and secures network traffic.

**Learning approach:** Learn → Understand → Apply → Document

---

## 1. AWS IAM — Identity and Access Management

Controls who can access AWS resources and what actions they can perform.

- Users: Identities for people or applications.
- Groups: Collections of IAM users.
- Roles: Identities with temporary credentials that can be assumed.
- Policies: JSON documents defining permissions.

**Example:** A developer can view EC2 instances but cannot terminate them.

**Key concept:** Least privilege — grant only the permissions required.

## 2. AWS CloudTrail — Activity Logging

Records account activity and API actions performed in AWS.

- Records who performed an action.
- Shows what action was performed.
- Records when and where the request originated.
- Helps investigate unauthorized activity.

**Example:** Investigate who modified an S3 bucket policy.

**Key concept:** CloudTrail helps answer: "Who did what in my AWS account?"

## 3. Amazon CloudWatch — Monitoring

Monitors AWS resources and applications using metrics, logs, and alarms.

- Metrics: CPU utilization and network activity.
- Logs: Application and system events.
- Alarms: Notifications when defined thresholds are reached.

**Example:** Create an alert when an EC2 instance's CPU utilization exceeds 80%.

**Key concept:** CloudWatch helps identify performance and operational problems.

## 4. Amazon GuardDuty — Threat Detection

Analyzes supported AWS data sources to identify potentially malicious or suspicious activity.

- Detects suspicious API activity.
- Identifies unusual access patterns.
- Finds indicators of compromised credentials.
- Generates security findings.

**Example:** Investigate an alert involving unusual API activity from an unfamiliar location.

**Key concept:** GuardDuty detects potential threats; it does not automatically resolve every finding.

## 5. AWS Security Hub — Security Posture

Provides a centralized view of security findings and security posture across supported AWS services and integrations.

- Aggregates security findings.
- Helps identify security misconfigurations.
- Supports security standards and controls.
- Helps prioritize security issues.

**Example:** Review findings related to publicly accessible resources or insecure configurations.

**Key concept:** Security Hub helps organize and prioritize security findings.

## 6. AWS KMS — Key Management Service

Creates and manages cryptographic keys used to protect data.

- Controls access to encryption keys.
- Supports encryption at rest.
- Integrates with services such as S3 and EBS.
- Provides key usage and management controls.

**Example:** Encrypt an S3 object using an AWS KMS key.

**Key concept:** Encryption protects data; KMS helps manage the keys used for encryption.

## 7. Amazon S3 Security

Protects objects and data stored in Amazon S3 buckets.

**Security practices:**
- Enable S3 Block Public Access.
- Use appropriate bucket policies.
- Apply least-privilege IAM permissions.
- Enable encryption at rest.
- Enable versioning when appropriate.
- Review access and logging configurations.

**Example:** A private backup bucket allows an authorized application to upload objects but does not allow public access.

**Key concept:** S3 security protects stored data against unauthorized access.

## 8. Security Groups — Virtual Firewalls

Control inbound and outbound traffic for supported AWS resources, such as EC2 instances.

- Stateful: Return traffic for permitted connections is automatically allowed.
- Allow rules only.
- Can reference other security groups.
- Restrict traffic to necessary ports and sources.

**Example:** Allow HTTPS (TCP 443) from approved sources to a web server.

**Key concept:** Security Groups control traffic at the resource level.

## 9. Network ACLs (NACLs)

Control inbound and outbound traffic at the subnet level.

- Stateless: Inbound and outbound traffic are evaluated separately.
- Support allow and deny rules.
- Use numbered rules evaluated in ascending order.
- Apply to associated subnets.

**Example:** Deny traffic from a specified IP address at the subnet boundary.

**Key difference:**

| Security Group | Network ACL |
|---|---|
| Resource level | Subnet level |
| Stateful | Stateless |
| Allow rules only | Allow and deny rules |
| Return traffic automatically allowed | Return traffic needs appropriate rules |

---

## WEEKLY STUDY PLAN

| Day | Topics |
|---|---|
| Day 1 | IAM and CloudTrail |
| Day 2 | CloudWatch and GuardDuty |
| Day 3 | Security Hub and KMS |
| Day 4 | S3 Security |
| Day 5 | Security Groups, NACLs and review |

**Daily schedule:** 20 minutes learning, 15 minutes practical examples, 15 minutes exercises, 10 minutes documentation.

## FINAL KNOWLEDGE CHECK

- [ ] Explain how IAM controls AWS permissions.
- [ ] Explain how CloudTrail records account activity.
- [ ] Differentiate CloudWatch monitoring from CloudTrail logging.
- [ ] Explain how GuardDuty detects potential threats.
- [ ] Explain the purpose of Security Hub.
- [ ] Describe how KMS manages encryption keys.
- [ ] Identify important S3 security controls.
- [ ] Differentiate Security Groups and NACLs.

**FINAL OBJECTIVE:** Understand how AWS identity management, logging, monitoring, threat detection, encryption, storage protection, and network controls work together to secure cloud environments.

**Portfolio scope:** Conceptual security documentation and architecture exercises. No live AWS security services enabled or production resources deployed.
