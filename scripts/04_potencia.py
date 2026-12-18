"""Analiza el piloto (solo validación): G por proceso, varianza bootstrap por bloques y entre semillas, y potencia
para D = G_ζ − G_CUE = 0,001 bits con una partición de prueba del mismo tamaño que la de validación.
Uso: python 04_potencia.py <piloto.npz>"""

import sys

import numpy as np
from scipy.stats import norm

p = np.load(sys.argv[1])
rng = np.random.default_rng(0)


def mejor(proceso, tipo):
    """Configuración con mayor log2-densidad media en validación (promedio de semillas)."""
    claves = [k for k in p.files if k.startswith(f"{proceso}|{tipo}|")]
    confs = sorted({"|".join(k.split("|")[3:]) for k in claves})
    medias = {c: np.mean([p[k].mean() for k in claves if k.endswith("|" + c)]) for c in confs}
    c = max(medias, key=medias.get)
    return c, [p[k] for k in sorted(claves) if k.endswith("|" + c)]


res = {}
for proc in ("zeta", "cue"):
    grupo = p[f"{proc}|grupo"]
    ct, lt = mejor(proc, "transformer")
    cs, ls = mejor(proc, "sin_historial")
    _, ll = mejor(proc, "lineal")
    dif = [a - b for a, b in zip(lt, ls, strict=True)]
    G_sem = np.array([d.mean() for d in dif])
    dm = np.mean(dif, 0)
    # bloques: zeta por bloques contiguos de 1000 ventanas; CUE por matriz (grupo)
    bloque = np.arange(len(dm)) // 1000 if proc == "zeta" else grupo
    _, inv = np.unique(bloque, return_inverse=True)
    sb, nb = np.bincount(inv, dm), np.bincount(inv)
    bs = [(sb[i].sum() / nb[i].sum()) for i in (rng.integers(0, len(sb), len(sb)) for _ in range(2000))]
    res[proc] = {
        "G": dm.mean(),
        "ee_boot": np.std(bs),
        "de_semillas": G_sem.std(ddof=1),
        "n": len(dm),
        "G_lineal": np.mean([a.mean() for a in ll]) - np.mean([b.mean() for b in ls]),
        "conf": ct,
    }
    print(proc, {k: (round(v, 5) if isinstance(v, float) else v) for k, v in res[proc].items()})
ns = 2  # semillas del piloto; el plan usa 5
for sem in (2, 5):
    var = sum(r["ee_boot"] ** 2 + r["de_semillas"] ** 2 / sem for r in res.values())
    ee = np.sqrt(var)
    pot = 1 - norm.cdf(norm.ppf(0.975) - 0.001 / ee)
    print(
        f"con {sem} semillas: EE(D) {ee:.5f} · potencia para D=0,001 {pot:.0%} · efecto mínimo detectable (80 %) {ee * (norm.ppf(0.975) + norm.ppf(0.8)):.4f} bits"
    )
print("D observado en validación (no es resultado: solo para escalar):", round(res["zeta"]["G"] - res["cue"]["G"], 4))
