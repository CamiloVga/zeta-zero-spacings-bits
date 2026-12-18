**Veredicto: no fijaría el plan todavía.** Hay dos fallos que invalidan la interpretación principal y tres que comprometen la inferencia.

### Críticos

**1. El estimando no responde a la pregunta.** `PLAN_ANALISIS.md:8-12,29-31`

ΔH mide la penalización por entrenar en otra distribución. Incluso si zeta fuera independiente y CUE tuviera correlaciones, podría ganar el modelo zeta pese a que su historial no aportara información.

**Arreglo.** Estimar en cada proceso, con prueba propia, la ganancia predictiva del historial frente a su marginal:

\[
G_X=H_X(\text{marginal})-H_X(\text{modelo con historial})
\]

Usar \(G_\zeta-G_{\rm CUE}\) como estimando principal. Conservar ΔH como medida secundaria de transferencia. La ganancia estimada depende de la capacidad del modelo.

**2. CUE de 2048 no controla la altura finita.** `PLAN_ANALISIS.md:38-40,51-52,64-67`

[Bogomolny et al.](https://arxiv.org/pdf/math/0602270) derivan, a partir de Bogomolny–Keating, el tamaño efectivo

\[
N_{\rm eff}=\frac{\log(t/2\pi)}{\sqrt{12\Lambda}},\qquad \Lambda\simeq1,57315.
\]

Calculando las alturas aproximadas por Riemann–von Mangoldt para los **índices** de la ficha:

| Bloque | Altura \(t\) | \(N_{\rm eff}\) |
|---|---:|---:|
| A | 74.921–1.183.769 | 2,16–2,80 |
| B | 42.653.550 | 3,62 |
| C | 3.293.531.632 | 4,62 |

CUE 512, 2048 y 8192 son referencias prácticamente asintóticas para la estadística local.

**No existe una construcción justificada de secuencias de 64 separaciones mediante ese tamaño efectivo.** Es una expansión asintótica local, con correcciones adicionales de reescalado. Su precisión para \(N_{\rm eff}\approx2\) tampoco está garantizada. Concatenar matrices pequeñas destruye correlaciones y repetirlas introduce periodicidad y suma fija. Véanse [Forrester–Mays](https://arxiv.org/pdf/1506.06531) y [Bornemann–Forrester–Mays, §4](https://arxiv.org/pdf/1608.04638).

**Arreglo.** Mantener CUE 2048 como referencia asintótica, generar matrices Haar independientes y extraer ventanas interiores sin cruzar matrices. Usar las correcciones teóricas como controles locales. Limitar la conclusión a diferencias frente al límite universal, sin atribuirlas a estructura desconocida.

### Graves

**3. B2 no aísla las correlaciones.** `PLAN_ANALISIS.md:18-19,40,60-61`

Multiplicar una densidad condicional por el cociente de marginales requiere renormalizar para cada historial y tampoco corrige la distribución de las entradas.

**Arreglo.** Transformar ambas series mediante sus respectivas CDF estimadas exclusivamente en entrenamiento, incluyendo entradas y objetivo. Comparar en cuantiles comunes. Añadir tres controles:

- Permutación aleatoria de separaciones dentro de tramos de altura homogénea.
- Predictor autorregresivo lineal y sustitutos que preserven aproximadamente marginal y autocorrelación.
- CUE contra CUE independiente, repitiendo todo el procedimiento para medir falsos positivos.

[Odlyzko, §2 y tabla 6](https://www-users.cse.umn.edu/~odlyzko/doc/arch/zeta.zero.spacing.pdf) ya documentó correlaciones de largo alcance relacionadas con los primos. Detectarlas sería una explicación conocida.

**4. La potencia de 0,001 bits está sin demostrar.** `PLAN_ANALISIS.md:46-48,56-61`

Para detectar una diferencia real de 0,001 frente a cero, con potencia del 80 % y α unilateral de 0,025, se necesita un error estándar ≤0,000357 bits.

| Prueba | Separaciones aprox. | Desviación típica máxima de largo plazo de la diferencia pareada |
|---|---:|---:|
| A/B | 200.000 | 0,160 bits |
| C | 50.000 | 0,080 bits |

Son límites para el ΔH original, sin variabilidad adicional del entrenamiento. Además, exigir que la estimación supere 0,001 proporciona aproximadamente un 50 % de probabilidad de superar ese requisito cuando el efecto verdadero es exactamente 0,001.

**Arreglo.** Piloto exclusivamente en entrenamiento/validación, estimar varianza de largo plazo y entre semillas, simular potencia para el estimando definitivo y ajustar el tamaño de prueba. Comprobar varios tamaños de bloque. Tres semillas son escasas. Registrar contraste unilateral, equivalencia y resultado inconcluso por separado. Coincidir de signo en B **o** C tiene probabilidad del 75 % bajo un nulo de signos independientes y simétricos.

**5. Posibles ventajas triviales y cambio de distribución.** `PLAN_ANALISIS.md:34-43`

- La partición contigua con validación intermedia evita fuga directa entrenamiento-prueba si se construyen las ventanas después de dividir. Purgar 256 separaciones en cada frontera y reiniciar contextos.
- Igualar separaciones únicas, ventanas válidas, solapamiento, pasos y selección de hiperparámetros. Reservar matrices completas para prueba CUE.
- El histograma de 257 categorías mide entropía discreta. Suavizar las casillas vacías, fijar la cola y repetir con varias resoluciones y densidad continua.
- B y C miden transferencia desde A. Para inferir dependencia con la altura hacen falta entrenamientos locales con presupuestos iguales o declarar ese análisis exploratorio.

### Menor

**6. El despliegue es correcto.** `FICHA_DATOS.md:14-19`

La parte suave del conteo es \(1+\theta(t)/\pi\), por lo que la constante desaparece al restar. Usar la rama continua de theta y calcular la diferencia en Arb antes de convertir a `float64`. Si dos intervalos se solapan, aumentar precisión antes de excluirlos y nunca unir secuencias a través del hueco. [Documentación de FLINT](https://flintlib.org/doc/arb_poly/_arb_poly_riemann_siegel_theta_series.html).

Revisé ambos documentos, contrasté la bibliografía y recalculé tamaños efectivos y condiciones de potencia. No modifiqué archivos ni ejecuté entrenamientos. La potencia empírica queda pendiente.

**¿Se puede fijar el plan tras los arreglos? Sí, para medir predictibilidad adicional frente al CUE asintótico, condicionado al piloto de potencia. Para afirmar estructura nueva más allá de las correcciones conocidas, todavía no.**
