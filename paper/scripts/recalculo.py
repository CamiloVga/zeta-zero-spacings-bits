"""Recálculos derivados de paper/materiales/cifras.json (no toca datos ni la partición de prueba).
Versión 3: mismos cálculos que la v2; solo el caso zeta (el caso PRISM salió del paper).
Uso: python3 recalculo.py  (desde paper/v3/scripts/)."""
import json
import math
from pathlib import Path

c = json.loads((Path(__file__).resolve().parents[2] / "materiales" / "cifras.json").read_text())

# 1. Alturas del bloque A y tamaño efectivo de Bogomolny et al. (2006): N_eff = log(t/2π)/sqrt(12 Λ), Λ ≈ 1,57315.
lt0, lt1 = c["ceros"]["logt_min"], c["ceros"]["logt_max"]
t0, t1 = math.exp(lt0), math.exp(lt1)
L0, L1 = lt0 - math.log(2 * math.pi), lt1 - math.log(2 * math.pi)
lam = 1.57315
print(f"t: {t0:,.0f} a {t1:,.0f}")
print(f"log(t/2pi): {L0:.3f} a {L1:.3f}")
print(f"N_eff: {L0 / math.sqrt(12 * lam):.2f} a {L1 / math.sqrt(12 * lam):.2f}")

# 2. Frecuencias predichas log p / log(t/2π) en los dos tramos del espectro (comparación con cifras.json).
for tramo in ("tramo_0", "tramo_95"):
    e = c["espectro"][tramo]
    L = e["log_t_sobre_2pi"]
    peor = 0.0
    for q, v in e["picos"].items():
        pred = math.log(int(q)) / L
        peor = max(peor, abs(v["observada"] - v["predicha"]))
        print(f"{tramo} q={q:>2}: log q/L = {pred:.4f}  predicha(json) = {v['predicha']}  observada = {v['observada']}"
              f"  potencia/mediana = {v['potencia_sobre_mediana']}")
    print(f"{tramo}: máx |observada - predicha| = {peor:.4f}")
    # 2b. ¿Qué q de la tabla caen entre los seis picos más fuertes? (corrección de ANCLAJES v1 §4 sobre p = 2)
    seis = e["seis_picos_mas_fuertes"]
    dentro = [q for q, v in e["picos"].items() if any(abs(v["observada"] - f) <= 0.0005 for f in seis)]
    fuera = [f for f in seis if not any(abs(v["observada"] - f) <= 0.0005 for v in e["picos"].values())]
    print(f"{tramo}: seis más fuertes = {seis}; q de la tabla entre ellos = {dentro}; picos fuera de la tabla = {fuera}")
    if fuera:
        for f in fuera:
            print(f"{tramo}: pico {f} frente a log 17 / L = {math.log(17) / L:.4f}")

# 3. Diferencia zeta - CUE en validación y cociente frente al umbral del plan v3 (0,001 bits).
z, u = c["piloto_resumen"]["zeta"], c["piloto_resumen"]["cue"]
d = z["G_transformer"] - u["G_transformer"]
print(f"D_val = {z['G_transformer']} - {u['G_transformer']} = {d:.4f} bits; cociente con 0,001 = {d / 0.001:,.0f}")
print(f"AR(64): zeta {z['G_lineal']}, CUE {u['G_lineal']}; diferencia lineal = {z['G_lineal'] - u['G_lineal']:.4f} bits")
tz = [x["bits_media"] for x in c["piloto_configuraciones"] if x["proceso"] == "zeta" and x["modelo"] == "transformer"]
tu = [x["bits_media"] for x in c["piloto_configuraciones"] if x["proceso"] == "cue" and x["modelo"] == "transformer"]
print(f"Transformer zeta, rango sobre la rejilla: {min(tz):.4f} a {max(tz):.4f}")
print(f"Transformer CUE, rango sobre la rejilla: {min(tu):.4f} a {max(tu):.4f} (amplitud {max(tu) - min(tu):.4f})")
