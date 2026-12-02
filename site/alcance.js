// Estimador de alcance y precio de N11. Misma lógica que servicio/alcance.py (los tests comparan las dos con node).
// El botón abre un correo con el alcance y los datos de entrada; no se envía nada a ningún servidor.
"use strict";
const N11 = {
  estimar(c, preguntas, evidencias, politicas, trust, urgente, porMes) {
    const q = Math.max(1, Math.min(2000, Math.floor(Number(preguntas) || 1)));
    const pol = Object.prototype.hasOwnProperty.call(c.POLITICAS, politicas) ? politicas : "completas";
    const m = Math.max(0, Math.min(10, Math.floor(Number(porMes) || 0)));
    const nivel = c.NIVELES.find((n) => n.max === null || q <= n.max);
    let base = evidencias ? c.PRECIO_CON_EVIDENCIAS : nivel.precio;
    let horas = nivel.horas + (q > 400 ? c.HORAS_EXTRA_GRANDE : 0) + c.HORAS_POLITICAS[pol];
    const urgenteOk = Boolean(urgente) && q <= 100 && pol === "completas" && !evidencias;
    if (urgenteOk) {
      base = Math.round(base * (1 + c.URGENCIA));
      horas = 24;
    }
    const extras = c.POLITICAS[pol] + (trust ? c.TRUST_PAGE : 0);
    let plan = null;
    for (const p of c.PLANES) {
      if (m >= 1 && m <= p.cuestionarios && (p.max_preguntas === null || q <= p.max_preguntas)) { plan = p; break; }
    }
    const sueltoMes = base * m;
    const conviene = plan !== null && plan.precio < sueltoMes + (trust ? c.TRUST_PAGE : 0);
    return { nivel: evidencias ? "evidencias" : nivel.id, precio: base, extras, total: base + extras, horas, urgente: urgenteOk,
      plan: plan ? plan.id : null, plan_precio: plan ? plan.precio : 0, suelto_mes: sueltoMes, plan_conviene: conviene };
  },
};
if (typeof module !== "undefined") module.exports = N11;

if (typeof document !== "undefined") {
  const f = document.getElementById("estimador");
  if (f) {
    const c = JSON.parse(document.getElementById("datos-alcance").textContent);
    const t = c.textos;
    const lang = document.documentElement.lang === "es" ? "es" : "en";
    const fmt = (x) => "US$" + x.toLocaleString(lang === "es" ? "es-ES" : "en-US", { useGrouping: "always" });
    const leer = () => {
      const d = new FormData(f);
      return N11.estimar(c, d.get("preguntas"), d.get("evidencias") === "si", d.get("politicas"), d.get("trust") === "si", d.get("urgente") === "si", d.get("por_mes"));
    };
    const pintar = () => {
      const r = leer();
      document.getElementById("a-nivel").textContent = t.niveles[r.nivel];
      document.getElementById("a-precio").textContent = fmt(r.precio);
      document.getElementById("a-extras").textContent = r.extras ? fmt(r.extras) : "—";
      document.getElementById("a-total").textContent = fmt(r.total);
      document.getElementById("a-plazo").textContent = t.horas.replace("{h}", r.horas);
      document.getElementById("a-plan").textContent = r.plan
        ? (r.plan_conviene ? t.plan_si : t.plan_no).replace("{p}", t.planes[r.plan]).replace("{x}", fmt(r.plan_precio)).replace("{s}", fmt(r.suelto_mes))
        : t.plan_ninguno;
      document.getElementById("a-urgente").textContent = r.urgente ? t.urgente_si : (f.elements.urgente.value === "si" ? t.urgente_no : "");
    };
    f.addEventListener("input", pintar);
    f.addEventListener("change", pintar);
    pintar();
    f.addEventListener("submit", (ev) => {
      ev.preventDefault();
      const r = leer();
      const lineas = [...f.querySelectorAll("[data-etiqueta]")].map((el) => `${el.dataset.etiqueta}: ${el.tagName === "SELECT" ? el.selectedOptions[0].textContent : (el.value || "—")}`);
      lineas.push(`${t.estimado}: ${t.niveles[r.nivel]} · ${fmt(r.total)} · ${t.horas.replace("{h}", r.horas)}`);
      const asunto = encodeURIComponent(t.asunto);
      const url = `mailto:jeremy@jeiperdservices.com?subject=${asunto}&body=${encodeURIComponent(lineas.join("\n"))}`;
      document.dispatchEvent(new CustomEvent("n11:solicitud", { detail: url }));   // lo usa la verificación automática
      window.location.href = url;
    });
  }
}
