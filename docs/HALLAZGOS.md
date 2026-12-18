# Hallazgos: ceros de zeta frente a matrices aleatorias (z1) — estado a 2026-12-18

Todas las cifras salen de `paper/materiales/cifras.json`, generado por `scripts/05_materiales.py`. Ninguna usa la
partición de prueba, que sigue cerrada: todo es **entrenamiento o validación, exploratorio**.

- Plan de análisis: PLAN_ANALISIS.md, versión 3 fijada en el commit 1ac1aa1. Hay enmiendas: la v4 fue rechazada y
  la v5 quedó en borrador. Las revisiones están en REVISION_1…5.
- Datos: FICHA_DATOS.md (ceros calculados con Arb) y matrices CUE generadas por `scripts/cue_modal.py`.

## H1. Se calcularon 2 millones de ceros certificados, con despliegue correcto

- **Cifra**: 2.000.000 de ceros desde n = 10^5, es decir 1.999.999 separaciones. Separación desplegada media
  1,0000001. Ningún par de bolas Arb dudoso. log t entre 11,22 y 13,98.
- **Unidad**: separaciones desplegadas (separación media 1 por construcción).
- **Método**: `flint.acb.zeta_zeros` (python-flint 0.9, Arb) y despliegue s_n = θ(γ_{n+1})/π − θ(γ_n)/π, con θ
  calculada en Arb a 128 bits. Descriptivo.
- **Script**: `scripts/01_ceros.py`, `scripts/02_desplegar.py`; cifras en `cifras.json` → `ceros`.
- **Test**: pendiente.
- **Reserva**: las alturas son bajas (t ≈ 7·10^4 a 1,2·10^6), muy por debajo de las de Odlyzko ~~(10^22)~~
  (ceros cerca del 10^22-ésimo cero, Odlyzko 2001). *Corregido 2026-12-18: 10^22 es el **índice** del cero, no su altura
  (verificación de ANCLAJES v1 §4).* Solo se calculó el bloque A; los bloques B y C de FICHA_DATOS.md (alturas hasta
  ~3·10^9) no se calcularon.

## H2. En validación, el historial predice mucho mejor en zeta que en CUE

- **Cifra**: ganancia del historial G = H(sin historial) − H(con historial).
  - Transformer: 2,19 bits por separación en zeta frente a 0,156 en CUE.
  - AR(64) lineal: 0,62 frente a ~~0,15~~ 0,1455. *Corregido 2026-12-18: PLAN_ANALISIS.md lo da como 0,145; el valor en
    `cifras.json` → `piloto_resumen.cue.G_lineal` es 0,1455 (ANCLAJES v1 §4).*
  - Mejor configuración: tasa 1e-3 con 4 capas en zeta, y 2 capas en CUE.
- **Unidad**: bits por separación, en escala de cuantiles condicionada a la altura (densidad de mezcla de 8
  logísticas).
- **Método**: piloto del plan v3, solo validación.
  - Zeta: bloque A en tramos de 20.000 intercalados E,E,E,V,P, con purga de 512.
  - CUE: 1.250 matrices Haar de N = 2048, 80 % interior, partidas 60/20/20 por matriz.
  - 10.000 pasos y 2 semillas; rejilla de 2 tasas × 2 profundidades; GPU T4 en Modal.
  - Exploratorio.
- **Script**: `scripts/modelo.py`, `scripts/zeta_modal.py::piloto`, `scripts/04_potencia.py`; cifras en
  `cifras.json` → `piloto_resumen` y `piloto_configuraciones`.
- **Test**: pendiente.
- **Reserva**: cuatro límites (ver lista).
  - Es validación y no prueba.
  - El transformer de zeta seguía mejorando con más capacidad (~~1,37 a 2,21~~ 1,40 a 2,19 bits según la
    configuración), así que G_ζ es una cota inferior de lo que un modelo mayor extraería. *Corregido 2026-12-18: el rango
    en `cifras.json` → `piloto_configuraciones` es 1,3964 a 2,1887 (`paper/v1/scripts/recalculo.py`).*
  - La DE entre semillas viene de solo 2 semillas.
  - CUE con N = 2048 es una referencia asintótica, no el tamaño efectivo a esta altura (N_eff ≈ 2–5).
  - Que zeta supere a CUE era esperable por teoría (fórmula explícita; Berry 1985). No es un descubrimiento.

## H3. El espectro de las separaciones tiene picos en las frecuencias de los primos

- **Cifra**: dos tramos de entrenamiento con los picos donde predice la fórmula.
  - Tramo de entrenamiento con log(t/2π) ≈ 9,47: los seis picos más fuertes están en 0,0732, 0,116, 0,170,
    0,2054, 0,2532 y 0,2709 ciclos por cero. Coinciden a ≤ 0,001 con log p / log(t/2π) para p = 2, 3, 5, 7, 11
    y 13. Potencia sobre la mediana: 322, 330, 269, 220, 161 y 132.
  - Hay picos de potencias de primo en 4, 8 y 9 (94, 40 y 69 veces la mediana).
  - Tramo con log(t/2π) ≈ 12,11: ~~los picos se desplazan a 0,0573 (p = 2), 0,0907, 0,1329, 0,1607, 0,1981 y
    0,2119, como predice la fórmula. El sexto más fuerte (0,234) corresponde a p = 17.~~ los picos se desplazan a
    las frecuencias que predice la fórmula para la nueva altura. Los seis más fuertes están en 0,0907, 0,133,
    0,1607, 0,1981, 0,2119 y 0,234 (p = 3, 5, 7, 11, 13 y 17). p = 2 (0,0573) es un pico claro, 3.473 veces la
    mediana, pero no está entre los seis más fuertes.
    *Corregido 2026-12-18: la redacción anterior sugería que p = 2 estaba entre los seis más fuertes de este tramo
    (`cifras.json` → `espectro.tramo_95.seis_picos_mas_fuertes`; ANCLAJES v1 §4).*
- **Unidad**: ciclos por índice de cero; potencia del periodograma (ventana de Hann) dividida por su mediana.
- **Método**: periodograma de ~~20.000 separaciones de entrenamiento por tramo~~ separaciones de entrenamiento:
  20.000 en el tramo 0 y 19.488 en el tramo 95. Exploratorio.
  *Corregido 2026-12-18: el tramo 95 tiene 19.488 separaciones (`cifras.json` → `espectro.tramo_95.n`;
  verificación Codex de la v2 del paper).*
- **Script**: `scripts/05_materiales.py`; cifras en `cifras.json` → `espectro`; figura `figuras/espectro.pdf`.
- **Test**: pendiente.
- **Reserva**: Odlyzko (1987) ya documentó estos picos. Aquí se reproducen como diagnóstico y para explicar H2.

## H4. Lecciones de método: el pre-registro con revisión cruzada de modelos cambió el diseño

- **Cifra**: el piloto sintético descartó el estimador ingenuo.
  - Cinco revisiones de modelos de dos familias: Codex gpt-6.3-astra, Claude Sonnet 5.5 y Codex gpt-6.2-sol.
  - Del plan v1 al v3 se corrigieron dos fallos críticos (estimando mal definido; deriva con la altura que
    inflaba G_ζ) y varios graves.
  - El piloto mostró un efecto ~2.000 veces mayor que el umbral de 0,001 bits del plan.
  - Las dos revisiones de la v4 la rechazaron por tautológica: «queda estructura más allá de los primos ≤ 1000»
    está garantizado por la fórmula explícita.
- **Unidad**: conteo de revisiones y de problemas; cociente efecto/umbral (2,03 / 0,001).
- **Método**: registro documental (`REVISION_1…5`, historial git). Descriptivo.
- **Script**: no aplica; fuentes en `REVISION_*.md` y `PLAN_ANALISIS.md`.
- **Test**: no aplica.
- **Reserva**: es un solo caso; no mide la eficacia general de la revisión con modelos.

## H5. Segundo caso: los nulos sintéticos adversariales detectaron un estimador sesgado antes de tocar datos reales

- **Cifra**: datos de preferencias PRISM (1.396 personas, 21 modelos), con puntajes sintéticos sobre el diseño
  real. Los puntajes reales no se abrieron.
  - El estimador ingenuo de «química persona-modelo» rechazó el 10,5 % de las veces bajo la nula adversarial,
    cuando el máximo exigido era 5 %. El placebo falló el 15,5 %.
    *Aclarado 2026-12-18: el «estimador ingenuo» de `cifras.json` ya es la versión corregida tras el primer fallo
    (intercepto sobre la calidad al cuadrado; Q4/PLAN_ANALISIS.md, Desviaciones 1-2), y el contraste es z > 1,96
    unilateral (α nominal 2,5 %) frente al máximo exigido de 5 % (ANCLAJES v1 §4).*
  - Corregido el placebo: 1 %.
  - El sesgo bajo la nula crece con la intensidad de los confusores: θ medio 0,005, 0,011 y 0,066 a fuerza 0,5,
    1 y 2.
  - Con el umbral calibrado (0,11), la potencia es ~~«~0 % para química del 5–10 %»~~ 0 % y 0,5 % para química del
    5 % y 10 % con confusores de fuerza 1, y 22,5 % y 44 % con fuerza 2; 77–95 % para química del 20 %.
    *Corregido 2026-12-18: «~0 %» solo valía con fuerza 1 (`cifras.json` → `quimica_calibracion_200.potencia`). El caso
    PRISM salió del paper de zeta en la v2; queda para el trabajo aparte «Can existing LLM preference data detect
    human–AI chemistry?».*
  - Decisión: no abrir los datos reales.
- **Unidad**: proporción de 200 réplicas sintéticas; θ en fracción de la varianza residual.
- **Método**: plan pre-registrado `prereg-q4-v3`; `ideas/2026-12_quimica/q4-preferencias/scripts/`.
  Exploratorio y de método.
- **Script**: `piloto_sintetico.py`, `piloto_calibracion.py`; cifras en `cifras.json` → `quimica_*`.
- **Test**: pendiente.
- **Reserva**: los confusores simulados los eligieron los autores; otra familia de confusores daría otro umbral.

## H6. Costo

- **Cifra**: US$7,55 de GPU para el piloto, más ~US$1 de CPU para las matrices (créditos de Modal). Cálculo de
  ceros y análisis en una VM ARM de 2 núcleos. US$0 en APIs de modelos (planes de suscripción).
- **Unidad**: US$.
- **Método**: `modal billing summary`. Descriptivo.
- **Script**: no aplica.
- **Test**: no aplica.
- **Reserva**: no incluye el costo de las suscripciones.
