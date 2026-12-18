# Arbitraje de la v4 (D4 / H4)

Hay dos fallos graves: H4 es casi tautológica y D4 no aísla lo que dice aislar. Detrás vienen otros cinco problemas, de gravedad media a leve.

## Graves

**1. H4 (D4 > 0) es prácticamente segura de antemano.**
- Con X = 1000 solo se cubre log p ≤ 6,9. La ventana espectral relevante llega hasta log(t/2π), que va de ~9,5 en el piloto a ~12 con 2 M de ceros (t ~ 10⁶).
- El plan dice «alturas hasta ~3·10⁹», pero 2 M de ceros llegan a t ≈ 10⁶. Hay que aclarar cuál es la cifra correcta.
- Los primos entre 10³ y t/2π aportan varianza a S(t): Σ1/p crece como log log. Con t/2π ≈ 10⁵, los primos > 1000 son ~20 % de la varianza de S(t).
- El resultado «sigue habiendo estructura más allá de los primos ≤ 1000» está garantizado por la fórmula explícita. Es la misma trivialidad que la v4 le reprocha a H1.
- **Arreglo:** la pregunta tiene sentido solo si X cubre la ventana, es decir, log X/log(t/2π) cercano a 1 (primos hasta ~t/2π, con un esquema no neuronal para los grandes). Si no, hay que declarar que H4 es una verificación de consistencia y no un hallazgo.

**2. D4 no aísla «estructura más allá de los primos». Mide la ineficiencia del estimador.**
- Una red de 1 M de parámetros, con 15 k pasos y ~2400 insumos sen/cos, no sabe evaluar la fórmula explícita. Parte de la «ganancia del historial» es que el historial le da otra vía para estimar localmente la fase. Eso es redundancia mal explotada, no estructura nueva. B(X) también queda subestimada.
- **Arreglo, control positivo basado en primos:** generar un sustituto cuya única estructura sean los primos ≤ X. Por ejemplo, resolver N_X(t) = n − ½ con la fórmula explícita suavizada y truncada, más ruido CUE, o un proceso CUE con modulación inyectada. Pasarlo por el mismo pipeline, con las mismas semillas y pasos.
  - En él, D4 debe dar ≈ 0 por construcción.
  - Lo que dé en el sustituto es el sesgo del estimador, y hay que restarlo o reportarlo.
- **Arreglo, cota independiente de la red:** comparar contra un predictor de la fórmula explícita sin redes (Berry–Keating, con suavizado en p).

**3. La comparación con CUE queda confundida por la altura finita, y ese efecto es aritmético.**
- N_eff = log(t/2π)/√(12Λ) ≈ 2 a 5 en el rango usado (Bogomolny et al. 2006). Esas correcciones provienen de los propios primos (Hardy–Littlewood). «Repulsión universal» frente a «primos» no es una partición limpia, y D4 > 0 puede ser solo la corrección de altura finita.
- CUE no tiene los insumos de primos ni la deriva. El brazo de CUE con insumos de primos (vi) es solo «sin historial», así que falta CUE-con-insumos × {con, sin historial}.
- **Arreglo:**
  - Añadir esa configuración, con insumos placebo coherentes y un mapa de «altura equivalente» definido explícitamente. Hoy (vi) está mal especificado: no queda claro qué es log p·γ para un autovalor de CUE.
  - Añadir una referencia más justa que el CUE asintótico: un proceso con la correlación de dos puntos de Bogomolny–Keating a la altura de cada tramo, o al menos reportar D4 por tramos de altura.

## Importantes

**4. Insumos de primos: riesgos concretos.**
- **Fuga por desfase de índice.** Las fases deben evaluarse en γ_n, y el objetivo debe ser γ_{n+1} − γ_n. Si hay un off-by-one, la fase en γ_{n+1} contiene el objetivo exactamente. Exige una prueba unitaria: perturbar γ_{n+1} y comprobar que las entradas no cambian.
- **Precisión.** La reducción módulo 2π de k·γ·log p debe hacerse en Arb o mpmath antes de pasar a float. A γ ~ 10⁶ y log p ~ 7, la fase es ~10⁷ rad, y float32 la destruiría. Reportar también el radio de Arb de cada γ: debe ser ≪ 1/(k·log p).
- **Peso.** 1/(k p^{k/2}) es el peso de S(t). La densidad de ceros lleva log p/p^{k/2}. La red puede reponderar, pero el inicio es subóptimo para p grandes.
- **Corte.** El corte duro en X da Gibbs. Usar una ventana suave.
- **Potencias de primo.** Con k·log p hasta 6,9, p = 2 genera k hasta 9. Verificar que los picos en 4, 8 y 9 estén también en el espectro (solo se comprobaron p primos).

**5. Placebo débil.**
- Frecuencias log q con q compuesto no son nulas. Producen términos de segundo orden (S(t)² contiene combinaciones de log p₁ + log p₂), y la red puede reconstruirlos multiplicando fases.
- El criterio «placebo < la mitad de la ganancia con primos» es laxo. Un placebo con 49 % del efecto pasa.
- **Arreglo:** añadir dos placebos.
  - Mismas frecuencias de primos con fases evaluadas en una secuencia desplazada (por ejemplo, +10⁴ ceros o tramo permutado). Esto preserva la marginal y la capacidad.
  - Frecuencias continuas aleatorias, uniformes en log entre log 2 y log X.
  
  Criterio: B_placebo ≈ 0 dentro de 0,05, y B_primos − B_placebo > 0.

**6. Potencia, umbral y varianza.**
- La DE entre semillas (0,025) sale de 2 semillas, que son 1 grado de libertad. Su IC es de ~0,45× a ~30×.
- Las semillas pasan de 5 a 3, así que t tiene 2 g.l. (crítico unilateral 4,3). El MDE de 0,05 asume ~5 semillas y quantil normal; con 3 semillas y t(2) es bastante mayor.
- La DE de zeta es ~400 veces la de CUE (0,025 frente a 6·10⁻⁵). Eso apunta a inestabilidad o subentrenamiento. Con 2400 insumos nuevos será peor, y no se midió con primos.
- El TOST con margen ±0,05 casi no tiene potencia. Con t(2) necesita EE ≲ 0,017 para ~50 % de potencia, y el piloto da 0,015 con 5 semillas y más con 3. Casi seguro será «inconcluso».
- Además, 0,05 se fijó como lo detectable, no como lo relevante, y después de ver los datos.
- **Arreglo:** repetir el piloto de potencia con la configuración v4 (primos incluidos), ≥ 5 semillas y 15 k pasos. Pre-registrar la potencia del TOST. Justificar 0,05 con un criterio externo, por ejemplo una fracción de B(X).

**7. Hiperparámetros desiguales.** El mejor CUE del piloto fue 2 capas (`0.001|2`); la v4 fija 4 capas para todos. Eso subestima G_CUE y sesga D4 hacia arriba.
- **Arreglo:** elegir por validación dentro de cada proceso, como en la v3. Medir también la convergencia: 15 k pasos pueden no bastar con los insumos de primos.

## Leves

- **Control (vi).** La regla «IC excluye 0 con valor > 0,05» ignora B_CUE negativo grande (sobreajuste por insumos inútiles). Hacerla bilateral.
- **Selección de X.** X ∈ {13, 100, 1000} y la elección de 1000 como confirmatorio salen del piloto. Es defendible, pero hay que registrar por qué 1000 y no otro valor.
- **H1.** Dejar de presentarla como pregunta abierta. El plan ya lo reconoce, pero la v4 trata a D4 como si su signo no estuviera decidido.
- **Aliasing.** Con una muestra por cero, solo hay frecuencias < ½ ciclo/índice, es decir p < √(t/2π). Los primos mayores se pliegan sobre las bajas frecuencias en el historial. Eso es justo lo que el historial puede dar «de más», y conviene decirlo en la interpretación.

## Literatura

La búsqueda fue corta y las citas «de memoria» van sin verificar.

- **Redes neuronales y ceros:**
  - [arXiv:2312.01507](https://arxiv.org/abs/2312.01507) usa un modelo de mezcla que predice el siguiente cero a partir de los previos y afirma preservar la correlación de pares. Es el antecedente más cercano a la tarea y debería estar en NOVEDAD.md. Lo vi solo en el resumen del buscador.
  - Kampe y Vysogorets (REU 2018) regresan ceros con redes y SVM.
  - Un artículo de MDPI usa un VAE sobre separaciones.
  - No encontré transformers que midan ganancia del historial frente a CUE.
- **Altura finita:** [Bogomolny, Bohigas, Leboeuf, Monastra 2006](https://arxiv.org/abs/math/0602270) dan N_eff = log(E/2π)/√(12Λ) con Λ ≈ 1,573. [Forrester y Mays 2015](https://arxiv.org/abs/1506.06531v3) dan la corrección analítica y la contrastan con los datos de Odlyzko.
- **Teoría de los primos (no verificada en esta sesión):**
  - Berry 1985 (rigidez espectral semiclásica).
  - Bogomolny–Keating 1996 (más allá de la aproximación diagonal, con Hardy–Littlewood).
  - Berry–Keating 1999 (SIAM Review).
  - Odlyzko 1987 (espaciamientos de ceros de zeta).
  
  Todos predicen que los primos modulan los ceros, así que el piloto reproduce lo conocido.

**¿Se puede fijar? Sí, con rediseño.** Hay que sustituir H4 por una pregunta no trivial (X escalado a la ventana espectral, o curva D4(X) frente a una cota de fórmula explícita) y añadir un sustituto «solo primos ≤ X» como control positivo. También hay que ampliar el CUE con insumos coherentes, mejorar el placebo, hacer una prueba anti-fuga del índice y repetir el piloto de potencia con primos y ≥ 5 semillas. Sin esto, D4 > 0 casi seguro saldrá y no significará lo que el plan afirma.

Sources:
- [arXiv:2312.01507](https://arxiv.org/abs/2312.01507)
- [Bogomolny et al., arXiv:math/0602270](https://arxiv.org/abs/math/0602270)
- [Forrester–Mays, arXiv:1506.06531](https://arxiv.org/abs/1506.06531v3)
- [Kampe–Vysogorets (REU 2018)](https://vadim.sdsu.edu/reu/2018-2.pdf)
- [MDPI, VAE sobre separaciones](https://www.mdpi.com/2227-7390/13/17/2824)
