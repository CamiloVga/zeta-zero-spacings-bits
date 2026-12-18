"""Cifras y figuras del paper (solo entrenamiento y validación; la prueba no se abre).
Uso: python 05_materiales.py <bloqueA.npz> <piloto.npz> <calibracion_h1.json> <piloto_h1.json> <salida_dir>"""

import json
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

bloque, piloto, calib, pil_q, out = sys.argv[1:6]
out = Path(out)
(out / "figuras").mkdir(parents=True, exist_ok=True)
AZUL, NARANJA, GRIS, TXT, TXT2 = "#257de0", "#f47230", "#9c9c9c", "#191919", "#666666"
plt.rcParams.update({"font.size": 9, "axes.edgecolor": GRIS, "axes.labelcolor": TXT, "xtick.color": TXT2,
                     "ytick.color": TXT2, "axes.spines.top": False, "axes.spines.right": False})
res = {}

# --- Espectro de dos tramos de ENTRENAMIENTO (patrón EEEVP, tramos de 20.000; k % 5 ∈ {0,1,2} es entrenamiento)
d = np.load(bloque)
s, lt = d["s"], d["logt"]
res["ceros"] = {"separaciones": len(s), "media": float(s.mean()), "logt_min": float(lt.min()), "logt_max": float(lt.max())}
PRIMOS = [2, 3, 5, 7, 11, 13]
POTENCIAS = [4, 8, 9]
fig, ejes = plt.subplots(2, 1, figsize=(6.5, 4.6), sharex=True)
res["espectro"] = {}
for eje, k in zip(ejes, (0, 95), strict=True):
    a, b = k * 20000 + (512 if k == 95 else 0), (k + 1) * 20000
    x, L = s[a:b] - s[a:b].mean(), float(np.mean(lt[a:b] - np.log(2 * np.pi)))
    P = np.abs(np.fft.rfft(x * np.hanning(len(x)))) ** 2
    f = np.fft.rfftfreq(len(x))
    fondo = float(np.median(P))
    picos = {}
    for p in PRIMOS + POTENCIAS:
        v = (np.log(p) / L) % 1
        v = min(v, 1 - v)
        j = np.argmin(abs(f - v))
        w = slice(max(j - 20, 0), j + 20)
        jj = w.start + int(np.argmax(P[w]))
        picos[p] = {"predicha": round(float(v), 4), "observada": round(float(f[jj]), 4), "potencia_sobre_mediana": round(float(P[jj] / fondo), 1)}
    orden = np.argsort(P)[::-1]
    top = []
    for i in orden:
        if all(abs(f[i] - t) > 0.004 for t in top):
            top.append(float(f[i]))
        if len(top) == 6:
            break
    res["espectro"][f"tramo_{k}"] = {"log_t_sobre_2pi": round(L, 3), "n": int(b - a), "picos": picos,
                                      "seis_picos_mas_fuertes": sorted(round(t, 4) for t in top)}
    eje.plot(f, P / fondo, color=AZUL, lw=0.6)
    for p in PRIMOS:
        eje.axvline(picos[p]["predicha"], color=GRIS, ls="--", lw=0.8, zorder=0)
        eje.text(picos[p]["predicha"], 1.02, f"p={p}", transform=eje.get_xaxis_transform(), ha="center", fontsize=7, color=TXT2)
    eje.set_yscale("log")
    eje.set_ylabel("power / median")
    eje.set_title(f"training segment, log(t/2π) ≈ {L:.2f}", fontsize=8, color=TXT2, loc="left", pad=12)
ejes[-1].set_xlim(0, 0.35)
ejes[-1].set_xlabel("frequency (cycles per zero)")
fig.tight_layout()
fig.savefig(out / "figuras" / "espectro.pdf")
fig.savefig(out / "figuras" / "espectro.png", dpi=160)
plt.close(fig)

# --- Piloto (solo validación)
p = np.load(piloto)
cfg = {}
for k in p.files:
    if "grupo" in k:
        continue
    proc, tipo, sem, lr, capas = k.split("|")
    cfg.setdefault((proc, tipo, lr, capas), []).append(float(p[k].mean()))
tabla = [{"proceso": a, "modelo": b, "lr": c, "capas": e, "bits_media": round(np.mean(v), 4), "bits_de_semillas": round(float(np.std(v, ddof=1)), 4) if len(v) > 1 else None, "semillas": len(v)} for (a, b, c, e), v in sorted(cfg.items())]
res["piloto_configuraciones"] = tabla


def mejor(proc, tipo):
    return max((r for r in tabla if r["proceso"] == proc and r["modelo"] == tipo), key=lambda r: r["bits_media"])


resumen = {}
for proc in ("zeta", "cue"):
    base = mejor(proc, "sin_historial")["bits_media"]
    resumen[proc] = {"G_transformer": round(mejor(proc, "transformer")["bits_media"] - base, 4),
                     "G_lineal": round(mejor(proc, "lineal")["bits_media"] - base, 4),
                     "mejor_config_transformer": f'lr={mejor(proc, "transformer")["lr"]}, capas={mejor(proc, "transformer")["capas"]}'}
res["piloto_resumen"] = resumen
fig, eje = plt.subplots(figsize=(4.6, 2.8))
xs = np.arange(2)
for i, (proc, col, nom) in enumerate((("zeta", AZUL, "zeta zeros"), ("cue", NARANJA, "CUE (N=2048)"))):
    v = [resumen[proc]["G_lineal"], resumen[proc]["G_transformer"]]
    eje.bar(xs + (i - 0.5) * 0.36, v, 0.34, color=col, label=nom)
    for x, y in zip(xs + (i - 0.5) * 0.36, v, strict=True):
        eje.text(x, y + 0.03, f"{y:.2f}", ha="center", fontsize=8, color=TXT)
eje.set_xticks(xs, ["linear AR(64)", "transformer"])
eje.set_ylabel("history gain (bits / spacing)")
eje.legend(frameon=False, fontsize=8)
fig.tight_layout()
fig.savefig(out / "figuras" / "piloto.pdf")
fig.savefig(out / "figuras" / "piloto.png", dpi=160)
plt.close(fig)

# --- Química: piloto sintético y calibración (datos inventados sobre el diseño real de PRISM)
res["quimica_piloto_ingenuo_200"] = json.load(open(pil_q))  # noqa: SIM115
res["quimica_calibracion_200"] = json.load(open(calib))  # noqa: SIM115
json.dump(res, open(out / "cifras.json", "w"), indent=1, ensure_ascii=False)  # noqa: SIM115
print(json.dumps({k: res[k] for k in ("ceros", "piloto_resumen")}, indent=1))
for k, v in res["espectro"].items():
    print(k, v["log_t_sobre_2pi"], "seis picos:", v["seis_picos_mas_fuertes"], {q: (r["predicha"], r["potencia_sobre_mediana"]) for q, r in v["picos"].items()})
