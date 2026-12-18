# Plan de análisis: ¿los ceros de zeta guardan más información que una matriz aleatoria?

- Fecha de registro: 2026-12-18, versión 3 tras las revisiones de Codex (gpt-6.3-astra) y Claude Sonnet 5.5 (el hash es el del commit que la añade)
- Novedad revisada en: NOVEDAD.md (en esta carpeta) y ../esceptico-1.md
- Ficha de datos: FICHA_DATOS.md

## Preguntas
Principal: ¿cuánta información (bits por separación) aporta el historial de separaciones previas para predecir la
siguiente separación entre ceros de zeta, por encima de lo que aporta en el proceso universal de matrices aleatorias
(CUE asintótico)? Cada proceso se compara contra su propia marginal.
Secundarias: (1) ¿esa ganancia cambia con la altura? (exploratorio); (2) ¿cuánto de ella reproduce un predictor
lineal (autocorrelación) frente al transformer (estructura no lineal)?

## Hipótesis
H1 (confirmatoria): la ganancia del historial en zeta es mayor que en CUE: D = G_ζ − G_CUE > 0.
H2 (confirmatoria): D sigue siendo positiva cuando la ganancia se mide sobre el predictor autorregresivo lineal (es
decir, hay estructura no lineal), D_nl = (G_ζ − G_ζ^lin) − (G_CUE − G_CUE^lin) > 0.
Interpretación fijada de antemano: Odlyzko ya documentó correlaciones de largo alcance ligadas a los primos y la
altura finita produce correcciones conocidas. Un D > 0 se reporta como «predictibilidad adicional frente al límite
universal, cuantificada en bits», no como estructura nueva. Exploratorio: relación de D con la altura.

## Unidad de observación y unidad de análisis
- Unidad de observación (qué es una fila): un cero γ_n calculado con Arb (punto medio y radio).
- Unidad de análisis (sobre qué se estima): la separación desplegada s_n, predicha a partir de las 64 anteriores.
- Regla de agregación de filas a unidades: dos ceros consecutivos forman una separación; sin otras agregaciones.
- Unidad en que se reportan las cifras: bits por separación (entropía cruzada media en base 2).

## Estimandos
G_X = H_X(referencia sin historial) − H_X(modelo con historial): ganancia predictiva del historial en el proceso X,
en bits por separación, en datos de prueba del mismo proceso. La referencia sin historial es el mismo modelo con el
historial enmascarado pero con la altura (log t) como entrada, de modo que la deriva de la marginal con la altura no
cuente como ganancia del historial. Todo en escala de cuantiles con una CDF condicionada a la altura, estimada solo en
entrenamiento.
Principal: D = G_ζ − G_CUE. Secundario: D_nl (sobre el predictor lineal, que también recibe la altura). ΔH de
transferencia (modelo CUE evaluado en zeta) solo descriptivo.

## Especificaciones principales
- Datos zeta: separaciones desplegadas con θ de Riemann-Siegel (rama continua, diferencia calculada en Arb antes de
  pasar a float64). Si dos bolas se solapan, se recalcula con más precisión; nunca se unen secuencias a través de un hueco.
- Datos CUE: matrices Haar independientes de N = 2048 (QR de una matriz gaussiana compleja con la corrección de fase
  de Mezzadri); solo ventanas interiores (descartando 10 % en cada borde), sin
  cruzar matrices; matrices completas reservadas para prueba.
- Partición: el bloque A se corta en tramos de 20.000 separaciones asignados de forma intercalada y fija (60 %
  entrenamiento, 20 % validación, 20 % prueba; patrón E,E,E,V,P repetido), así las tres particiones cubren las mismas
  alturas. Purga de 512 separaciones en cada frontera (mayor que cualquier contexto + 1); ventanas construidas
  después de dividir. CUE con el mismo número de separaciones únicas, ventanas, solapamiento y pasos.
- Modelo: transformer pequeño (~1 M parámetros, contexto 64) que predice la densidad de la siguiente separación en
  escala de cuantiles: mezcla de 8 logísticas truncada a [0,1] (densidad continua), con log t como entrada extra.
  Rejilla fija e idéntica para zeta y CUE: tasa de aprendizaje {3e-4, 1e-3} × capas {2, 4}, ancho 128; se elige por
  validación dentro de cada proceso. Script `scripts/03_entrenar.py`.
- Predictor lineal: autorregresivo de orden 64 con residuo por mezcla, mismo esquema.
- Controles negativos: (i) CUE contra CUE independiente (D ≈ 0); (ii) zeta permutado dentro de tramos de 10.000
  separaciones (G ≈ 0, reportado también con la CDF de entrenamiento para mostrar cualquier sesgo por deriva);
  (iii) cadena CUE con deriva: ventanas de matrices con N creciente ordenadas como una sola serie, con su altura
  equivalente como entrada (D ≈ 0 frente a CUE estacionario), remuestreada por bloques contiguos igual que zeta;
  (iv) sustitutos IAAFT de zeta (preservan marginal y autocorrelación): la ventaja del transformer sobre el lineal
  debe dar ≈ 0.
- Control positivo: CUE con dependencia inyectada de tamaño conocido (perturbación autorregresiva débil calibrada a
  0,001, 0,003 y 0,01 bits). El procedimiento debe recuperar cada valor dentro de su IC; si no, no se interpreta un nulo.
- Piloto de potencia (antes de abrir la prueba): con entrenamiento y validación únicamente, estimar la varianza de
  largo plazo de cada G y la varianza entre semillas, y simular la potencia de H1 (D = 0,001), de H2 (D_nl = 0,001) y del TOST. Si no
  alcanza el 80 %, se calculan más ceros hasta alcanzarla antes de evaluar en prueba. El tamaño final se anota en
  «Desviaciones del plan» antes de abrir la prueba.

## Inferencia y agrupamiento
D es una diferencia de dos estimaciones independientes (zeta y CUE no están pareados). Cada G se estima con
bootstrap propio: por bloques contiguos en zeta (1.000 separaciones; sensibilidad con 250, 4.000 y 16.000) y por
matrices completas en CUE; 2.000 réplicas. Cinco semillas por modelo, reentrenando en cada una; la pérdida de prueba
se promedia entre semillas y el IC final suma la varianza bootstrap y la varianza entre semillas (t con 4 g.l. para esa
parte). Contraste unilateral para H1 y H2 con Bonferroni (α = 0,025 cada una). Equivalencia: TOST con margen ±0,001
bits y α = 0,05; si el piloto muestra que no tiene potencia, se declara de antemano que un no-rechazo será «inconcluso».
Umbral de 0,001 bits: mínimo efecto de interés, del orden de 1/1000 de la ganancia del historial esperada en CUE.

## Pruebas de robustez (decididas antes de ver resultados)
Solo informativas: la conclusión sale de la especificación principal. R1 contexto 16 y 256. R2 histograma de 64 y
256 casillas con suavizado en vez de la mezcla. R3 CUE con N = 512 y 8192. R4 GUE por la construcción tridiagonal de
Dumitriu-Edelman. R5 quitar el primer 10 % del bloque A. R6 doble de pasos para todos los modelos. R7 sin log t como
entrada (para ver cuánto pesa la deriva).

## Qué resultado cambiaría la conclusión
- H1 se acepta si el contraste unilateral rechaza D ≤ 0 (α = 0,025) y el control CUE-contra-CUE no rechaza.
- Si TOST concluye |D| < 0,001 bits: el historial no aporta más que en el límite universal a esta resolución. Se
  publicaría igual como nota corta con datos y código.
- Si no se rechaza ni se concluye equivalencia: resultado inconcluso; se reporta así, sin recalcular umbrales.
- Si H1 se acepta y H2 no: no hay evidencia de estructura no lineal; la ventaja es compatible con autocorrelación,
  sin poder descartar diferencias de eficiencia entre los dos predictores.
- Si cualquier control negativo (i)-(iv) rechaza, o el control positivo no recupera sus valores: el procedimiento
  está sesgado o es insensible y no se interpreta H1 ni H2.

## Límites conocidos
El CUE de N = 2048 es una referencia asintótica: a estas alturas el tamaño efectivo de Bogomolny et al. es ~2-5 y no
existe una forma justificada de generar secuencias largas con él, así que parte de D puede deberse a correcciones de
altura finita ya conocidas. Las alturas (hasta ~3·10^9) están muy por debajo de las de Odlyzko (10^22). Un modelo
pequeño puede no captar correlaciones largas: un nulo no prueba ausencia de estructura. B y C solo sirven para
transferencia descriptiva salvo que se entrenen modelos locales con igual presupuesto (exploratorio). Nada de esto
dice algo sobre la verdad de la hipótesis de Riemann.

## Enmienda v4 (2026-12-18) — NO FIJADA, sustituida por la v5 tras REVISION_4 y REVISION_5

Motivo: el piloto (validación) mostró G_ζ ≈ 2,19 bits frente a G_CUE ≈ 0,156, y el espectro de un tramo de
entrenamiento tiene sus picos en log p / log(t/2π) para p = 2…13. H1 y H2 de la v3 se mantienen y se reportan, pero
H1 confirma algo conocido (fórmula explícita; Berry 1985, Odlyzko). La pregunta principal pasa a ser:

**P4:** una vez que el modelo conoce las fases de los primos hasta X, ¿el historial de separaciones aporta más
información que en el proceso universal (CUE)?

Insumos de primos: para el cero actual γ_n, sen y cos de k·γ_n·log p para cada potencia de primo p^k ≤ X, con peso
inicial 1/(k·p^{k/2}) como en la fórmula explícita (el modelo puede reponderarlos). Fases calculadas con Arb a
partir de los ceros certificados. X ∈ {13, 100, 1000}; confirmatorio X = 1000.

Estimandos:
- G_ζ|X = H(transformer con primos ≤ X e historial enmascarado) − H(transformer con primos ≤ X e historial).
- **D4 = G_ζ|1000 − G_CUE** (principal). En CUE no hay primos: G_CUE es la ganancia del historial de la v3.
- Secundarios: curva D4(X) para X = 13, 100, 1000; bits que explican los primos, B(X) = H(sin historial ni primos)
  − H(primos ≤ X sin historial); y la proporción de la ganancia total de la v3 que explican los primos.

Hipótesis:
- **H4 (confirmatoria):** D4 > 0, es decir, queda estructura en el historial más allá de los primos ≤ 1000 y de la
  repulsión universal.
- Predicción teórica, registrada para contrastar: D4(X) decrece con X, porque los primos mayores que X siguen
  modulando los ceros. Si D4(1000) > 0, se reporta como compatible con primos > 1000 o con estructura no
  explicada, sin poder separarlas.

Controles:
- (v) frecuencias placebo: mismo número de insumos con frecuencias log q, con q tomados al azar entre enteros
  compuestos no potencia de primo, en zeta. La ganancia B debe ser mucho menor que con primos.
- (vi) en CUE, los mismos insumos de primos (fases con la «altura» equivalente) no deben aportar: B_CUE ≈ 0.
- Se mantienen los controles (i)-(iv) y el positivo de la v3.

Exploratorio: sonda lineal del estado oculto del transformer sin primos contra sen y cos de γ_n·log p, para ver
si la red representó internamente los primos pequeños.

Presupuesto y diseño de entrenamiento, fijados con el piloto:
- Hiperparámetros fijos, los mejores de validación: tasa 1e-3, 4 capas, ancho 128, contexto 64.
- 15.000 pasos y 3 semillas por configuración.
- Configuraciones: zeta v3 (con y sin historial), zeta primos X∈{13, 100, 1000} × {con y sin historial},
  zeta placebo × {con y sin historial}, CUE (con y sin historial) y CUE con insumos de primos sin historial.
  Son 13 configuraciones y 39 entrenamientos, unos US$12 en Modal T4.

Inferencia:
- Igual que la v3: bootstrap por bloques en zeta y por matrices en CUE, más la varianza entre semillas.
- Con la varianza entre semillas medida en el piloto (DE ≈ 0,025 bits en zeta), el efecto mínimo detectable con
  80 % de potencia es ≈ 0,05 bits. **El umbral de interés de la v4 es 0,05 bits** (sustituye a 0,001, que solo
  se alcanzaría con muchas más semillas).
- H4 unilateral con α = 0,025.
- Equivalencia (TOST, margen ±0,05, α = 0,05) para declarar que no queda estructura más allá de los primos ≤ 1000.

Reglas de decisión:
1. Si (v) o (vi) fallan, es decir si la ganancia con placebo es ≥ la mitad de la ganancia con primos, o si B_CUE
   tiene un IC que excluye 0 con un valor > 0,05: no se interpreta P4.
2. Si H4 rechaza: queda estructura más allá de los primos ≤ 1000. Se reporta D4(X) y si decrece con X.
3. Si TOST concluye: los primos ≤ 1000 más la repulsión universal explican lo que la red extrae del historial,
   dentro de 0,05 bits.
4. En otro caso: inconcluso.

## Enmienda v5 — BORRADOR NO FIJADO (proyecto en pausa el 2026-12-18 por decisión del usuario; se guarda como ángulos para retomar)

Qué se sabe y qué no (fuentes en REVISION_4/5): Odlyzko (1987) ya vio los picos de los primos en el espectro de las
separaciones; hay predicciones de ceros con redes (arXiv 2312.01507, Shanker 2012/2024) y la teoría de primos
pequeños más matrices aleatorias (Bogomolny–Keating). Contribución que se defiende: **una curva, en bits y fuera de
muestra, de cuánto de la siguiente separación se puede predecir a medida que se añade información aritmética, y
cuánto queda después de la fórmula explícita**. No se afirma estructura nueva salvo que la regla de decisión lo
permita.

### Predictores (todos con salida = densidad de la siguiente separación en escala de cuantiles; bits por separación)
- P0 marginal condicionada a la altura (0 bits por definición).
- P1 transformer solo con historial (v3).
- **P2(X) fórmula explícita, sin redes.** Con pesos suavizados w(p^k) = (1 − k·log p / log X) para p^k ≤ X
  (núcleo de Riesz, fijado de antemano):
  S_X(t) = −(1/π) Σ w(p^k) · sen(k·t·log p) / (k·p^{k/2}).
  Posición desplegada predicha del siguiente cero: resolver θ(t)/π + 1 + S_X(t) = n + 1/2 para t > γ_n por bisección.
  La separación predicha μ_n se mide en la misma escala que el objetivo. La densidad es una logística centrada en μ_n
  con escala ajustada en entrenamiento.
  - X ∈ {10, 10², 10³, 10⁴, 10⁵}. 10⁵ ≈ t/2π en el bloque A, así que cubre la ventana espectral.
  - Solo usa γ_n. Las fases se calculan en float64: a γ ~ 10⁶ el error de fase es ~10⁻⁹ rad, muy por debajo de
    1/(k·log p). Se verifica contra Arb en 1.000 ceros.
- **P3(X) transformer con historial más la salida de P2(X)** (μ_n y la fase de los 6 primos menores como insumos):
  - es la ganancia del historial después de la fórmula explícita;
  - se le da la predicción ya calculada, no miles de senos, para no medir la ineficiencia de la red.

### Sustituto «solo primos ≤ X» (control simétrico)
- Puntos CUE desplegados u_n (N = 2048, ventanas interiores) se mapean a alturas t_n con N_X(t_n) = u_n, usando el
  mismo rango de t que el bloque A.
- En el sustituto, toda la aritmética está en P2(X) y lo demás es CUE.
- Corre el mismo pipeline, con las mismas semillas, rejilla y pasos.

### Estimandos e hipótesis
- R_ζ(X) = H(P2(X)) − H(P3(X)) en zeta; R_s(X) igual en el sustituto.
- **D5(X) = R_ζ(X) − R_s(X)**: ganancia del historial más allá de la fórmula explícita y de la repulsión de CUE,
  descontando el sesgo del estimador.
- **H5 (confirmatoria):** D5(10⁵) > 0.
- Secundarios, descriptivos con IC:
  - la curva B(X) = H(P0) − H(P2(X));
  - la fracción A(X)/G_ζ = (H(P1) − H(P3(X)))/G_ζ.
- La monotonía en X es solo exploratoria.
- H1-H4 de las versiones anteriores pasan a descriptivos (H1 se sabe positiva).

### Diseño de entrenamiento
- Rejilla idéntica por proceso, elegida por validación dentro de cada proceso: tasa {3e-4, 1e-3} × capas {2, 4}.
- 15.000 pasos y 5 semillas.
- Configuraciones finales: P1 en zeta, sustituto y CUE; P3(10²) y P3(10⁵) en zeta y sustituto. Son 7
  configuraciones, más la selección de rejilla con 1 semilla.
- Costo estimado ~US$20 en Modal, a repartir entre los créditos de diciembre y enero.

### Prueba de fuga
Prueba automática: perturbar γ_{n+1} no cambia ningún insumo de la ventana n.

### Prueba extrapolativa (secundaria)
Bloque B (2·10⁵ ceros desde n = 10⁸, calculados con Arb). Modelos entrenados en A y evaluados en B, con P2
recalculado en B.

### Inferencia
- Bootstrap por bloques de 1.000 separaciones remuestreados dentro de cada tramo, sin concatenar tramos
  discontinuos; en CUE y en el sustituto, por matriz.
- Más la varianza entre semillas, con t de 4 g.l.
- H5 unilateral con α = 0,025.
- Margen de equivalencia δ = máx(0,02 bits; efecto mínimo detectable del piloto v5). Se anota antes de abrir la
  prueba; superioridad y equivalencia se reportan por separado.

### Piloto v5 (solo validación)
Se repite con P2 y P3, 5 semillas, antes de abrir la prueba. Varianzas, potencia y δ se anotan aquí.

### Regla de decisión
1. Se interpreta solo si:
   - la prueba de fuga pasa;
   - en el sustituto, B_s(10⁵) recupera la aritmética, es decir, P2 en el sustituto gana al menos el 90 % de lo
     que gana en zeta respecto de P0;
   - el control CUE contra CUE de la v3 da ≈ 0.
2. H5 rechaza: hay predictibilidad en el historial que ni la fórmula explícita con potencias de primo hasta 10⁵ ni
   la repulsión universal explican. Se reporta como compatible con primos > 10⁵ (alias), correcciones de altura
   finita o estructura no explicada, sin distinguirlas.
3. TOST concluye: la fórmula explícita más CUE explican, dentro de δ, lo que la red extrae del historial.
4. Si no: inconcluso.

### Exploratorio E: interpretación por programación genética
Todo se ajusta y se compara en validación; la prueba se usa una sola vez al final.
- **E1 regresión simbólica (PySR, CPU, gratis):** buscar una fórmula cerrada para el residuo de P2(10³) en función
  de las fases sen/cos(γ_n·log p) y de las últimas 8 separaciones. Pregunta: ¿recupera los pesos 1/√p o log p/√p?
- **E2 evolución de programas (OpenEvolve, código abierto del enfoque AlphaEvolve):**
  - Gemini Flash-Lite por Vertex como mutador; tope de US$1 por corrida dentro del presupuesto de GCP.
  - Evoluciona una función Python que predice la densidad de s_n; la aptitud son los bits en validación.
  - El mejor programa se evalúa una vez en prueba y se lee para interpretarlo.
  - AlphaEvolve de Google solo si hay acceso.
- **E3 sondas lineales** del estado oculto de P1 contra sen/cos(γ_n·log p): ¿la red representó internamente los
  primos pequeños?
- Espectro: verificar también los picos de las potencias 4, 8 y 9, ya vistos en entrenamiento: 93×, 40× y 69×
  sobre la mediana.

## Desviaciones del plan
Ninguna al registrar.

2026-12-18, piloto en validación (la partición de prueba sigue cerrada): G_ζ ≈ 2,19 bits frente a G_CUE ≈ 0,156 bits
(lineal: 0,62 frente a 0,145); detalle en `PILOTO.txt`. El efecto es ~2.000 veces el umbral de 0,001 bits, así que la
potencia de H1 no es una restricción. Comprobación con un tramo de entrenamiento (20.000 separaciones, log(t/2π) ≈
9,47): los seis picos más fuertes del espectro de las separaciones coinciden a 4 decimales con log p / log(t/2π) para
p = 2, 3, 5, 7, 11, 13 (fórmula explícita: los primos modulan los ceros). Interpretación prevista: H1 confirmaría
algo ya conocido en teoría; la pregunta interesante pasa a ser cuánto aprende el modelo más allá de los primos
pequeños. Cualquier pregunta nueva se registra aquí antes de abrir la prueba.
