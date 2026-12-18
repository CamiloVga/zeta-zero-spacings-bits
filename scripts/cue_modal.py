"""Cómputo en Modal para el estudio de ceros de zeta frente a CUE.
- cue: matrices CUE de Haar (CPU), en paralelo.
- entrenar: modelos de densidad condicional (GPU T4).
Uso: modal run cue_modal.py::generar_cue --n 2048 --total 1250 --semilla 1 --salida cue_principal.npy"""

import modal

app = modal.App("zeta-cue")
img_cpu = modal.Image.debian_slim().pip_install("numpy==2.3.5")


@app.function(image=img_cpu, cpu=1.0, memory=2048, timeout=3600)
def matrices(n: int, semilla: int, k0: int, k1: int):
    import numpy as np

    borde = n // 10
    filas = []
    for k in range(k0, k1):
        rng = np.random.default_rng([semilla, k])
        z = (rng.standard_normal((n, n)) + 1j * rng.standard_normal((n, n))) / np.sqrt(2)
        q, r = np.linalg.qr(z)
        d = np.diagonal(r)
        q = q * (d / np.abs(d))
        fase = np.sort(np.angle(np.linalg.eigvals(q)))
        filas.append(np.diff(fase[borde : n - borde]) * n / (2 * np.pi))
    return k0, np.array(filas)


@app.local_entrypoint()
def generar_cue(n: int = 2048, total: int = 1250, semilla: int = 1, salida: str = "cue.npy", lote: int = 10):
    import numpy as np

    trozos = dict(matrices.starmap([(n, semilla, k, min(k + lote, total)) for k in range(0, total, lote)]))
    datos = np.vstack([trozos[k] for k in sorted(trozos)])
    np.save(salida, datos)
    print(f"{salida}: {datos.shape[0]} matrices · {datos.size} separaciones · media {datos.mean():.5f}")
