"""Genera site/: /security-questionnaires/ (EN, también en /) y /es/cuestionarios-seguridad/ (ES, también en /es/), con la
hoja de cálculo real de PP12 como cabecera, el proceso, precios, el estimador de alcance + formulario de entrada (abre un
correo), el ejemplo de trust page y los documentos (contrato, NDA, paquete de políticas, plantilla de trust page).
Uso: python scripts/build_site.py"""
from __future__ import annotations

import html
import json
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from servicio.alcance import (HORAS_EXTRA_GRANDE, HORAS_POLITICAS, NIVELES, PLANES, POLITICAS, PRECIO_CON_EVIDENCIAS,  # noqa: E402
                              TRUST_PAGE, URGENCIA)

SITE = ROOT / "site"
URL = "https://n11-cuestionarios-trust-page.vercel.app"
REPO = "https://github.com/lopezyjeremy321-gif/n11-cuestionarios-trust-page"
PP12 = "https://pp12-cuestionarios-seguridad.vercel.app"
MAIL = "jeremy@jeiperdservices.com"
CAL = "https://cal.com/viralclip-studio/15min"
E = html.escape
M = json.loads((ROOT / "datos" / "pp12-muestra.json").read_text(encoding="utf-8"))
C = M["cifras"]
DOCS = [("CONTRATO.md", "Service agreement (template)", "Contrato de servicio (plantilla)"), ("NDA.md", "Mutual NDA (template)", "NDA mutuo (plantilla)"),
        ("CUESTIONARIO-ENTRADA.md", "Intake form", "Formulario de entrada"), ("PROCESO.md", "Delivery process (ES)", "Proceso de entrega"),
        ("TRUST-PAGE.md", "Trust page template and publishing process", "Plantilla de trust page y cómo publicarla")]
POLS = [("01-information-security-policy.md", "Information security"), ("02-access-control-policy.md", "Access control"), ("03-encryption-policy.md", "Encryption and keys"),
        ("04-incident-response-plan.md", "Incident response"), ("05-business-continuity-backup-policy.md", "Business continuity and backups"),
        ("06-vendor-management-policy.md", "Vendors and subprocessors"), ("07-secure-development-policy.md", "Secure development"), ("08-data-protection-retention-policy.md", "Data protection and retention")]


def pct(x, es):
    return f"{x:.1f} %".replace(".", ",") if es else f"{x:.1f}%"


T = {
    "en": {"path": "/security-questionnaires/", "other": "/es/cuestionarios-seguridad/", "ol": "Español",
           "title": "Security questionnaire answers + trust page for startups before SOC 2",
           "desc": "An enterprise customer sent you a 100–300 question security questionnaire and you don't have SOC 2 yet. Cited answers from your own policies, your approval on every answer, your file back in 48–72 hours. From US$300.",
           "skip": "Skip to content", "tag": "Jeremy López · Jeiperd Solutions",
           "h1": "Security questionnaire answers for startups before SOC 2",
           "hero": "Your enterprise deal is waiting on a 100–300 question security questionnaire? This is for B2B startups of 5–30 people that sell to large companies before having SOC 2. I draft each answer from your policies and evidence, cite the source, flag what only you can decide, and you approve every answer before it goes out.",
           "cta": "Estimate your questionnaire", "cta2": "Book 15 minutes",
           "hoja": {"cap": "Five rows from the 150-question demo, exactly as the assistant proposed them. The last “Yes” is wrong, and was flagged: that is why you approve every answer.",
                    "cols": ["#", "Question", "Response", "Source", "Before approval"], "dueno": "—", "estado": {"ok": "ready for your approval", "rev": "flagged: check with owner", "owner": "requires owner input"},
                    "sello": "Nothing ships without owner approval"},
           "prob_h": "Why this exists", "prob": ["SOC 2 costs US$25k or more in the first year (platform US$7.5k–30k plus auditor US$15k–50k, according to vendors such as Drata). Many startups need to close the deal first.",
                                                   "Meanwhile the questionnaire still arrives: 100–300 questions, a deadline, and a founder answering at midnight.",
                                                   "The bigger risk is not a slow answer. It is answering “Yes” to a control you don't have: that becomes a contract problem later."],
           "prob_src": "Source (vendor)", "proof_h": "Measured on 200 questions",
           "proof": [(pct(C["propuestas_con_cita_correcta_pct"], False), "of proposed answers cite the right policy paragraph"), (pct(C["cobertura_pct"], False), "of questions get a proposal with a citation"),
                     (pct(C["a_revision_humana_pct"], False), "are flagged for the owner to check"), (str(C["yes_sin_evidencia"]), "“Yes” answers without evidence")],
           "proof_p": "On a fictitious company with 10 policies and 35 evidence records. The full case, including what went wrong:", "proof_l": "PP12 case study",
           "proc_h": "How it works", "proc": ["You send the questionnaire (Excel, CSV, PDF or portal export) and whatever policies you have. NDA first if you want.",
                                             "If you have no policies, I adapt 8 starter templates as drafts for you to adopt. Nothing is presented as in place until you approve it.",
                                             "The assistant runs on my computer: each question gets Yes / Partial / No with the document and section it relies on, or “requires owner input”.",
                                             "I review everything and send you a short list of questions only you can answer.",
                                             "You approve, edit or reject each answer. Your file comes back in its original format with approved answers only, plus a library of approved answers for the next questionnaire."],
           "plazo": "Turnaround: 48 hours up to 100 questions, 72 hours up to 250 and above (more than 400: +48 h). The clock starts when I have the questionnaire and your documents.",
           "price_h": "Prices", "niv": {"hasta100": "Up to 100 questions", "hasta250": "Up to 250 questions", "mas250": "More than 250 questions", "evidencias": "With evidence collection"},
           "extra_h": "Add-ons", "extra": [f"Starter policy pack adapted to your company: US${POLITICAS['ninguna']} (US${POLITICAS['algunas']} if you already have some policies), +{HORAS_POLITICAS['ninguna']} h",
                                            f"Trust page for your domain: US${TRUST_PAGE} one-time", f"24-hour rush (up to 100 questions, policies ready): +{int(URGENCIA * 100)}%"],
           "plan_h": "Monthly plans", "planes": {"base": "Base", "pro": "Pro"},
           "plan_d": {"base": "Answer library, trust page kept up to date and 1 questionnaire per month (up to 250 questions).", "pro": "Answer library, trust page and up to 3 questionnaires per month of any size."},
           "price_n": "Opening prices, to be validated with the first clients. Payment through Creem.",
           "cfg_h": "Estimate your questionnaire and send it", "cfg_p": "Change the answers to see price and turnaround. The button opens an email with your answers; nothing is sent from this page and nothing is stored.",
           "fs1": "Scope", "fs2": "Who approves and what you have",
           "f": {"preguntas": "Number of questions", "evidencias": "Do they ask you to attach evidence (screenshots, reports)?", "politicas": "Written security policies today",
                 "trust": "Do you also want a trust page?", "urgente": "Need it in 24 hours?", "por_mes": "Questionnaires you expect per month",
                 "formato": "Questionnaire format", "empresa": "Company", "aprobador": "Approver name and role (approves every answer)", "correo": "Approver email",
                 "nube": "Cloud provider and where customer data lives", "plazo": "Your deadline"},
           "pol_opt": {"completas": "Yes, a full set", "algunas": "Some", "ninguna": "None"}, "fmt_opt": ["Excel", "CSV", "PDF", "Online portal", "Word"],
           "opt_si": "Yes", "opt_no": "No", "out": {"nivel": "Tier", "precio": "Questionnaire", "extras": "Add-ons", "total": "Total one-time", "plazo": "Turnaround", "plan": "Monthly plan"},
           "txt": {"horas": "{h} hours", "plan_si": "{p} at {x}/month would cost less than paying per questionnaire ({s}/month).", "plan_no": "{p} costs {x}/month; per questionnaire is cheaper for now ({s}/month).",
                   "plan_ninguno": "Per questionnaire is the right fit.", "urgente_si": "24-hour rush applied.", "urgente_no": "24-hour rush only for up to 100 questions with policies ready and no evidence collection.",
                   "estimado": "Estimate", "asunto": "Security questionnaire request"},
           "cfg_btn": "Email me this request",
           "trust_h": "Trust page", "trust_p": "A public page that answers half of the questionnaire before it is sent: controls, subprocessors, documents available under NDA, roadmap and security contact. Generated from the same policies as your answers, so they never contradict each other. A control shows “In place” only with evidence. You publish it on your own domain (you change the DNS, not me).",
           "trust_l": "Example trust page (fictitious company)", "trust_mas": "Trust page setup: what you get and how it is published", "pol_mas": "Starter policy pack: how the adaptation works",
           "no_h": "What I don't do", "no": ["Invent controls: no document, no “Yes”", "Audit or attest anything, or issue SOC 2 or ISO 27001 reports", "Submit answers to your customer or log in to their portal for you",
                                             "Send your documents to third-party AI services without your written consent", "Give legal advice"],
           "docs_h": "Templates and documents", "pols_h": "Starter policy pack (drafts to adopt, EN)",
           "faq_h": "Questions", "faq": [("Isn't this what Vanta or Drata do?", "They answer questionnaires for their own customers, as part of a SOC 2 platform that costs thousands per year. This is for the stage before that, or for companies that need the answers now."),
                                         ("Who is responsible for the answers?", "You are. I draft and cite; your approver signs off each answer. The contract says it plainly."),
                                         ("What if we don't have policies?", "I adapt 8 starter templates as drafts. You delete anything that isn't true today. An honest “Partial” or “Planned” is better than a “Yes” you can't prove."),
                                         ("Are our documents safe?", "NDA available, documents processed on my own machine, deleted within 30 days and confirmed in writing.")],
           "foot": "Jeremy López · Jeiperd Solutions · Dominican Republic (UTC-4)"},
    "es": {"path": "/es/cuestionarios-seguridad/", "other": "/security-questionnaires/", "ol": "English",
           "title": "Respuesta a cuestionarios de seguridad + trust page para startups antes de SOC 2",
           "desc": "Un cliente enterprise le mandó un cuestionario de seguridad de 100–300 preguntas y todavía no tiene SOC 2. Respuestas citadas de sus propias políticas, su aprobación en cada una y su archivo de vuelta en 48–72 horas. Desde US$300.",
           "skip": "Saltar al contenido", "tag": "Jeremy López · Jeiperd Solutions",
           "h1": "Respuestas a cuestionarios de seguridad para startups sin SOC 2",
           "hero": "¿Su venta enterprise espera un cuestionario de seguridad de 100–300 preguntas? Esto es para startups B2B de 5–30 personas que venden a empresas grandes antes de tener SOC 2. Redacto cada respuesta a partir de sus políticas y evidencias, cito la fuente, marco lo que solo usted puede decidir, y usted aprueba cada respuesta antes de que salga.",
           "cta": "Calcule su cuestionario", "cta2": "Agenda 15 minutos",
           "hoja": {"cap": "Cinco filas de la demo de 150 preguntas, tal como las propuso el asistente (en inglés, como las pide el cliente). El último «Yes» está mal y quedó marcado: por eso usted aprueba cada respuesta.",
                    "cols": ["#", "Pregunta", "Respuesta", "Fuente", "Antes de aprobar"], "dueno": "—", "estado": {"ok": "lista para su aprobación", "rev": "marcada: revisar con el dueño", "owner": "necesita al dueño"},
                    "sello": "Nada sale sin la aprobación del dueño"},
           "prob_h": "Por qué existe", "prob": ["SOC 2 cuesta US$25k o más el primer año (plataforma US$7,5k–30k más auditor US$15k–50k, según proveedores como Drata). Muchas startups necesitan cerrar la venta antes.",
                                                  "Mientras tanto el cuestionario llega igual: 100–300 preguntas, una fecha límite y un fundador respondiendo de madrugada.",
                                                  "El riesgo mayor no es tardar. Es responder «Yes» a un control que no existe: eso se convierte después en un problema de contrato."],
           "prob_src": "Fuente (proveedor)", "proof_h": "Medido con 200 preguntas",
           "proof": [(pct(C["propuestas_con_cita_correcta_pct"], True), "de las respuestas propuestas citan el párrafo correcto"), (pct(C["cobertura_pct"], True), "de las preguntas reciben propuesta con cita"),
                     (pct(C["a_revision_humana_pct"], True), "quedan marcadas para que el dueño las revise"), (str(C["yes_sin_evidencia"]), "respuestas «Yes» sin evidencia")],
           "proof_p": "Sobre una empresa ficticia con 10 políticas y 35 evidencias. El caso completo, incluido lo que salió mal:", "proof_l": "Caso de estudio PP12",
           "proc_h": "Cómo funciona", "proc": ["Me envía el cuestionario (Excel, CSV, PDF o exportación del portal) y las políticas que tenga. Primero el NDA, si lo quiere.",
                                               "Si no tiene políticas, adapto 8 plantillas iniciales como borradores para que las adopte. Nada se presenta como vigente hasta que usted lo aprueba.",
                                               "El asistente corre en mi computadora: cada pregunta recibe Yes / Partial / No con el documento y la sección en que se apoya, o «requires owner input».",
                                               "Reviso todo y le mando una lista corta de preguntas que solo usted puede responder.",
                                               "Usted aprueba, edita o rechaza cada respuesta. Su archivo vuelve en su formato original solo con las respuestas aprobadas, más una biblioteca de respuestas aprobadas para el próximo cuestionario."],
           "plazo": "Plazo: 48 horas hasta 100 preguntas, 72 horas hasta 250 y más (más de 400: +48 h). El reloj empieza cuando tengo el cuestionario y sus documentos.",
           "price_h": "Precios", "niv": {"hasta100": "Hasta 100 preguntas", "hasta250": "Hasta 250 preguntas", "mas250": "Más de 250 preguntas", "evidencias": "Con recopilación de evidencias"},
           "extra_h": "Extras", "extra": [f"Paquete inicial de políticas adaptado a su empresa: US${POLITICAS['ninguna']} (US${POLITICAS['algunas']} si ya tiene algunas), +{HORAS_POLITICAS['ninguna']} h",
                                         f"Trust page para su dominio: US${TRUST_PAGE} una vez", f"Urgente en 24 horas (hasta 100 preguntas, con políticas): +{int(URGENCIA * 100)} %"],
           "plan_h": "Planes mensuales", "planes": {"base": "Base", "pro": "Pro"},
           "plan_d": {"base": "Biblioteca de respuestas, trust page al día y 1 cuestionario al mes (hasta 250 preguntas).", "pro": "Biblioteca de respuestas, trust page y hasta 3 cuestionarios al mes de cualquier tamaño."},
           "price_n": "Precios de apertura, a validar con los primeros clientes. Pago a través de Creem.",
           "cfg_h": "Calcule su cuestionario y envíelo", "cfg_p": "Cambie las respuestas para ver precio y plazo. El botón abre un correo con sus respuestas; desde esta página no se envía ni se guarda nada.",
           "fs1": "Alcance", "fs2": "Quién aprueba y qué tiene",
           "f": {"preguntas": "Número de preguntas", "evidencias": "¿Le piden adjuntar evidencias (capturas, informes)?", "politicas": "Políticas de seguridad escritas hoy",
                 "trust": "¿Quiere también una trust page?", "urgente": "¿Lo necesita en 24 horas?", "por_mes": "Cuestionarios que espera al mes",
                 "formato": "Formato del cuestionario", "empresa": "Empresa", "aprobador": "Nombre y cargo de quien aprueba (aprueba cada respuesta)", "correo": "Correo de quien aprueba",
                 "nube": "Proveedor de nube y dónde están los datos de clientes", "plazo": "Su fecha límite"},
           "pol_opt": {"completas": "Sí, un conjunto completo", "algunas": "Algunas", "ninguna": "Ninguna"}, "fmt_opt": ["Excel", "CSV", "PDF", "Portal en línea", "Word"],
           "opt_si": "Sí", "opt_no": "No", "out": {"nivel": "Nivel", "precio": "Cuestionario", "extras": "Extras", "total": "Total único", "plazo": "Plazo", "plan": "Plan mensual"},
           "txt": {"horas": "{h} horas", "plan_si": "{p} a {x}/mes le saldría más barato que pagar por cuestionario ({s}/mes).", "plan_no": "{p} cuesta {x}/mes; por ahora sale más barato por cuestionario ({s}/mes).",
                   "plan_ninguno": "Lo que le conviene es pagar por cuestionario.", "urgente_si": "Urgencia de 24 horas aplicada.", "urgente_no": "La urgencia de 24 horas es solo hasta 100 preguntas, con políticas y sin recopilar evidencias.",
                   "estimado": "Estimación", "asunto": "Solicitud de cuestionario de seguridad"},
           "cfg_btn": "Enviarme esta solicitud",
           "trust_h": "Trust page", "trust_p": "Una página pública que responde la mitad del cuestionario antes de que llegue: controles, subprocesadores, documentos bajo NDA, hoja de ruta y contacto de seguridad. Se genera de las mismas políticas que sus respuestas, así que nunca se contradicen. Un control sale como «In place» solo con evidencia. La publica usted en su dominio (usted cambia el DNS, no yo).",
           "trust_l": "Trust page de ejemplo (empresa ficticia)", "trust_mas": "Trust page: qué recibe y cómo se publica", "pol_mas": "Paquete de políticas: cómo se adapta",
           "no_h": "Lo que no hago", "no": ["Inventar controles: sin documento no hay «Yes»", "Auditar ni certificar nada, ni emitir informes SOC 2 o ISO 27001", "Enviar las respuestas a su cliente ni entrar en su portal por usted",
                                          "Mandar sus documentos a servicios de IA de terceros sin su consentimiento por escrito", "Dar asesoría legal"],
           "docs_h": "Plantillas y documentos", "pols_h": "Paquete inicial de políticas (borradores a adoptar, en inglés)",
           "faq_h": "Preguntas", "faq": [("¿No es lo que hacen Vanta o Drata?", "Ellos responden cuestionarios para sus propios clientes, como parte de una plataforma SOC 2 que cuesta miles al año. Esto es para la etapa anterior, o para empresas que necesitan las respuestas ya."),
                                         ("¿Quién responde por las respuestas?", "Usted. Yo redacto y cito; su responsable aprueba cada respuesta. El contrato lo dice claro."),
                                         ("¿Y si no tenemos políticas?", "Adapto 8 plantillas iniciales como borradores. Usted borra lo que no sea verdad hoy. Un «Partial» o «Planned» honesto vale más que un «Yes» que no puede demostrar."),
                                         ("¿Nuestros documentos están seguros?", "NDA disponible, los documentos se procesan en mi propia máquina, se borran a los 30 días y lo confirmo por escrito.")],
           "foot": "Jeremy López · Jeiperd Solutions · República Dominicana (UTC-4)"},
}


# Páginas propias de los dos productos que se venden aparte (Creem): trust page y paquete de políticas.
# Solo hechos del repo: negocio/TRUST-PAGE.md, negocio/politicas/, servicio/alcance.py, CONTRATO.md y CREEM-PRODUCTOS.md.
CREEM = json.loads((ROOT / "negocio" / "creem-links.json").read_text(encoding="utf-8"))
creem_url = lambda nombre: next(l["url"] for l in CREEM if l["nombre"] == nombre)
POL_ES = ["Seguridad de la información", "Control de acceso", "Cifrado y claves", "Respuesta a incidentes", "Continuidad del negocio y copias de seguridad",
          "Proveedores y subprocesadores", "Desarrollo seguro", "Protección y conservación de datos"]
PRODUCTOS = {
    "trust": {"creem": "Trust page setup", "en": {
        "path": "/trust-page/", "h1": "Trust page setup for startups: a security page on your own domain",
        "intro": "A static trust page generated from your own policies and evidence: controls, subprocessors, documents available under NDA, a roadmap and your security contact. I deliver the folder; you publish it on your own domain.",
        "precio": f"US${TRUST_PAGE} one-time. It is included in the monthly plans, which also keep it up to date.",
        "cta": f"Order the trust page for US${TRUST_PAGE}",
        "secciones": [("What the page shows", [
            "A header with your company name, one sentence on the data you protect and the line “Self-reported controls; this is not an audit report”, unless you have one.",
            "Controls grouped by area: access, encryption, infrastructure and monitoring, development, resilience, incidents, people and vendors, privacy and independent assurance.",
            "Subprocessors: name, purpose, location and the notice you give before adding one.",
            "Documents under NDA, such as your policy set, incident response plan, continuity plan, architecture overview and DPA. The request button opens an email to your security contact.",
            "A roadmap with what is planned and when. Honest gaps build more trust than silence.",
            "Your security contact and a /.well-known/security.txt file, plus the date of the last update."]),
            ("Rules the page follows", [
            "A control shows “In place” only if a policy says it is implemented and there is evidence. Otherwise it shows “In progress” or “Not yet”.",
            "It is generated from the same policies and evidence as your questionnaire answers, so the two never contradict each other.",
            "No logos of standards or frameworks you don't hold, and no “compliant” or “audited” unless a report exists.",
            "Static HTML, no trackers and a strict Content-Security-Policy."]),
            ("How it gets published", [
            "I deliver the static folder (HTML and CSS) with a short README.",
            "You choose a host you control: Vercel, Netlify, Cloudflare Pages or GitHub Pages. I can do this step inside your account only if you invite me.",
            "You add a CNAME record such as trust.yourdomain.com pointing to that host. I never change your DNS.",
            "You add a “Security” or “Trust” link in your website footer and set up your security mailbox.",
            "We check together that HTTPS works, the page loads without trackers and the NDA request links open an email."])],
        "ejemplo": "Example trust page generated from fictitious policies", "volver": "Security questionnaire answers for startups",
        "otro_h": "Also sold separately", "no": ["Changing your DNS", "Auditing or attesting your controls", "Legal advice"]},
        "es": {
        "path": "/es/pagina-de-confianza/", "h1": "Trust page para startups: página de seguridad en su propio dominio",
        "intro": "Una trust page estática generada a partir de sus propias políticas y evidencias: controles, subprocesadores, documentos disponibles bajo NDA, hoja de ruta y su contacto de seguridad. Yo le entrego la carpeta; usted la publica en su propio dominio.",
        "precio": f"US${TRUST_PAGE}, pago único. Va incluida en los planes mensuales, que además la mantienen al día.",
        "cta": f"Contratar la trust page por US${TRUST_PAGE}",
        "secciones": [("Qué muestra la página", [
            "Una cabecera con el nombre de su empresa, una frase sobre los datos que protege y la línea «Controles declarados por la empresa; esto no es un informe de auditoría», salvo que tenga uno.",
            "Controles agrupados por área: acceso, cifrado, infraestructura y monitorización, desarrollo, resiliencia, incidentes, personas y proveedores, privacidad y garantía independiente.",
            "Subprocesadores: nombre, finalidad, ubicación y el aviso que da antes de añadir uno.",
            "Documentos bajo NDA, como su conjunto de políticas, plan de respuesta a incidentes, plan de continuidad, resumen de arquitectura y DPA. El botón de solicitud abre un correo a su contacto de seguridad.",
            "Una hoja de ruta con lo previsto y cuándo. Los huecos dichos con honestidad generan más confianza que el silencio.",
            "Su contacto de seguridad y un archivo /.well-known/security.txt, más la fecha de la última actualización."]),
            ("Reglas que sigue la página", [
            "Un control sale como «In place» solo si una política dice que está implantado y hay evidencia. Si no, sale «In progress» o «Not yet».",
            "Se genera de las mismas políticas y evidencias que sus respuestas a cuestionarios, así que nunca se contradicen.",
            "Sin logos de normas o marcos que no tenga, y sin «compliant» ni «audited» salvo que exista un informe.",
            "HTML estático, sin rastreadores y con una Content-Security-Policy estricta."]),
            ("Cómo se publica", [
            "Le entrego la carpeta estática (HTML y CSS) con un README corto.",
            "Usted elige un alojamiento que controle: Vercel, Netlify, Cloudflare Pages o GitHub Pages. Puedo hacer este paso dentro de su cuenta solo si me invita.",
            "Usted añade un registro CNAME, por ejemplo trust.sudominio.com, que apunte a ese alojamiento. Yo nunca cambio su DNS.",
            "Usted añade un enlace «Seguridad» o «Trust» en el pie de su web y crea su buzón de seguridad.",
            "Comprobamos juntos que HTTPS funciona, que la página carga sin rastreadores y que los enlaces de solicitud bajo NDA abren un correo."])],
        "ejemplo": "Trust page de ejemplo generada con políticas ficticias", "volver": "Respuestas a cuestionarios de seguridad para startups",
        "otro_h": "También se vende aparte", "no": ["Cambiar su DNS", "Auditar ni atestiguar sus controles", "Asesoría legal"]}},
    "pol": {"creem": "Starter policy pack adaptation", "en": {
        "path": "/security-policy-pack/", "h1": "Security policy pack for startups, adapted to your company",
        "intro": "Eight starter security policies adapted to your company as drafts for you to adopt, so your questionnaire answers have documents to cite. Nothing takes effect until your approver signs it off.",
        "precio": f"US${POLITICAS['ninguna']} one-time, or US${POLITICAS['algunas']} if you already have some policies. When ordered with a questionnaire it adds {HORAS_POLITICAS['ninguna']} hours to the turnaround ({HORAS_POLITICAS['algunas']} if you have some).",
        "cta": f"Order the policy pack for US${POLITICAS['ninguna']}",
        "secciones": [("How the adaptation works", [
            "Each template has blanks for your company: approver, security owner role, identity provider, review periods and similar details. I fill them in from your answers.",
            "You delete or change every statement that is not true today. A policy that describes controls you don't have is worse than no policy, because questionnaire answers will cite it.",
            "Each policy carries an owner, a version, the approver and a date. It is not in effect until the approver approves it and the date is filled in.",
            "Where it applies, you choose the honest option, for example that you do not currently hold an independent attestation such as SOC 2 or ISO/IEC 27001.",
            "The templates are written in English, the language most enterprise questionnaires use."])],
        "volver": "Security questionnaire answers for startups", "pols_h": "The 8 policies in the pack (templates, EN)",
        "otro_h": "Also sold separately", "no": ["Making a policy take effect: only your approver can adopt it", "Auditing or attesting your controls", "Legal advice"]},
        "es": {
        "path": "/es/paquete-politicas-seguridad/", "h1": "Paquete de políticas de seguridad para startups, adaptado a su empresa",
        "intro": "Ocho políticas de seguridad iniciales adaptadas a su empresa como borradores para que las adopte, de modo que sus respuestas a cuestionarios tengan documentos que citar. Nada entra en vigor hasta que su responsable lo aprueba.",
        "precio": f"US${POLITICAS['ninguna']}, pago único, o US${POLITICAS['algunas']} si ya tiene algunas políticas. Si lo pide con un cuestionario, suma {HORAS_POLITICAS['ninguna']} horas al plazo ({HORAS_POLITICAS['algunas']} si ya tiene algunas).",
        "cta": f"Contratar el paquete por US${POLITICAS['ninguna']}",
        "secciones": [("Cómo se adapta", [
            "Cada plantilla tiene huecos para su empresa: quién aprueba, el cargo responsable de seguridad, el proveedor de identidad, los periodos de revisión y datos parecidos. Los relleno con sus respuestas.",
            "Usted borra o cambia toda afirmación que hoy no sea cierta. Una política que describe controles que no tiene es peor que no tenerla, porque las respuestas a los cuestionarios la van a citar.",
            "Cada política lleva responsable, versión, quién la aprueba y fecha. No está en vigor hasta que su responsable la aprueba y se pone la fecha.",
            "Donde aplica, usted elige la opción honesta, por ejemplo que hoy no tiene una atestación independiente como SOC 2 o ISO/IEC 27001.",
            "Las plantillas están en inglés, el idioma de la mayoría de los cuestionarios de empresas grandes."])],
        "volver": "Respuestas a cuestionarios de seguridad para startups", "pols_h": "Las 8 políticas del paquete (plantillas, en inglés)",
        "otro_h": "También se vende aparte", "no": ["Poner una política en vigor: solo su responsable puede adoptarla", "Auditar ni atestiguar sus controles", "Asesoría legal"]}},
}
PT = {"en": {"o": "or", "cal": "book 15 minutes first", "precio_h": "Price and how to order", "no_h": "Not included", "pago": "Payment through Creem, which handles tax and the invoice."},
      "es": {"o": "o", "cal": "agende 15 minutos antes", "precio_h": "Precio y cómo contratar", "no_h": "Lo que no incluye", "pago": "El pago se hace con Creem, que se ocupa de los impuestos y la factura."}}


def producto(lang, clave) -> str:
    pr, t, pt = PRODUCTOS[clave], T[lang], PT[lang]
    d, otro = pr[lang], ("es" if lang == "en" else "en")
    tt = {"title": d["h1"], "desc": d["intro"], "path": d["path"]}
    ld = {"@context": "https://schema.org", "@type": "Service", "name": d["h1"], "description": d["intro"], "provider": {"@type": "Person", "name": "Jeremy López", "email": MAIL}}
    secs = "".join(f'<section aria-labelledby="h-s{i}"><h2 id="h-s{i}">{E(h)}</h2><ul class="lista">{"".join(f"<li>{E(x)}</li>" for x in items)}</ul></section>'
                   for i, (h, items) in enumerate(d["secciones"]))
    if clave == "trust":
        extra = f'<p><a href="{PP12}/trust/" hreflang="en">{E(d["ejemplo"])}</a></p>'
        secs = secs.replace("</ul></section>", f"</ul>{extra}</section>", 1)
    else:
        nombres = [n for _, n in POLS] if lang == "en" else POL_ES
        secs = (f'<section aria-labelledby="h-pols"><h2 id="h-pols">{E(d["pols_h"])}</h2><ul class="cols2">'
                + "".join(f'<li><a href="/docs/politicas/{f}" hreflang="en">{E(n)}</a></li>' for (f, _), n in zip(POLS, nombres)) + "</ul></section>" + secs)
    k2 = "pol" if clave == "trust" else "trust"
    return head(lang, tt, (pr["en"]["path"], pr["es"]["path"])) + f"""<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script></head>
<body><a class="skip" href="#main">{t["skip"]}</a>
<header class="hallmark"><div class="bar"><a class="tag" href="{t["path"]}">{E(d["volver"])}</a><a href="{pr[otro]["path"]}" hreflang="{otro}" lang="{otro}">{t["ol"]}</a></div>
<div class="hero"><h1>{E(d["h1"])}</h1><p class="sub">{E(d["intro"])}</p><p class="sub precio-linea">{E(d["precio"])}</p>
<p class="acciones"><a class="cta" href="{creem_url(pr["creem"])}" rel="noopener">{E(d["cta"])}</a> <span>{pt["o"]} <a href="{CAL}">{pt["cal"]}</a></span></p></div></header>
<main id="main" class="wrap">{secs}
<section id="comprar" aria-labelledby="h-precio"><h2 id="h-precio">{pt["precio_h"]}</h2><p>{E(d["precio"])} {pt["pago"]}</p>
<h3>{pt["no_h"]}</h3><ul class="no">{"".join(f"<li>{E(x)}</li>" for x in d["no"])}</ul></section>
<section id="contacto" aria-labelledby="h-otro"><h2 id="h-otro">{E(d["otro_h"])}</h2><ul><li><a href="{PRODUCTOS[k2][lang]["path"]}">{E(PRODUCTOS[k2][lang]["h1"])}</a></li>
<li><a href="{t["path"]}">{E(d["volver"])}</a></li></ul><p><a href="mailto:{MAIL}">{MAIL}</a></p></section>
</main><footer class="wrap"><p>{t["foot"]} · <a href="{REPO}">GitHub</a></p></footer></body></html>"""


def head(lang, t, alt=("/security-questionnaires/", "/es/cuestionarios-seguridad/")):
    return f"""<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(t["title"])}</title><meta name="description" content="{E(t["desc"])}"><link rel="canonical" href="{URL}{t["path"]}">
<link rel="alternate" hreflang="en" href="{URL}{alt[0]}"><link rel="alternate" hreflang="es" href="{URL}{alt[1]}">
<meta property="og:title" content="{E(t["title"])}"><meta property="og:description" content="{E(t["desc"])}"><meta property="og:image" content="{URL}/og.png">
<meta name="theme-color" content="#0f2a24"><link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="/site.css">"""


def hoja(t) -> str:
    h = t["hoja"]
    filas = []
    for f in M["filas"]:
        est = "owner" if not f["respuesta"] else ("rev" if f["revision"] else "ok")
        r = f["respuesta"] or h["dueno"]
        filas.append(f'<tr class="{est}"><td class="mono">{f["id"]}</td><td lang="en">{E(f["pregunta"])}</td><td><span class="r r-{(f["respuesta"] or "o").lower()}">{E(r)}</span></td>'
                     f'<td class="mono">{E(", ".join(f["citas"]) or "—")}</td><td>{E(h["estado"][est])}</td></tr>')
    return (f'<figure class="hoja"><div class="hoja-scroll"><table><thead><tr>{"".join(f"<th scope=col>{E(c)}</th>" for c in h["cols"])}</tr></thead><tbody>{"".join(filas)}</tbody></table></div>'
            f'<p class="sello" aria-hidden="true">{E(h["sello"])}</p><figcaption>{E(h["cap"])}</figcaption></figure>')


def page(lang) -> str:
    t, es = T[lang], lang == "es"
    fmt = (lambda n: f"{n:,}".replace(",", ".")) if es else (lambda n: f"{n:,}")
    niveles = "".join(f'<div class="plan"><h3>{E(t["niv"][n["id"]])}</h3><p class="precio"><b>US${fmt(n["precio"])}</b></p><p>{t["txt"]["horas"].replace("{h}", str(n["horas"]))}</p></div>' for n in NIVELES)
    niveles += f'<div class="plan"><h3>{E(t["niv"]["evidencias"])}</h3><p class="precio"><b>US${fmt(PRECIO_CON_EVIDENCIAS)}</b></p><p>{t["txt"]["horas"].replace("{h}", "72")}</p></div>'
    planes = "".join(f'<div class="plan mensual"><h3>{t["planes"][p["id"]]}</h3><p class="precio"><b>US${fmt(p["precio"])}</b>{"/mes" if es else "/month"}</p><p>{E(t["plan_d"][p["id"]])}</p></div>' for p in PLANES)
    sino = lambda n, sel="no": f'<select id="f-{n}" name="{n}" data-etiqueta="{E(t["f"][n])}"><option value="no"{" selected" if sel == "no" else ""}>{t["opt_no"]}</option><option value="si"{" selected" if sel == "si" else ""}>{t["opt_si"]}</option></select>'
    pol = "".join(f'<option value="{k}">{E(v)}</option>' for k, v in t["pol_opt"].items())
    fmts = "".join(f"<option>{E(x)}</option>" for x in t["fmt_opt"])
    txt = lambda n, tipo="text", extra="": f'<label for="f-{n}">{t["f"][n]}</label><input id="f-{n}" name="{n}" type="{tipo}" {extra} data-etiqueta="{E(t["f"][n])}">'
    form = (f'<fieldset><legend>{t["fs1"]}</legend>'
            f'<label for="f-preguntas">{t["f"]["preguntas"]}</label><input id="f-preguntas" name="preguntas" type="number" min="1" max="2000" value="200" inputmode="numeric" data-etiqueta="{E(t["f"]["preguntas"])}">'
            f'<label for="f-evidencias">{t["f"]["evidencias"]}</label>{sino("evidencias")}'
            f'<label for="f-politicas">{t["f"]["politicas"]}</label><select id="f-politicas" name="politicas" data-etiqueta="{E(t["f"]["politicas"])}">{pol}</select>'
            f'<label for="f-trust">{t["f"]["trust"]}</label>{sino("trust")}<label for="f-urgente">{t["f"]["urgente"]}</label>{sino("urgente")}'
            f'<label for="f-por_mes">{t["f"]["por_mes"]}</label><input id="f-por_mes" name="por_mes" type="number" min="0" max="10" value="1" inputmode="numeric" data-etiqueta="{E(t["f"]["por_mes"])}"></fieldset>'
            f'<fieldset><legend>{t["fs2"]}</legend><label for="f-formato">{t["f"]["formato"]}</label><select id="f-formato" name="formato" data-etiqueta="{E(t["f"]["formato"])}">{fmts}</select>'
            + txt("empresa", extra='autocomplete="organization"') + txt("aprobador", extra='autocomplete="name"') + txt("correo", "email", 'autocomplete="email"')
            + txt("nube") + txt("plazo", "date") + "</fieldset>")
    salida = "".join(f'<div><dt>{t["out"][k]}</dt><dd id="a-{k}">—</dd></div>' for k in ("nivel", "precio", "extras", "total", "plazo")) + f'<div class="ancho"><dt>{t["out"]["plan"]}</dt><dd id="a-plan">—</dd></div>'
    datos = {"NIVELES": NIVELES, "PRECIO_CON_EVIDENCIAS": PRECIO_CON_EVIDENCIAS, "HORAS_EXTRA_GRANDE": HORAS_EXTRA_GRANDE, "POLITICAS": POLITICAS, "HORAS_POLITICAS": HORAS_POLITICAS,
             "TRUST_PAGE": TRUST_PAGE, "URGENCIA": URGENCIA, "PLANES": PLANES, "textos": t["txt"] | {"niveles": t["niv"], "planes": t["planes"]}}
    proof = "".join(f'<div class="dato"><b>{v}</b><span>{E(x)}</span></div>' for v, x in t["proof"])
    docs = "".join(f'<li><a href="/docs/{f}">{E(es_n if es else en_n)}</a></li>' for f, en_n, es_n in DOCS)
    pols = "".join(f'<li><a href="/docs/politicas/{f}" hreflang="en">{E(n)}</a></li>' for f, n in POLS)
    faq = "".join(f"<details><summary>{E(q)}</summary><p>{E(a)}</p></details>" for q, a in t["faq"])
    ld = {"@context": "https://schema.org", "@type": "Service", "name": t["title"], "description": t["desc"], "provider": {"@type": "Person", "name": "Jeremy López", "email": MAIL},
          "offers": [{"@type": "Offer", "price": n["precio"], "priceCurrency": "USD", "name": t["niv"][n["id"]]} for n in NIVELES]}
    return head(lang, t) + f"""<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script></head>
<body><a class="skip" href="#main">{t["skip"]}</a>
<header class="hallmark"><div class="bar"><span class="tag">{t["tag"]}</span><a href="{t["other"]}" hreflang="{"es" if lang == "en" else "en"}" lang="{"es" if lang == "en" else "en"}">{t["ol"]}</a></div>
<div class="hero"><h1>{E(t["h1"])}</h1><p class="sub">{E(t["hero"])}</p>
<p class="acciones"><a class="cta" href="#cfg">{t["cta"]}</a><a class="cta sec" href="{CAL}">{t["cta2"]}</a></p>{hoja(t)}</div></header>
<main id="main" class="wrap">
<section aria-labelledby="h-prob"><h2 id="h-prob">{t["prob_h"]}</h2><ul class="lista">{"".join(f"<li>{E(x)}</li>" for x in t["prob"])}</ul>
<p class="fuente">{t["prob_src"]}: <a href="https://drata.com/blog/soc-2-audit-cost">drata.com/blog/soc-2-audit-cost</a></p></section>
<section aria-labelledby="h-proof"><h2 id="h-proof">{t["proof_h"]}</h2><div class="datos">{proof}</div><p>{E(t["proof_p"])} <a href="{PP12}{"/es/asistente-cuestionarios/" if es else "/"}">{t["proof_l"]}</a></p></section>
<section aria-labelledby="h-proc"><h2 id="h-proc">{t["proc_h"]}</h2><ol class="pasos">{"".join(f"<li>{E(x)}</li>" for x in t["proc"])}</ol><p class="aviso">{E(t["plazo"])}</p></section>
<section aria-labelledby="h-price"><h2 id="h-price">{t["price_h"]}</h2><div class="planes">{niveles}</div>
<h3>{t["extra_h"]}</h3><ul class="lista">{"".join(f"<li>{E(x)}</li>" for x in t["extra"])}</ul><h3>{t["plan_h"]}</h3><div class="planes">{planes}</div><p>{E(t["price_n"])}</p></section>
<section id="cfg" aria-labelledby="h-cfg"><h2 id="h-cfg">{t["cfg_h"]}</h2><p class="lead">{E(t["cfg_p"])}</p>
<div class="cfg"><form id="estimador" class="form-cfg">{form}<button class="cta sec" type="submit">{t["cfg_btn"]}</button></form><div class="salida"><dl class="cfg-out" aria-live="polite">{salida}</dl><p id="a-urgente" class="nota-urg" aria-live="polite"></p></div></div>
<script type="application/json" id="datos-alcance">{json.dumps(datos, ensure_ascii=False).replace("</", "<\\/")}</script></section>
<section aria-labelledby="h-trust"><h2 id="h-trust">{t["trust_h"]}</h2><p class="lead">{E(t["trust_p"])}</p><p><a href="{PRODUCTOS["trust"][lang]["path"]}">{t["trust_mas"]}</a> · <a href="{PP12}/trust/" hreflang="en">{t["trust_l"]}</a></p></section>
<section aria-labelledby="h-no"><h2 id="h-no">{t["no_h"]}</h2><ul class="no">{"".join(f"<li>{E(x)}</li>" for x in t["no"])}</ul></section>
<section aria-labelledby="h-docs"><h2 id="h-docs">{t["docs_h"]}</h2><ul>{docs}</ul><h3>{t["pols_h"]}</h3><ul class="cols2">{pols}</ul><p><a href="{PRODUCTOS["pol"][lang]["path"]}">{t["pol_mas"]}</a></p></section>
<section aria-labelledby="h-faq"><h2 id="h-faq">{t["faq_h"]}</h2>{faq}</section>
<section id="contacto" aria-labelledby="h-c"><h2 id="h-c">{"Contacto" if es else "Contact"}</h2><p><a href="mailto:{MAIL}">{MAIL}</a> · <a href="{CAL}">{t["cta2"]}</a></p></section>
</main><footer class="wrap"><p>{t["foot"]} · <a href="{REPO}">GitHub</a></p></footer><script src="/alcance.js"></script></body></html>"""


def main():
    if SITE.exists():
        shutil.rmtree(SITE)
    for d in ("security-questionnaires", "es/cuestionarios-seguridad", "docs/politicas"):
        (SITE / d).mkdir(parents=True, exist_ok=True)
    shutil.copytree(ROOT / "web" / "fonts", SITE / "fonts")
    for f in ("site.css", "alcance.js", "favicon.svg", "vercel.json", "og.png"):
        if (ROOT / "web" / f).exists():
            shutil.copy(ROOT / "web" / f, SITE / f)
    for f, *_ in DOCS:
        shutil.copy(ROOT / "negocio" / f, SITE / "docs" / f)
    for f, _ in POLS:
        shutil.copy(ROOT / "negocio" / "politicas" / f, SITE / "docs" / "politicas" / f)
    for lang, rutas in (("en", ("", "security-questionnaires")), ("es", ("es", "es/cuestionarios-seguridad"))):
        for r in rutas:
            (SITE / r / "index.html").write_text(page(lang), encoding="utf-8")
    for clave, pr in PRODUCTOS.items():
        for lang in ("en", "es"):
            destino = SITE / pr[lang]["path"].strip("/") / "index.html"
            destino.parent.mkdir(parents=True, exist_ok=True)
            destino.write_text(producto(lang, clave), encoding="utf-8")
    (SITE / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {URL}/sitemap.xml\n", encoding="utf-8")
    (SITE / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
                                      + "".join(f"<url><loc>{URL}{p}</loc></url>" for p in ("/security-questionnaires/", "/es/cuestionarios-seguridad/", *(pr[l]["path"] for pr in PRODUCTOS.values() for l in ("en", "es")))) + "</urlset>\n", encoding="utf-8")
    print("site/ listo:", sum(1 for _ in SITE.rglob("*") if _.is_file()), "archivos")


if __name__ == "__main__":
    main()
    import creem  # enlaces de pago de Creem (negocio/creem-links.json)
    print("enlaces de Creem en", creem.inyectar(ROOT), "páginas")
    import seo  # SEO: og/twitter/JSON-LD que falten (scripts/seo.py)
    print("SEO completado en", seo.completar(ROOT), "páginas")
