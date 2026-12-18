"""Figura del piloto (validación) para la v5 del paper (copiado de la v4), con etiquetas a 4 decimales tal como en cifras.json
(la figura de la v1 redondeaba AR(64) en CUE a 0,15; el valor es 0,1455). No toca datos ni la partición de prueba.
Uso: python3 figura_piloto.py  (desde paper/v5/scripts/)."""
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

raiz = Path(__file__).resolve().parents[2]
c = json.loads((raiz / "materiales" / "cifras.json").read_text())
z, u = c["piloto_resumen"]["zeta"], c["piloto_resumen"]["cue"]
modelos = ["linear AR(64)", "transformer (best config.)"]
zeta = [z["G_lineal"], z["G_transformer"]]
cue = [u["G_lineal"], u["G_transformer"]]

fig, ax = plt.subplots(figsize=(6.2, 3.6))
x = range(len(modelos))
w = 0.36
b1 = ax.bar([i - w / 2 for i in x], zeta, w, label="zeta zeros", color="#2a6fdb")
b2 = ax.bar([i + w / 2 for i in x], cue, w, label="CUE ($N=2048$)", color="#e8743b")
for barras in (b1, b2):
    for b in barras:
        ax.annotate(f"{b.get_height():.4f}", (b.get_x() + b.get_width() / 2, b.get_height()),
                    ha="center", va="bottom", fontsize=9, xytext=(0, 2), textcoords="offset points")
ax.set_xticks(list(x))
ax.set_xticklabels(modelos)
ax.set_ylabel("history gain (bits / spacing)")
ax.spines[["top", "right"]].set_visible(False)
ax.legend(frameon=False, loc="upper left")
ax.set_ylim(0, 2.45)
fig.tight_layout()
fig.savefig(Path(__file__).resolve().parents[1] / "figuras" / "piloto.pdf")
print("figuras/piloto.pdf escrita")
