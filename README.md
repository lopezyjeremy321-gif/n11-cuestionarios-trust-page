# N11 · Respuesta a cuestionarios de seguridad + trust page

Servicio para **startups B2B de 5–30 personas que venden a empresas grandes antes de tener SOC 2**: un cliente enterprise manda un cuestionario de seguridad de 100–300 preguntas y hay que responderlo bien y rápido. Jeremy redacta cada respuesta a partir de las políticas y evidencias del cliente, **cita la fuente de cada una**, marca lo que solo el dueño puede decidir y **el responsable del cliente aprueba cada respuesta** antes de que salga. Entrega en 48–72 h, en el formato original. Opcional: paquete inicial de políticas (borradores) y trust page para su dominio. Prueba técnica: **PP12** (`pp12-cuestionarios-seguridad`).

Página: https://n11-cuestionarios-trust-page.vercel.app/es/cuestionarios-seguridad/ · English: https://n11-cuestionarios-trust-page.vercel.app/security-questionnaires/

![Página](docs/capturas/pagina-claro.png)
![Estimador](docs/capturas/estimador.png)

## Qué incluye
- **Cabecera con la hoja real de PP12**: cinco filas tal como las propuso el asistente (Yes con cita, Partial, No, «requires owner input» y un Yes equivocado que quedó marcado) con el sello «Nada sale sin la aprobación del dueño».
- **Cifras medidas en PP12** (un test comprueba que coinciden): 86,6 % de citas correctas, 86 % de cobertura, 48,5 % marcadas para revisión, 0 «Yes» sin evidencia, sobre 200 preguntas.
- **Estimador de alcance + formulario de entrada**: preguntas, evidencias, políticas, trust page, urgencia y cuestionarios al mes → nivel, precio, extras, total, plazo y si conviene un plan mensual; el botón abre un correo con todo (no se envía ni se guarda nada). Misma lógica en Python (`servicio/alcance.py`) y JS (`web/alcance.js`), comparadas con node.
- **Negocio** (`negocio/`): contrato (la empresa responde de la veracidad, Jeremy no certifica, confidencialidad, límite de responsabilidad), NDA, formulario de entrada, proceso de entrega, **paquete de 8 políticas en borrador** (EN), plantilla de trust page y cómo publicarla en el dominio del cliente, textos de Upwork/Contra, prospección (borradores, CAN-SPAM), CRM, métricas y productos de Creem.

## Precios [inferencia, pendientes de aprobación de Jeremy]
US$300 (≤ 100 preguntas, 48 h) · US$500 (≤ 250, 72 h) · US$800 (> 250 o con evidencias, 72 h) · planes US$400 y US$900/mes · extras: políticas US$300 (US$150 si ya hay algunas), trust page US$200, urgencia 24 h +25 %.

## Resultados (`verificacion/resultados.json`)
| Medición | Resultado |
|---|---|
| Estimador en el navegador = Python (3 casos, incluido 200 preguntas sin políticas + trust page → US$1.000, 120 h) | sí |
| La solicitud abre un correo a jeremy@ con los datos y la estimación | sí |
| Hoja de PP12 en la cabecera (5 filas + sello) | sí |
| Accesibilidad (axe, EN/ES, claro y oscuro) | 0 violaciones |
| Móvil 390 px sin scroll horizontal · errores de JS | sí · 0 |
| Pruebas | 10/10 OK |

## Cómo correrlo
```
python scripts/build_site.py
python scripts/verify_site.py          # Playwright + axe, puerto 4621
python -m unittest discover -s tests -t .
```

Autor: Jeremy López · Jeiperd Solutions · English: [README.en.md](README.en.md) · Licencia MIT
