# WEEK 4 — SOC FUNDAMENTALS

**Project:** Security Operations Center (SOC) Fundamentals

**Objective:** Understand how SOC analysts monitor logs, investigate alerts, identify indicators of compromise, detect suspicious activity, and respond to security incidents.

**Learning approach:** Learn → Understand → Investigate → Document

---

## 1. LOGS

Logs are records of activities performed by users, applications, devices, and systems.

They help security analysts understand what happened in an environment.

**Examples:**
- User login history
- Failed authentication attempts
- Firewall activity
- Application errors
- AWS CloudTrail records
- Windows security events

**Example log:**

| Timestamp | User | Activity | Result |
|---|---|---|---|
| 09:00 | john.smith | Login | Success |
| 09:05 | john.smith | Login | Failed |
| 09:07 | john.smith | Login | Failed |

**Key concept:** Logs provide evidence for security investigations.

## 2. ALERTS

An alert is a notification generated when a security tool detects activity that may require investigation.

**Examples:**
- Multiple failed login attempts.
- Login from an unusual location.
- Suspicious file execution.
- Potential malware detection.
- Unexpected administrator activity.

**Key concept:** An alert is not automatically a confirmed security incident. Analysts must investigate it.

## 3. EVENTS

An event is an observable activity or occurrence within a system or network.

**Examples:**
- Successful login.
- Failed login.
- Password change.
- Account creation.
- File modification.
- Firewall connection.

**Key difference:**

| Term | Meaning |
|---|---|
| Event | An activity occurred |
| Log | A recorded description of an activity |
| Alert | A notification about potentially suspicious activity |
| Incident | A confirmed or formally handled security event that threatens security |

**Key concept:** Events and logs provide information that security tools and analysts use to identify potential incidents.

## 4. INCIDENTS

A security incident is an event or series of events that compromises or threatens the confidentiality, integrity, or availability of information or systems.

**Examples:**
- Compromised employee account.
- Unauthorized access to company data.
- Malware infection.
- Data exfiltration.
- Unauthorized privilege escalation.

**Key concept:** SOC analysts investigate incidents to determine their scope, impact, and appropriate response.

## 5. IOC — INDICATORS OF COMPROMISE

An IOC is an observable indicator that may suggest a system, account, or network has been compromised.

**Examples:**
- Suspicious IP address.
- Malicious file hash.
- Unexpected domain.
- Unusual process execution.
- Known malicious URL.

**Example:**

An endpoint security tool identifies a file hash associated with known malware.

An analyst investigates the file, checks related activity, and determines whether the system is compromised.

**Key concept:** An IOC is an investigative clue, not automatic proof of compromise.

## 6. FAILED LOGINS

Failed logins occur when authentication attempts are unsuccessful.

Possible reasons:
- Incorrect password.
- Expired credentials.
- Account lockout.
- MFA verification failure.
- Unauthorized login attempts.

**Potential security concern:** Repeated failed login attempts may indicate brute-force activity or password spraying.

**SOC investigation:**
- Identify the affected account.
- Review timestamps and login sources.
- Check the number of failed attempts.
- Look for successful logins afterward.
- Determine whether the activity is legitimate or suspicious.

**Key concept:** Failed logins are not always malicious, but unusual patterns require investigation.

## 7. SUSPICIOUS IP ADDRESSES

An IP address identifies a device or network endpoint communicating over an IP network.

An IP address may be considered suspicious when its activity is unusual or associated with known malicious infrastructure.

**Warning signs:**
- Repeated authentication attempts.
- Unexpected access to sensitive systems.
- Connections to known malicious infrastructure.
- Unusual geographic or network patterns.

**SOC investigation:**
- Identify the source IP.
- Review relevant login and firewall logs.
- Check threat intelligence information.
- Correlate the IP with other events.
- Escalate or block according to approved procedures.

**Key concept:** An unfamiliar IP address alone does not prove malicious activity. Consider context and evidence.

## 8. PHISHING

Phishing is a social engineering attack in which an attacker attempts to trick someone into revealing sensitive information, opening malicious files, or visiting fraudulent websites.

**Common warning signs:**
- Unexpected attachments.
- Suspicious links.
- Urgent requests for passwords.
- Impersonation of company executives.
- Unusual sender addresses.
- Requests to bypass normal procedures.

**SOC response:**
- Identify the suspicious email.
- Review sender and message details.
- Analyze links and attachments using approved security tools.
- Determine whether anyone interacted with the message.
- Escalate and contain affected accounts or devices when necessary.

**Key concept:** Never enter credentials through suspicious links or bypass company security procedures.

## 9. INCIDENT RESPONSE

Incident response is the structured process of handling security incidents to reduce damage and restore normal operations.

**Basic incident response lifecycle:**

1. Preparation — Establish policies, tools, and response procedures.
2. Detection and Analysis — Identify suspicious activity and investigate evidence.
3. Containment — Limit the incident's spread and impact.
4. Eradication — Remove the threat or its cause.
5. Recovery — Restore affected systems safely.
6. Lessons Learned — Document findings and improve security controls.

**Example: Compromised Employee Account**

A SOC analyst receives an alert about unusual login activity.

| Stage | Action |
|---|---|
| Detection | Identify unusual authentication activity |
| Investigation | Review login records, IP addresses, and account activity |
| Containment | Secure the account and revoke active sessions when authorized |
| Eradication | Remove unauthorized access mechanisms |
| Recovery | Restore normal access after verification |
| Documentation | Record evidence, actions, and recommendations |

**Key concept:** Incident response follows a documented process rather than reacting randomly.

---

## SOC INVESTIGATION WORKFLOW

**Alert → Triage → Investigate → Collect Evidence → Determine Impact → Contain → Remediate → Document**

| Stage | Purpose |
|---|---|
| Triage | Determine alert priority |
| Investigate | Examine relevant activity |
| Collect Evidence | Preserve useful records |
| Determine Impact | Identify affected systems and accounts |
| Contain | Limit further damage |
| Remediate | Remove the threat |
| Document | Record actions and findings |

---

## WEEKLY KNOWLEDGE CHECK

- [ ] Explain what logs are and why analysts use them.
- [ ] Differentiate logs, events, alerts, and incidents.
- [ ] Explain what an IOC is.
- [ ] Identify suspicious failed-login patterns.
- [ ] Explain how analysts investigate suspicious IP addresses.
- [ ] Recognize common phishing indicators.
- [ ] Describe the incident response lifecycle.
- [ ] Explain the SOC investigation workflow.

**FINAL OBJECTIVE:** Understand how SOC analysts identify suspicious activity, investigate security alerts, collect evidence, respond to incidents, and document security findings.

**Portfolio scope:** Educational SOC investigation scenarios using fictional logs and security events. No real security incidents, production systems, or live attack simulations are involved.
