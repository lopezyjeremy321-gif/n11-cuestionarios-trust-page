# N11 · Security questionnaire answers + trust page

A service for **B2B startups of 5–30 people that sell to large companies before having SOC 2**. Jeremy drafts every questionnaire answer from the client's own policies and evidence, **cites the source of each one**, flags what only the owner can decide, and **the client's approver signs off every answer** before it goes out. 48–72 h turnaround, file returned in its original format. Optional: starter policy drafts and a trust page for the client's domain. Technical proof: **PP12** (`pp12-cuestionarios-seguridad`).

Page: https://n11-cuestionarios-trust-page.vercel.app/security-questionnaires/ · Español: https://n11-cuestionarios-trust-page.vercel.app/es/cuestionarios-seguridad/

- Header: five real rows from PP12's output with the "Nothing ships without owner approval" stamp.
- Numbers from PP12 (checked by a test): 86.6% correct citations, 86% coverage, 48.5% flagged, 0 "Yes" without evidence, on 200 questions.
- Scope estimator + intake form (Python = JS, tested with node); the button opens an email, nothing is sent or stored.
- `negocio/`: contract, NDA, intake form, delivery process, 8 draft policy templates, trust page template and publishing process, Upwork/Contra copy, outreach drafts (CAN-SPAM), CRM, metrics, Creem products.
- Prices (opening, to be validated): US$300 / 500 / 800 per questionnaire; plans US$400 and US$900/month.
- Verified: axe 0 violations (EN/ES, light/dark), mobile without horizontal scroll, estimator used in a real browser, 10 tests passing.

Author: Jeremy López · Jeiperd Solutions · MIT license
