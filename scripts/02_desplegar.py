"""Separaciones desplegadas s_n = θ(γ_{n+1})/π − θ(γ_n)/π con θ de Riemann-Siegel calculada en Arb.
Comprueba que las bolas no se solapan. Uso: python 02_desplegar.py <ceros.csv> <salida.npz>"""

import sys

import flint
import numpy as np

flint.ctx.prec = 128
idx, s, logt, peor = [], [], [], 0.0
previo = None
with open(sys.argv[1]) as fh:
    lineas = fh.read().splitlines()
for linea in lineas:
    n, g, r = linea.strip().split(",")
    t = flint.arb(g)
    th = flint.arb(t).rs_theta() if hasattr(flint.arb, "rs_theta") else None
    if th is None:
        # θ(t) = Im log Γ(1/4 + it/2) − t log(π)/2, rama continua por lgamma compleja de Arb
        th = (flint.acb(0.25, t / 2).lgamma()).imag - t * flint.arb.pi().log() / 2
    x = th / flint.arb.pi()
    if previo is not None:
        n0, x0, g0, r0 = previo
        assert int(n) == n0 + 1, f"índices no consecutivos en {n}"
        if flint.arb(g) - g0 < 2 * (float(r) + r0):
            peor += 1
        s.append(float((x - x0).mid()))
        logt.append(float(g0.log().mid()))
        idx.append(n0)
    previo = (int(n), x, flint.arb(g), float(r))
s = np.array(s)
np.savez_compressed(sys.argv[2], idx=np.array(idx), s=s, logt=np.array(logt))
print(f"{len(s)} separaciones · media {s.mean():.6f} · mín {s.min():.4f} · máx {s.max():.4f} · bolas dudosas {peor}")
