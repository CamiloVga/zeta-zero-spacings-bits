"""Calcula ceros de zeta certificados con Arb, por lotes, y los guarda en CSV (índice, parte imaginaria, radio).
Retoma donde quedó. Uso: python 01_ceros.py <n_inicial> <cuantos> <archivo.csv>"""

import sys
import time
from pathlib import Path

import flint

inicio, total, salida = int(sys.argv[1]), int(sys.argv[2]), Path(sys.argv[3])
LOTE = 2000
hecho = sum(1 for _ in salida.open()) if salida.exists() else 0
with salida.open("a") as f:
    while hecho < total:
        k = min(LOTE, total - hecho)
        t = time.time()
        for i, z in enumerate(flint.acb.zeta_zeros(inicio + hecho, k)):
            f.write(f"{inicio + hecho + i},{z.imag.mid().str(20, radius=False)},{float(z.imag.rad()):.3e}\n")
        f.flush()
        hecho += k
        print(f"{salida.name}: {hecho}/{total} ({k / (time.time() - t):.0f}/s)", flush=True)
