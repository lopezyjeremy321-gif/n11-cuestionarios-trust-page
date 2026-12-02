# Trust page: template and publishing process (EN / ES)

Live example generated from fictitious policies: https://pp12-cuestionarios-seguridad.vercel.app/trust/

## Template (sections)
1. **Header:** "{{COMPANY}} trust center" + one sentence on what data you protect. A visible line: "Self-reported controls; this is not an audit report" (unless you have one).
2. **Controls:** grouped (Access, Encryption, Infrastructure and monitoring, Development, Resilience, Incidents, People and vendors, Privacy, Independent assurance). Each control shows **In place** only if a policy says it is implemented **and** there is evidence; otherwise **In progress** or **Not yet**.
3. **Subprocessors:** name, purpose, location; notice period before adding one.
4. **Documents under NDA:** policy set, incident response plan, continuity plan, architecture overview, DPA, (pentest or audit reports if they exist). "Request" button = email to the security contact.
5. **Roadmap:** what is planned and when (pentest, SOC 2 readiness, DR test). Honest gaps build more trust than silence.
6. **Security contact:** security@{{DOMAIN}} and `/.well-known/security.txt`.
7. **Last updated** date.

## Rules
- Generated from the same policies and evidence register used for questionnaires, so the trust page and the answers never contradict each other.
- No logos of standards or frameworks you don't hold. No "compliant", "audited" or similar unless a report exists.
- Static HTML, no trackers, strict Content-Security-Policy.

## Publishing on the client's domain (the client does the DNS step)
1. Jeremy delivers the static folder (HTML + CSS) and a short README.
2. The client chooses a host it controls: Vercel, Netlify, Cloudflare Pages or GitHub Pages (free tiers are enough). Jeremy can do this step inside the client's account only if the client invites him.
3. The client adds a CNAME record `trust.{{DOMAIN}}` → host target. Jeremy never changes the client's DNS.
4. The client adds a link "Security" or "Trust" in the website footer and sets up `security@{{DOMAIN}}`.
5. Check: HTTPS works, page loads without trackers, links to NDA requests open an email.
6. Monthly plan: Jeremy updates controls, subprocessors and the date when policies or evidence change, and sends the new folder for the client to publish (or deploys via the client's Git repository if invited).

## Resumen en español
La trust page se genera de las mismas políticas y evidencias que las respuestas; «In place» solo con evidencia; incluye subprocesadores, documentos bajo NDA, hoja de ruta con los huecos y contacto de seguridad. La publica el cliente en su propio dominio (él cambia el DNS); Jeremy entrega la carpeta y, en el plan mensual, la mantiene al día.
