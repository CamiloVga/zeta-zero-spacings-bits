"""Piloto de potencia en GPU (requiere método de pago en Modal). Las matrices CUE están en cue_modal.py."""

import modal

app = modal.App("zeta-piloto")

# ---------------- Piloto de potencia (solo entrenamiento y validación) ----------------
img_gpu = modal.Image.debian_slim().pip_install("numpy==2.3.5", "torch==2.9.1").add_local_python_source("modelo")


@app.function(image=img_gpu, gpu="T4", timeout=3 * 3600)
def piloto_uno(proceso: str, datos: bytes, tipo: str, semilla: int, pasos: int, lr: float, capas: int, ctx: int):
    import io

    import modelo as m
    import numpy as np

    d = np.load(io.BytesIO(datos))
    sg = m.segmentos_zeta(d["s"], d["logt"]) if proceso == "zeta" else m.segmentos_cue(d["filas"])
    cu = m.Cuantiles(sg["E"])
    lt = np.concatenate([x[1] for x in sg["E"]])
    mu, sd = lt.mean(), (lt.std() or 1.0)
    ent = m.ventanas(sg["E"], cu, ctx, mu, sd)
    val = m.ventanas(sg["V"], cu, ctx, mu, sd)  # la partición de prueba nunca se construye aquí
    lp, grupo = m.entrenar_y_evaluar(tipo, ent, val, ctx, pasos, lr, capas, semilla, disp="cuda")
    return proceso, tipo, semilla, lr, capas, lp.astype(np.float32), grupo


@app.local_entrypoint()
def piloto(zeta: str, cue: str, salida: str = "piloto.npz", pasos: int = 10000, semillas: int = 2, contexto: int = 64):
    import io

    import numpy as np

    def empacar(**kw):
        b = io.BytesIO()
        np.savez(b, **kw)
        return b.getvalue()

    dz = np.load(zeta)
    bz = empacar(s=dz["s"], logt=dz["logt"])
    bc = empacar(filas=np.load(cue))
    tareas = []
    for proceso, b in (("zeta", bz), ("cue", bc)):
        for semilla in range(semillas):
            for lr in (3e-4, 1e-3):
                for capas in (2, 4):
                    tareas.append((proceso, b, "transformer", semilla, pasos, lr, capas, contexto))
                    tareas.append((proceso, b, "sin_historial", semilla, pasos, lr, capas, contexto))
            tareas.append((proceso, b, "lineal", semilla, pasos, 1e-3, 1, contexto))
    res = {}
    for proceso, tipo, semilla, lr, capas, lp, grupo in piloto_uno.starmap(tareas):
        res[f"{proceso}|{tipo}|{semilla}|{lr}|{capas}"] = lp
        res[f"{proceso}|grupo"] = grupo
    np.savez_compressed(salida, **res)
    print(f"{salida}: {len(tareas)} entrenamientos")


@app.local_entrypoint()
def humo(zeta: str, pasos: int = 300):
    """Un solo entrenamiento corto en GPU para medir tiempo por paso (solo validación)."""
    import io
    import time

    import numpy as np

    dz = np.load(zeta)
    b = io.BytesIO()
    np.savez(b, s=dz["s"], logt=dz["logt"])
    t = time.time()
    r = piloto_uno.remote("zeta", b.getvalue(), "transformer", 0, pasos, 1e-3, 4, 64)
    print(
        f"humo GPU: {pasos} pasos en {time.time() - t:.0f}s (incluye arranque) · bits/sep validación {r[5].mean():.4f}"
    )
