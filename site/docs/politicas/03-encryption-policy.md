# Encryption and Key Management Policy — DRAFT TEMPLATE

> **Draft to be adopted by {{COMPANY}}.** Not in effect until approved. Delete or change every statement that is not true today. Not legal advice.

Owner: {{SECURITY_OWNER_ROLE}} · Version 0.1 · Approved by: {{APPROVER}} · Date: {{DATE}}

## 1. In transit
All traffic to the product and its API uses TLS 1.2 or higher, with HTTP redirected to HTTPS.

## 2. At rest
Customer data in {{DATABASES_AND_STORAGE}} is encrypted at rest with AES-256 using {{KMS}}. Backups and log archives are also encrypted.

## 3. Keys
Keys are created and stored in {{KMS}}; their use is limited to production roles and logged. Customer-data keys rotate every {{KEY_ROTATION}}.

## 4. Passwords stored by the product
User passwords are stored only as salted hashes with {{HASH_ALGORITHM}} (for example bcrypt, scrypt or Argon2).

## 5. Laptops
Full-disk encryption is required on every company laptop and checked by {{MDM_TOOL}}. [If not all laptops are managed yet, say how many are.]

## 6. Approved algorithms
Only current, well-reviewed algorithms and libraries are used. Custom cryptography is not allowed.
