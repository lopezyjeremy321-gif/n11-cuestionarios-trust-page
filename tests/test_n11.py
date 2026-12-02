"""Pruebas de N11: contraste, estimador JS = Python, reglas de precio y plazo, cifras de la página iguales a las de PP12,
plantillas de políticas marcadas como borrador, palabras prohibidas y datos privados."""
import json
import re
import shutil
import subprocess
import unittest
from pathlib import Path

from servicio.alcance import NIVELES, PLANES, estimar

ROOT = Path(__file__).resolve().parent.parent
PP12 = ROOT.parent / "pp12-cuestionarios-seguridad" / "verificacion" / "cuestionarios.json"


def _lum(h):
    h = h.lstrip("#")
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    c = [x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def ratio(a, b):
    la, lb = sorted((_lum(a), _lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


PARES = {"texto": ("#121a17", "#f3f6f4"), "texto tarjeta": ("#121a17", "#ffffff"), "apagado": ("#45524c", "#f3f6f4"), "apagado tarjeta": ("#45524c", "#ffffff"),
         "enlace": ("#0b6b4f", "#f3f6f4"), "enlace tarjeta": ("#0b6b4f", "#ffffff"), "peligro": ("#b3361a", "#f3f6f4"), "héroe": ("#eef4ef", "#0f2a24"),
         "héroe apagado": ("#c3d3cb", "#0f2a24"), "registro": ("#c8f169", "#0f2a24"), "botón héroe": ("#0f2a24", "#c8f169"), "botón main": ("#ffffff", "#0b6b4f"),
         "hoja": ("#121a17", "#ffffff"), "hoja cabecera": ("#121a17", "#e6ece8"), "hoja apagado": ("#45524c", "#ffffff"), "sello": ("#b3361a", "#ffffff"),
         "yes": ("#0a4f37", "#dcf3e6"), "partial": ("#6b4500", "#fbeccb"), "no": ("#2d3a52", "#e4e8ef"), "dueño": ("#8f2a12", "#fde3dc"),
         "estado dueño": ("#8f2a12", "#ffffff"), "estado revisar": ("#6b4500", "#ffffff"),
         "osc texto": ("#e9efe9", "#0c1210"), "osc tarjeta": ("#e9efe9", "#131c19"), "osc apagado": ("#b4c2bb", "#131c19"), "osc apagado fondo": ("#b4c2bb", "#0c1210"),
         "osc enlace": ("#7fe0b8", "#0c1210"), "osc enlace tarjeta": ("#7fe0b8", "#131c19"), "osc peligro": ("#ff9c86", "#0c1210"), "osc héroe": ("#eef4ef", "#08130f"),
         "osc héroe apagado": ("#c3d3cb", "#08130f"), "osc registro": ("#c8f169", "#08130f"), "osc botón main": ("#0f2a24", "#c8f169")}
PROHIBIDAS = re.compile(r"\b(certificad[oa]s?|garantizad[oa]s?|certified|guaranteed)\b", re.I)
PRIVADOS = ("luisfeliz073", "lopezyjeremy321@gmail")


class Contraste(unittest.TestCase):
    def test_tokens(self):
        malos = {k: round(ratio(a, b), 2) for k, (a, b) in PARES.items() if ratio(a, b) < 4.5}
        self.assertFalse(malos, malos)


class Estimador(unittest.TestCase):
    CASOS = [(100, False, "completas", False, False, 1), (101, False, "completas", False, False, 1), (250, False, "algunas", True, False, 2), (251, False, "ninguna", False, False, 0),
             (200, True, "completas", False, False, 1), (80, False, "completas", False, True, 1), (80, False, "ninguna", False, True, 1), (500, False, "completas", True, False, 3),
             (0, False, "rara", False, False, -2), (3000, False, "completas", False, False, 12), (60, False, "completas", True, False, 2), ("abc", False, "completas", False, False, "x")]

    def test_js_igual_que_python(self):
        node = shutil.which("node")
        if not node:
            self.skipTest("node no instalado")
        from servicio import alcance as a
        c = {k: getattr(a, k) for k in ("NIVELES", "PRECIO_CON_EVIDENCIAS", "HORAS_EXTRA_GRANDE", "POLITICAS", "HORAS_POLITICAS", "TRUST_PAGE", "URGENCIA", "PLANES")}
        js = (f"const N=require({json.dumps(str(ROOT / 'web' / 'alcance.js'))});const c={json.dumps(c)};"
              f"console.log(JSON.stringify({json.dumps(self.CASOS)}.map(x=>N.estimar(c,...x))))")
        out = json.loads(subprocess.run([node, "-e", js], capture_output=True, text=True, check=True).stdout)

        def py(q, *r):
            try:
                int(q)
            except ValueError:
                q = 1
            return estimar(q, r[0], r[1], r[2], r[3], r[4] if str(r[4]).lstrip("-").isdigit() else 0)
        self.assertEqual(out, [py(*x) for x in self.CASOS])

    def test_precios_del_prompt(self):
        self.assertEqual([n["precio"] for n in NIVELES], [300, 500, 800])            # $300 ≤100, $500 ≤250, $800 >250
        self.assertEqual(estimar(100)["precio"], 300)
        self.assertEqual(estimar(250)["precio"], 500)
        self.assertEqual(estimar(251)["precio"], 800)
        self.assertEqual(estimar(50, evidencias=True)["precio"], 800)                # «o con evidencias»
        self.assertTrue(all(400 <= p["precio"] <= 900 for p in PLANES))             # plan mensual $400–900

    def test_plazos_48_72(self):
        self.assertEqual(estimar(100)["horas"], 48)
        self.assertEqual(estimar(250)["horas"], 72)
        self.assertEqual(estimar(500)["horas"], 120)
        self.assertEqual(estimar(100, politicas="ninguna")["horas"], 96)
        self.assertEqual(estimar(80, urgente=True)["horas"], 24)
        self.assertFalse(estimar(150, urgente=True)["urgente"])

    def test_plan(self):
        self.assertFalse(estimar(100, por_mes=1)["plan_conviene"])                   # 300 < 400: mejor suelto
        self.assertTrue(estimar(200, por_mes=1, trust=True)["plan_conviene"])        # 500 + 200 > 400
        self.assertEqual(estimar(300, por_mes=1)["plan"], "pro")                     # > 250 preguntas: solo Pro
        self.assertIsNone(estimar(100, por_mes=4)["plan"])                           # más de 3 al mes: a medida


class PaginaYPP12(unittest.TestCase):
    def test_cifras_iguales_a_pp12(self):
        m = json.loads((ROOT / "datos" / "pp12-muestra.json").read_text(encoding="utf-8"))
        if not PP12.exists():
            self.skipTest("pp12 no está al lado")
        r = json.loads(PP12.read_text(encoding="utf-8"))
        for k in ("cobertura_pct", "propuestas_con_cita_correcta_pct", "a_revision_humana_pct"):
            self.assertEqual(m["cifras"][k], r["total_200"][k], k)
        self.assertEqual(m["cifras"]["yes_sin_evidencia"], len(r["yes_sin_evidencia_total"]))
        props = {p["id"]: p for p in json.loads((PP12.parent.parent / "salida" / "propuestas-sq.json").read_text(encoding="utf-8"))}
        for f in m["filas"]:
            self.assertEqual((f["respuesta"], f["citas"]), (props[f["id"]]["respuesta"], props[f["id"]]["citas"]), f["id"])

    def test_pagina_generada(self):
        es = ROOT / "site" / "es" / "cuestionarios-seguridad" / "index.html"
        if not es.exists():
            self.skipTest("falta build_site")
        t = es.read_text(encoding="utf-8")
        self.assertIn("86,6 %", t)
        self.assertNotIn("style=", t)
        self.assertNotRegex(t, r"<script>(?!\s*$)")

    def test_politicas_son_borradores(self):
        pols = sorted((ROOT / "negocio" / "politicas").glob("*.md"))
        self.assertEqual(len(pols), 8)
        for p in pols:
            t = p.read_text(encoding="utf-8")
            self.assertIn("DRAFT TEMPLATE", t, p.name)
            self.assertIn("Not in effect until", t, p.name)


class Textos(unittest.TestCase):
    def archivos(self):
        for base in ("negocio", "web", "scripts", "servicio", "datos"):
            for p in (ROOT / base).rglob("*"):
                if p.suffix in (".md", ".csv", ".py", ".js", ".html", ".css", ".json"):
                    yield p
        yield from (ROOT / x for x in ("README.md", "README.en.md", "AGENTS.md", "DECISIONES.md", "PENDIENTES.md") if (ROOT / x).exists())

    def test_sin_palabras_prohibidas(self):
        malos = [(p.name, m.group(0)) for p in self.archivos() for m in PROHIBIDAS.finditer(p.read_text(encoding="utf-8"))]
        self.assertFalse(malos, malos)

    def test_sin_correos_privados(self):
        for p in self.archivos():
            t = p.read_text(encoding="utf-8").lower()
            for x in PRIVADOS:
                self.assertNotIn(x, t, p.name)


if __name__ == "__main__":
    unittest.main()
