"""Matrices CUE de Haar (QR de gaussiana compleja con corrección de fase de Mezzadri). Guarda las separaciones
desplegadas del 80 % interior de cada matriz, una fila por matriz. Retoma donde quedó.
Uso: python 03_cue.py <N> <num_matrices> <semilla> <salida.npy>"""

import sys
from pathlib import Path

import numpy as np

N, total, semilla, salida = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), Path(sys.argv[4])
borde = N // 10
hechas = np.load(salida) if salida.exists() else np.empty((0, N - 2 * borde - 1))
for k in range(len(hechas), total):
    rng = np.random.default_rng([semilla, k])
    z = (rng.standard_normal((N, N)) + 1j * rng.standard_normal((N, N))) / np.sqrt(2)
    q, r = np.linalg.qr(z)
    d = np.diagonal(r)
    q = q * (d / np.abs(d))
    fase = np.sort(np.angle(np.linalg.eigvals(q)))
    s = np.diff(fase[borde : N - borde]) * N / (2 * np.pi)
    hechas = np.vstack([hechas, s])
    if (k + 1) % 10 == 0 or k + 1 == total:
        np.save(salida.with_suffix(".tmp.npy"), hechas)
        salida.with_suffix(".tmp.npy").replace(salida)
        print(f"{salida.name}: {k + 1}/{total}", flush=True)
