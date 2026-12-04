# DECISIONES · N11

| Fecha | Decisión | Por qué |
|---|---|---|
| 2026-12-02 | La lista auditada deja N11 «SE QUEDA» (P12, US$300–800): se construye el prompt tal cual. | Sin ajustes de la auditoría. |
| 2026-12-02 | Precios por cuestionario US$300 (≤ 100), US$500 (≤ 250), US$800 (> 250 o con evidencias); planes US$400 y US$900/mes. **[inferencia]** del estudio. | Vienen del prompt. **Jeremy debe aprobarlos.** |
| 2026-12-02 | Plazos: 48 h hasta 100 preguntas, 72 h hasta 250 y más; > 400 preguntas +48 h; sin políticas +48 h (algunas +24 h); urgencia 24 h (+25 %) solo ≤ 100 preguntas con políticas y sin evidencias. **[inferencia]** | El prompt dice 48–72 h; los cortes y recargos son propuesta mía. Jeremy debe aprobarlos. |
| 2026-12-02 | Extras: paquete de políticas US$300 (US$150 si ya hay algunas), trust page US$200 una vez (incluida en los planes). Plan Base = 1 cuestionario ≤ 250 al mes; Pro = hasta 3 de cualquier tamaño. **[inferencia]** | El prompt fija el rango del plan (US$400–900) pero no qué incluye cada uno. Jeremy debe aprobarlo. |
| 2026-12-02 | El estimador recomienda el plan solo si cuesta menos que pagar sueltos ese mes (incluida la trust page). | Recomendar el plan caro cuando no conviene sería venta engañosa. |
| 2026-12-02 | Formulario de entrada y estimador en un solo formulario que abre un correo (mailto); nada se guarda ni se envía a un servidor. | Sin backend; la CSP tiene `form-action 'none'`. Un evento `n11:solicitud` permite a la verificación leer el correo sin abrir un cliente. |
| 2026-12-02 | Cabecera con 5 filas reales de PP12, incluida una respuesta «Yes» equivocada y marcada. | Muestra el método y el motivo de la aprobación obligatoria mejor que un texto. |
| 2026-12-02 | Cifra de mercado: solo la del prompt (SOC 2 ≥ US$25k el primer año), con su fuente de proveedor (Drata) enlazada y marcada como tal. | Regla: cifras solo del prompt o de una fuente abierta. |
| 2026-12-02 | Contrato: el cliente responde de la veracidad, aprobación por respuesta, Jeremy no audita ni certifica ni entra en portales, confidencialidad (sin enviar documentos a IA de terceros sin consentimiento, borrado a 30 días), responsabilidad limitada a lo pagado. | Lo pide el prompt; el riesgo principal es declarar controles que no existen. Debe revisarlo un abogado. |
| 2026-12-02 | Paquete de 8 políticas en inglés, marcadas «DRAFT TEMPLATE … Not in effect until approved», con marcadores `{{...}}` y opciones «[Choose one]» honestas (p. ej. «no pentest yet»). | Que una plantilla no lleve al cliente a declarar algo que no hace. Un test exige el aviso en las 8. |
| 2026-12-02 | Fuentes: Spectral 700, Wix Madefor Text 400/700, Kode Mono 400 (OFL-1.1, Fontsource vía jsDelivr). Puerto 4621. | No usadas antes; rango de puertos asignado 4620–4629. |

## 2026-12-02 · Precios aprobados y Creem

- **Precios aprobados por delegación**: Jeremy delegó la aprobación en el chat el 2026-12-02 («sé tú el juez»). Se aprueban los precios ya publicados; se revisan tras el primer cliente real con horas medidas.
- Productos creados en Creem (merchant of record, tienda Jeiperd, modo live, categoría fiscal «Digital goods or service»). Solo productos de precio fijo; lo que es «desde» o a medida sigue por presupuesto.
- La página muestra una sección «Contratar / Buy» generada por `scripts/creem.py` a partir de `negocio/creem-links.json`.

| Producto | Precio | Enlace de pago |
|---|---|---|
| Security questionnaire · up to 100 questions | US$300 | https://www.creem.io/payment/prod_OUlZZlkq1tHb3B8QpFpkV |
| Security questionnaire · up to 250 questions | US$500 | https://www.creem.io/payment/prod_2MKkYuZ0dajSwD5X5Q1vdC |
| Security questionnaire · 250+ or with evidence pack | US$800 | https://www.creem.io/payment/prod_2cCRkaUDx23oCNOWvhByT1 |
| Starter policy pack adaptation | US$300 | https://www.creem.io/payment/prod_3qe9gXWbg5zhwR5EhPJpDJ |
| Trust page setup | US$200 | https://www.creem.io/payment/prod_7jme6jBd95FZJ86cRVrfTm |
| Questionnaire plan · Base | US$400/mes | https://www.creem.io/payment/prod_rw7po1yBGpbeUDUDObu2V |
| Questionnaire plan · Pro | US$900/mes | https://www.creem.io/payment/prod_34jA1ZU7FTlSb1nnUNNGFp |


## 2026-12-04 · Páginas por producto

- Nuevas páginas `/trust-page/` (`/es/pagina-de-confianza/`) y `/security-policy-pack/` (`/es/paquete-politicas-seguridad/`), con precio y enlace de Creem de `negocio/creem-links.json`; 50 preguntas frecuentes por idioma y página.
- Un solo botón principal por página (compras y configurador en `cta sec`). Se quitan la etiqueta de cabecera, los bordes laterales de color y «certifying» del texto. H1 con el servicio y para quién.
