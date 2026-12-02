# Access Control Policy — DRAFT TEMPLATE

> **Draft to be adopted by {{COMPANY}}.** Not in effect until approved. Delete or change every statement that is not true today. Not legal advice.

Owner: {{SECURITY_OWNER_ROLE}} · Version 0.1 · Approved by: {{APPROVER}} · Date: {{DATE}}

## 1. Single sign-on and MFA
Employees sign in to internal systems through {{IDENTITY_PROVIDER}} with single sign-on. Multi-factor authentication is enforced for email, code repositories and cloud consoles. [If MFA is not enforced everywhere yet, write where it is and the date it will be.]

## 2. Least privilege
Access is granted by job role and the principle of least privilege. Production write access is limited to {{N_PROD_ADMINS}} people.

## 3. Requests and approvals
Access to production or customer data is requested in a ticket and approved by {{SECURITY_OWNER_ROLE}} before it is granted.

## 4. Access reviews
All accounts and permissions are reviewed every {{ACCESS_REVIEW_PERIOD}} and unneeded access is removed. The review is recorded.

## 5. Joiners and leavers
Accounts are created after a signed contract. Access is removed within {{OFFBOARDING_HOURS}} hours of departure, following a checklist.

## 6. Privileged and shared accounts
Admin access uses separate roles with MFA and logging. The cloud root account is not used for daily work. Shared or generic user accounts are not allowed.

## 7. Passwords and secrets
Passwords have at least {{MIN_PASSWORD_LENGTH}} characters and live in the company password manager. Service credentials are stored in {{SECRETS_MANAGER}}, never in source code.

## 8. Customer access to the product
[Describe honestly] Customers sign in with {{CUSTOMER_AUTH}}. MFA for customer users is {{CUSTOMER_MFA: enforced / optional / not available}}. Single sign-on for customers is {{CUSTOMER_SSO}}.
