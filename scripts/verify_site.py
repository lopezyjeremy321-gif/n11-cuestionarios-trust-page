"""Verificación de N11: axe (WCAG 2.2 AA + buenas prácticas) en EN y ES, claro y oscuro; móvil 390 px sin scroll horizontal;
el estimador usado de verdad (se cambian respuestas y se compara con Python, se envía y se lee el mailto); la hoja de PP12 en la
cabecera; documentos servidos. Salida: verificacion/sitio.json y verificacion/resultados.json. Puerto local 4621."""
import functools
import json
import re
import subprocess
import sys
import threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import unquote

from axe_playwright_python.sync_playwright import Axe
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from servicio.alcance import estimar  # noqa: E402

TAGS = ["wcag2a", "wcag2aa", "wcag21a", "wcag21aa", "wcag22aa", "best-practice"]
PAGINAS = ("/security-questionnaires/", "/es/cuestionarios-seguridad/", "/", "/es/", "/trust-page/", "/es/pagina-de-confianza/", "/security-policy-pack/", "/es/paquete-politicas-seguridad/")
PUERTO = 5122


class Q(SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def guess_type(self, path):
        return "text/javascript" if str(path).endswith(".js") else super().guess_type(path)


def leer(pg):
    return {k: pg.inner_text(f"#a-{k}") for k in ("nivel", "precio", "extras", "total", "plazo", "plan")}


def main():
    s = ThreadingHTTPServer(("127.0.0.1", PUERTO), functools.partial(Q, directory=str(ROOT / "site")))
    threading.Thread(target=s.serve_forever, daemon=True).start()
    base = f"http://127.0.0.1:{PUERTO}"
    out = {"axe": {}}
    axe = Axe()
    shots = ROOT / "docs" / "capturas"
    shots.mkdir(parents=True, exist_ok=True)
    errores = []
    with sync_playwright() as p:
        b = p.chromium.launch()
        for scheme in ("light", "dark"):
            ctx = b.new_context(color_scheme=scheme, viewport={"width": 1280, "height": 900})
            pg = ctx.new_page()
            for path in PAGINAS:
                pg.goto(base + path)
                pg.evaluate("document.querySelectorAll('details').forEach(d => d.open = true)")
                v = axe.run(pg, options={"runOnly": {"type": "tag", "values": TAGS}}).response["violations"]
                out["axe"][f"{path} {scheme}"] = [{"id": x["id"], "n": len(x["nodes"]), "target": x["nodes"][0]["target"]} for x in v]
            pg.goto(base + PAGINAS[1])
            pg.screenshot(path=str(shots / f"pagina-{'oscuro' if scheme == 'dark' else 'claro'}.png"), full_page=(scheme == "light"))
            if scheme == "light":
                pg.goto(base + PAGINAS[0])
                pg.screenshot(path=str(ROOT / "web" / "og.png"), clip={"x": 0, "y": 0, "width": 1200, "height": 630})
            ctx.close()

        ctx = b.new_context(viewport={"width": 1280, "height": 900})
        pg = ctx.new_page()
        pg.on("pageerror", lambda e: errores.append(str(e)))
        pg.on("console", lambda m: errores.append(m.text) if m.type == "error" else None)
        pg.goto(base + PAGINAS[1])
        inicial = leer(pg)
        casos = []
        for entrada in ({"preguntas": "200", "politicas": "ninguna", "trust": "si", "por_mes": "1"},
                        {"preguntas": "80", "politicas": "completas", "trust": "no", "urgente": "si", "por_mes": "1"},
                        {"preguntas": "320", "evidencias": "si", "politicas": "algunas", "urgente": "no", "por_mes": "3"}):
            for k, v in entrada.items():
                if k in ("preguntas", "por_mes"):
                    pg.fill(f"#f-{k}", v)
                else:
                    pg.select_option(f"#f-{k}", v)
            pagina = leer(pg)
            d = {k: pg.eval_on_selector(f"#f-{k}", "e => e.value") for k in ("preguntas", "evidencias", "politicas", "trust", "urgente", "por_mes")}
            py = estimar(int(d["preguntas"]), d["evidencias"] == "si", d["politicas"], d["trust"] == "si", d["urgente"] == "si", int(d["por_mes"]))
            iguales = int(re.sub(r"\D", "", pagina["total"])) == py["total"] and str(py["horas"]) in pagina["plazo"]
            casos.append({"entrada": d, "pagina": pagina, "python": py, "iguales": iguales})
        pg.fill("#f-empresa", "Empresa de prueba (demo)")
        pg.fill("#f-aprobador", "Fundadora (demo), CEO")
        pg.fill("#f-correo", "ceo@empresa-demo.test")
        pg.locator("#cfg").scroll_into_view_if_needed()
        pg.screenshot(path=str(shots / "estimador.png"))
        # El envío abre un mailto: se intercepta la navegación para leerlo sin abrir un cliente de correo.
        pg.evaluate("window.__mailto = null; document.addEventListener('n11:solicitud', e => { window.__mailto = e.detail })")
        mailto = ""
        try:
            pg.click("#estimador button[type=submit]")
            mailto = pg.evaluate("window.__mailto") or ""
        except Exception as e:  # noqa: BLE001
            errores.append(f"mailto: {e}")
        cuerpo = unquote(mailto)
        envio = {"mailto_a_jeremy": mailto.startswith("mailto:jeremy@jeiperdservices.com"), "lleva_empresa": "Empresa de prueba (demo)" in cuerpo,
                 "lleva_estimacion": "Estimación" in cuerpo and "US$" in cuerpo}
        hoja = {"filas": pg.locator(".hoja tbody tr").count(), "sello": pg.locator(".sello").count()}
        archivos = {}
        for f in ("/docs/CONTRATO.md", "/docs/NDA.md", "/docs/CUESTIONARIO-ENTRADA.md", "/docs/PROCESO.md", "/docs/TRUST-PAGE.md",
                  "/docs/politicas/01-information-security-policy.md", "/docs/politicas/08-data-protection-retention-policy.md"):
            r = pg.request.get(base + f)
            archivos[f] = r.status == 200 and len(r.body()) > 300
        ctx.close()
        m = b.new_context(viewport={"width": 390, "height": 844}, color_scheme="dark")
        pg = m.new_page()
        for path in PAGINAS:
            pg.goto(base + path)
            out[f"movil {path}"] = pg.evaluate("document.documentElement.scrollWidth <= innerWidth")
        pg.goto(base + PAGINAS[1])
        pg.screenshot(path=str(shots / "movil-oscuro.png"))
        b.close()
    s.shutdown()
    out.update({"estimador": {"inicial": inicial, "casos": casos, "envio": envio}, "hoja": hoja, "archivos": archivos, "errores_js": errores})
    out["axe_total"] = sum(sum(x["n"] for x in v) for v in out["axe"].values())
    (ROOT / "verificacion").mkdir(exist_ok=True)
    (ROOT / "verificacion" / "sitio.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    pruebas = subprocess.run([sys.executable, "-X", "utf8", "-m", "unittest", "discover", "-s", "tests", "-t", "."], cwd=ROOT, capture_output=True, text=True)
    n = re.search(r"Ran (\d+) tests", pruebas.stderr)
    res = {"fecha": "2026-12-02", "estimador": out["estimador"], "hoja_pp12": hoja, "axe_violaciones_total": out["axe_total"], "paginas_x_modos": len(out["axe"]),
           "errores_js": len(errores), "movil_sin_scroll_horizontal": all(v for k, v in out.items() if k.startswith("movil ")), "archivos": archivos,
           "pruebas": {"ejecutadas": int(n.group(1)) if n else 0, "ok": pruebas.returncode == 0, "saltadas": pruebas.stderr.count("skipped")}}
    res["criterios"] = {
        "estimador_igual_que_python": all(c["iguales"] for c in casos), "estimador_inicial_200_preguntas_500": "500" in inicial["total"],
        "solicitud_abre_correo_con_datos": all(envio.values()), "hoja_pp12_5_filas_y_sello": hoja == {"filas": 5, "sello": 1},
        "documentos_servidos": all(archivos.values()), "axe_0": out["axe_total"] == 0, "movil_ok": res["movil_sin_scroll_horizontal"],
        "sin_errores_js": not errores, "pruebas_ok": res["pruebas"]["ok"],
    }
    (ROOT / "verificacion" / "resultados.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(res["criterios"], ensure_ascii=False, indent=1))
    print(json.dumps({k: v for k, v in out["axe"].items() if v}, ensure_ascii=False))
    print(json.dumps(casos, ensure_ascii=False)[:1500], envio, errores)


if __name__ == "__main__":
    main()
