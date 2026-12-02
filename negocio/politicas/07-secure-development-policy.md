# Secure Development and Change Management Policy — DRAFT TEMPLATE

> **Draft to be adopted by {{COMPANY}}.** Not in effect until approved. Delete or change every statement that is not true today. Not legal advice.

Owner: {{ENGINEERING_OWNER_ROLE}} · Version 0.1 · Approved by: {{APPROVER}} · Date: {{DATE}}

## 1. Code review
Every change is made through a pull request approved by someone other than the author. Direct pushes to the main branch are blocked.

## 2. Automated checks
Each pull request runs tests and {{SAST_TOOL}}; dependencies are scanned by {{DEPENDENCY_SCANNER}}; secret scanning is enabled on all repositories.

## 3. Environments
Development, staging and production are separate. Production customer data is not copied to other environments.

## 4. Deployment
Production changes are deployed only through the pipeline from the main branch, are logged and can be rolled back. Emergency changes are reviewed afterwards.

## 5. Vulnerability deadlines
Critical: {{CRITICAL_DAYS}} days. High: {{HIGH_DAYS}} days. Medium: {{MEDIUM_DAYS}} days.

## 6. Penetration testing
[Choose one] An independent penetration test is performed every {{PENTEST_PERIOD}}; last test: {{LAST_PENTEST}}. / No independent penetration test has been performed yet; the first is planned for {{PENTEST_PLAN_DATE}}.

## 7. Vulnerability disclosure
Researchers can report issues to {{SECURITY_EMAIL}}, also published in /.well-known/security.txt.
