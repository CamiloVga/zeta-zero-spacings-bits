"""Cuenta los parámetros entrenables del transformer de scripts/modelo.py (contexto 64, ancho 128) con 2 y 4 capas.
Ancla de «276,632 y 541,592 parámetros» en la v5 del paper (copiado de la v4) (sustituye a «about one million» de la v3).
Requiere torch. Uso: python3 parametros.py  (desde paper/v5/scripts/)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "scripts"))
import modelo

for capas in (2, 4):
    red = modelo.construir("transformer", 64, capas=capas)
    print(f"transformer, {capas} capas: {sum(p.numel() for p in red.parameters()):,} parámetros")
red = modelo.construir("lineal", 64)
print(f"lineal AR(64): {sum(p.numel() for p in red.parameters()):,} parámetros")
