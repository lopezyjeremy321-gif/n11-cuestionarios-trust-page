# Incident Response Plan — DRAFT TEMPLATE

> **Draft to be adopted by {{COMPANY}}.** Not in effect until approved. Delete or change every statement that is not true today. Not legal advice: breach notification deadlines depend on your contracts and the laws that apply to you.

Owner: {{SECURITY_OWNER_ROLE}} · Version 0.1 · Approved by: {{APPROVER}} · Date: {{DATE}}

## 1. Roles
Incident commander: {{IC_ROLE}}. Customer and authority communication: {{COMMS_ROLE}}. Technical containment: the on-call engineer. A contact list with backups is kept outside production systems.

## 2. Reporting
Anyone who suspects an incident, a lost device or phishing reports it immediately through {{REPORT_CHANNEL}}.

## 3. Severity
Sev-1: customer data exposed or service down. Sev-2: contained compromise or partial outage. Sev-3: suspicious event. Sev-1 is acknowledged within {{SEV1_MINUTES}} minutes.

## 4. Steps
Detect → contain → preserve evidence (logs, snapshots) → eradicate → recover → review.

## 5. Customer notification
Affected customers are notified without undue delay and within {{NOTIFY_HOURS}} hours of confirming a breach of their data, with what is known, what is being done and a contact.

## 6. Post-incident review
Sev-1 and Sev-2 incidents get a written review within {{REVIEW_DAYS}} business days, with root cause and tracked corrective actions.

## 7. Testing
The plan is tested once a year with a tabletop exercise. Last exercise: {{LAST_EXERCISE_DATE or "not yet held"}}.
