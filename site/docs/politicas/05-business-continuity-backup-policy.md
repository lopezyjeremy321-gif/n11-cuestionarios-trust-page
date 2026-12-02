# Business Continuity and Backup Policy — DRAFT TEMPLATE

> **Draft to be adopted by {{COMPANY}}.** Not in effect until approved. Delete or change every statement that is not true today. Not legal advice.

Owner: {{SECURITY_OWNER_ROLE}} · Version 0.1 · Approved by: {{APPROVER}} · Date: {{DATE}}

## 1. Continuity plan
If key people, tools or the cloud region become unavailable, {{DECISION_MAKER}} decides; staff communicate through {{BACKUP_CHANNEL}}; customer commitments are prioritized in this order: {{PRIORITIES}}.

## 2. Backups
The production database is backed up {{BACKUP_FREQUENCY}}, kept for {{BACKUP_RETENTION_DAYS}} days, encrypted and copied to {{BACKUP_LOCATION}}.

## 3. Recovery objectives
RPO: {{RPO}}. RTO: {{RTO}}.

## 4. Availability
The product runs in {{AVAILABILITY_SETUP}} (for example two availability zones with automatic database failover).

## 5. Testing
A backup restore is tested every {{RESTORE_TEST_PERIOD}}; last test: {{LAST_RESTORE_TEST or "not yet performed"}}. A full disaster recovery exercise is done every {{DR_TEST_PERIOD}}; last exercise: {{LAST_DR_TEST or "not yet performed"}}.
