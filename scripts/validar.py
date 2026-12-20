#!/usr/bin/env python3
"""Valida los datos de la web antes de publicar.

Uso:  python3 scripts/validar.py
Sale con código 1 y explica el problema si algo no cuadra.
"""
import json
import sys
from datetime import date, datetime
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
ESTADOS = {"abierta", "turistico", "cerrada", "sin_servicio"}
errores = []


def carga(nombre):
    try:
        return json.loads((RAIZ / "data" / nombre).read_text(encoding="utf-8"))
    except Exception as e:  # noqa: BLE001
        errores.append(f"{nombre}: no es JSON válido ({e})")
        return None


est = carga("estaciones.json")
parte = carga("parte.json")
pistas = carga("pistas.json")

if est is not None:
    ids = [s["id"] for s in est]
    if len(ids) != len(set(ids)):
        errores.append("estaciones.json: hay ids repetidos")
    for s in est:
        for campo in ("id", "n", "z", "lat", "lon", "km", "cmin", "cmax", "dkm", "t"):
            if s.get(campo) is None:
                errores.append(f"estaciones.json: {s.get('id')} sin campo {campo}")
        if s.get("cmin") and s.get("cmax") and s["cmin"] >= s["cmax"]:
            errores.append(f"estaciones.json: {s['id']} cota mínima >= máxima")

if parte is not None and est is not None:
    try:
        f = datetime.strptime(parte["fecha"], "%Y-%m-%d").date()
        if f > date.today():
            errores.append(f"parte.json: fecha {f} en el futuro")
    except Exception:  # noqa: BLE001
        errores.append("parte.json: 'fecha' debe ser AAAA-MM-DD")
    try:
        ae = datetime.fromisoformat(parte["actualizado_en"])
        if ae.date() < f:
            errores.append("parte.json: 'actualizado_en' es anterior a la fecha del parte")
    except Exception:  # noqa: BLE001
        errores.append("parte.json: 'actualizado_en' debe ser fecha y hora ISO, p. ej. 2026-12-21T08:40:00+01:00")
    if parte.get("actualizado_por") not in ("claude-code", "manual"):
        errores.append("parte.json: 'actualizado_por' debe ser 'claude-code' o 'manual'")
    pe = parte.get("estaciones", {})
    faltan = set(ids) - set(pe)
    sobran = set(pe) - set(ids)
    if faltan:
        errores.append(f"parte.json: faltan estaciones {sorted(faltan)}")
    if sobran:
        errores.append(f"parte.json: ids que no existen en estaciones.json {sorted(sobran)}")
    km_total = {s["id"]: s["km"] for s in est}
    for i, p in pe.items():
        if p.get("estado") not in ESTADOS:
            errores.append(f"parte.json: {i} estado '{p.get('estado')}' no válido ({', '.join(sorted(ESTADOS))})")
        ko, cm = p.get("km_abiertos"), p.get("espesor_cm")
        if p.get("estado") == "abierta":
            if not isinstance(ko, (int, float)) or ko <= 0:
                errores.append(f"parte.json: {i} abierta pero sin km_abiertos > 0")
            elif i in km_total and ko > km_total[i] * 1.05:
                errores.append(f"parte.json: {i} km_abiertos {ko} > km totales {km_total[i]}")
        elif ko not in (None, 0):
            errores.append(f"parte.json: {i} no está abierta pero tiene km_abiertos={ko}")
        if cm is not None and not (0 <= cm <= 600):
            errores.append(f"parte.json: {i} espesor_cm {cm} fuera de rango")
        if len(p.get("nota", "")) > 90:
            errores.append(f"parte.json: {i} nota demasiado larga (máx. 90 caracteres)")

if pistas is not None and est is not None:
    for r in pistas:
        if r["e"] not in ids:
            errores.append(f"pistas.json: estación '{r['e']}' no existe")
            break
        if not (0 < r["h"] < r["l"]):
            errores.append(f"pistas.json: {r['e']} / {r['n']} desnivel incoherente")

if errores:
    print("ERRORES:")
    for e in errores:
        print(" -", e)
    sys.exit(1)

abiertas = [i for i, p in parte["estaciones"].items() if p["estado"] == "abierta"]
print(f"OK · parte del {parte['fecha']} · {len(abiertas)} abiertas de {len(ids)} · {len(pistas)} pistas")
