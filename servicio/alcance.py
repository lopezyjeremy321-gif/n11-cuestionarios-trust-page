"""Fuente única de N11: precios, plazos, planes mensuales y el estimador de alcance. La página incrusta estos datos y
web/alcance.js repite estimar() (los tests comparan las dos con node).

Precios por cuestionario y rango del plan mensual: del prompt N11 [inferencia del estudio]. Extras (paquete de políticas,
montaje de trust page, urgencia) y el corte exacto de los planes: propuesta mía [inferencia]. Jeremy debe aprobarlos.
"""
from __future__ import annotations

NIVELES = [  # (máximo de preguntas, precio US$, horas de entrega)
    {"id": "hasta100", "max": 100, "precio": 300, "horas": 48},
    {"id": "hasta250", "max": 250, "precio": 500, "horas": 72},
    {"id": "mas250", "max": None, "precio": 800, "horas": 72},
]
PRECIO_CON_EVIDENCIAS = 800          # «$800 (> 250 o con evidencias)»: si hay que reunir y adjuntar evidencias
HORAS_EXTRA_GRANDE = 48              # > 400 preguntas: +48 h
POLITICAS = {"ninguna": 300, "algunas": 150, "completas": 0}   # adaptar el paquete inicial de políticas (borradores a adoptar)
HORAS_POLITICAS = {"ninguna": 48, "algunas": 24, "completas": 0}
TRUST_PAGE = 200                     # montaje de la trust page (pago único; incluida en los planes)
URGENCIA = 0.25                      # entrega en 24 h para ≤ 100 preguntas: +25 %
PLANES = [  # plan mensual: biblioteca de respuestas, trust page mantenida y hasta N cuestionarios
    {"id": "base", "precio": 400, "cuestionarios": 1, "max_preguntas": 250},
    {"id": "pro", "precio": 900, "cuestionarios": 3, "max_preguntas": None},
]


def estimar(preguntas: int = 100, evidencias: bool = False, politicas: str = "completas", trust: bool = False,
            urgente: bool = False, por_mes: int = 1) -> dict:
    """Precio y plazo de un cuestionario suelto y, si conviene, el plan mensual. Misma lógica que web/alcance.js."""
    q = max(1, min(2000, int(preguntas or 1)))
    pol = politicas if politicas in POLITICAS else "completas"
    m = max(0, min(10, int(por_mes or 0)))
    nivel = next(n for n in NIVELES if n["max"] is None or q <= n["max"])
    base = PRECIO_CON_EVIDENCIAS if evidencias else nivel["precio"]
    horas = nivel["horas"] + (HORAS_EXTRA_GRANDE if q > 400 else 0) + HORAS_POLITICAS[pol]
    urgente_ok = bool(urgente) and q <= 100 and pol == "completas" and not evidencias
    if urgente_ok:
        base = round(base * (1 + URGENCIA))
        horas = 24
    extras = POLITICAS[pol] + (TRUST_PAGE if trust else 0)
    total = base + extras
    # Plan: el más barato que cubre el volumen mensual y el tamaño; conviene si cuesta menos que pagar sueltos ese mes.
    plan = None
    for p in PLANES:
        if m >= 1 and m <= p["cuestionarios"] and (p["max_preguntas"] is None or q <= p["max_preguntas"]):
            plan = p
            break
    suelto_mes = base * m
    conviene = plan is not None and plan["precio"] < suelto_mes + (TRUST_PAGE if trust else 0)
    return {"nivel": "evidencias" if evidencias else nivel["id"], "precio": base, "extras": extras, "total": total, "horas": horas,
            "urgente": urgente_ok, "plan": plan["id"] if plan else None, "plan_precio": plan["precio"] if plan else 0,
            "suelto_mes": suelto_mes, "plan_conviene": conviene}
