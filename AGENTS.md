# AGENTS.md · N11 Cuestionarios de seguridad + trust page

Prompt de origen: «N11» en `prompts/PROMPTS-NEGOCIOS-11-20.md`; lista auditada: SE QUEDA, prueba P12, US$300–800 por cuestionario.

| Qué | Dónde / comando |
|---|---|
| Precios, plazos, planes y estimador (fuente única) | `servicio/alcance.py`; espejo JS `web/alcance.js` |
| Muestra y cifras de PP12 (copiadas; un test las compara si `../pp12-cuestionarios-seguridad` existe) | `datos/pp12-muestra.json` |
| Documentos de negocio, políticas en borrador | `negocio/`, `negocio/politicas/` |
| Sitio | `python scripts/build_site.py` → `site/` (Vercel `n11-cuestionarios-trust-page`, Root Directory `site`) |
| Verificación (puerto 4621) | `python scripts/verify_site.py` → `verificacion/resultados.json`, `docs/capturas/` |
| Pruebas | `python -m unittest discover -s tests -t .` |

## Reglas
- Nada se envía ni publica sin Jeremy: los textos de `negocio/` son borradores.
- Nunca un «Yes» sin documento; el cliente es responsable de la veracidad; Jeremy no audita ni certifica.
- Si cambian las cifras de PP12, regenerar `datos/pp12-muestra.json` y el sitio.
- Python: el venv de `n02-accesibilidad-ecommerce` (playwright + axe) basta; no hay dependencias extra.
