# Estado de z1 (pausa, 2026-12-18)

En pausa por decisión del usuario. Nada de la partición de prueba se ha abierto.

## Qué hay
- 2 M de ceros certificados (Arb) desde n = 10^5 en `~/datos/zeta/bloqueA.csv` + separaciones desplegadas
  `bloqueA.npz` (media 1,000000, 0 bolas dudosas); 2 × 1.250 matrices CUE N = 2048; sha256 en `~/datos/zeta/sha256.txt`.
- Piloto en validación (`PILOTO.txt`): ganancia del historial 2,19 bits en zeta frente a 0,156 en CUE.
- Espectro de un tramo de entrenamiento: picos en log p / log(t/2π) para p = 2…13 y potencias 4, 8, 9.
- Plan v3 fijado; v4 rechazada por las revisiones; v5 en borrador (sin revisar) con los ángulos de abajo.
- Gasto: US$7,55 de créditos de Modal.

## Ángulos guardados para retomar
1. Curva en bits de predictibilidad al añadir información aritmética (fórmula explícita sin redes, P2(X)), y
   ganancia residual del historial después de ella, con un sustituto «solo primos ≤ X» como control simétrico (v5).
2. Interpretación por programación genética: PySR sobre el residuo de la fórmula explícita (¿recupera 1/√p?);
   OpenEvolve con Gemini Flash-Lite por Vertex evolucionando un predictor (aptitud = bits en validación).
3. Sondas lineales del transformer contra sen/cos(γ·log p).
4. Prueba extrapolativa en el bloque B (n = 10^8).
5. Nota corta posible: «un transformer redescubre los primos en los ceros», como confirmación de Odlyzko (1987).

## Lecciones
- Probar el piloto antes de afinar la potencia: el efecto era 2.000× el umbral previsto.
- Una pregunta con respuesta asegurada por la teoría (H1, H4) no es un hallazgo: compararla contra la fórmula explícita.
- Las revisiones cruzadas (Codex Astra + Sonnet) encontraron fallos distintos; usar ambas.
