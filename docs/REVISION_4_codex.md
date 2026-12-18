**Dictamen: revisión mayor.** La v4 permite medir predictibilidad residual, pero su interpretación aritmética excede lo que identifica el experimento.

## Fallos por gravedad

1. **Crítico — D4 no aísla estructura más allá de los primos** (`PLAN_ANALISIS.md:104-122,151-153`). Las fases exactas de 2 y 3 juntas ya identifican unívocamente la altura, por la irracionalidad de \(\log 2/\log 3\). La red tiene capacidad limitada para aprovecharlas. El historial puede ayudarle a reconstruir información de los mismos primos. Además, la información condicional no necesariamente decrece al añadir variables.
   
   **Arreglo:** definir D4 como ventaja predictiva residual bajo arquitectura y presupuesto fijados. Medir también \(A(X)=G_\zeta-G_{\zeta|X}\). La fracción atribuible operacionalmente sería \(A(X)/G_\zeta\), no \(B(X)/G_\zeta\). Dejar la monotonía como exploratoria.

2. **Crítico — Nulo CUE asimétrico** (`:90-95,112-113,127,136-138`). Zeta recibe 386 componentes de fases y altura variable. CUE recibe altura constante (`scripts/modelo.py:24-32`). Falta CUE con primos **e historial**. La CDF por deciles tampoco elimina la deriva de las dependencias. En A, calculo \(N_{\rm eff}\approx2,16–2,80\) según [Bogomolny et al.](https://arxiv.org/abs/math/0602270). Esa aproximación para estadísticas de espaciamientos no justifica generar historiales de 64 con matrices tan pequeñas.

   **Arreglo:** igualar entradas, arquitectura y distribución de alturas mediante alturas artificiales independientes en CUE. Comparar \(G_{\zeta|X}-G_{\mathrm{CUE}|X}\), estratificar por altura y añadir un nulo sintético con modulación conocida de primos pequeños. Mantener CUE 2048 como referencia universal.

3. **Alto — Fórmula explícita e interpretación de X** (`:107-109`). El peso propuesto corresponde al **conteo** oscilatorio. Para la densidad, la expresión formal es
   \[
   d_{\rm osc}(t)=-\frac1\pi\sum_{p,k\ge1}
   \frac{\log p}{p^{k/2}}\cos(kt\log p).
   \]
   Requiere suavizado para su interpretación rigurosa. Además, \(p^k\le X\) omite potencias superiores de primos pequeños. Véase [Bogomolny–Keating, ecuaciones 20–25](https://arxiv.org/pdf/1307.6012).

   **Arreglo:** distinguir ambos pesos, fijar el suavizado y llamar al corte «potencias de primo hasta X». Añadir una referencia analítica que integre la densidad sobre separaciones candidatas. En A, la suma principal de [Riemann–Siegel](https://dlmf.nist.gov/25.10) llega aproximadamente a 109–434. X=1000 ya contiene los factores primos de todos esos términos.

4. **Alto — Placebos contaminados** (`:124-128,149-150`). Un compuesto como 6 contiene exactamente la suma de las fases de 2 y 3. Las frecuencias compuestas pueden ser informativas. El umbral del 50 % carece de calibración. Tampoco basta que el IC de \(B_{\rm CUE}\) incluya cero.

   **Arreglo:** múltiples realizaciones de frecuencias no aritméticas emparejadas en frecuencia y peso, más desfases aleatorios independientes por primo y bloque, conservando sus armónicos. Exigir equivalencia del control CUE y calibrar el procedimiento completo sobre datos sintéticos.

5. **Alto — Potencia sin demostrar** (`:133-146`, `PILOTO.txt:1-5`). Recalculando con tres semillas y las varianzas de v3 obtengo EE=0,01769 y efecto detectable=0,04957 bajo aproximación normal. El TOST alcanza apenas 76,2 % incluso si D4=0. Solo hay dos semillas piloto, ninguna con primos. El cálculo ignora además la incertidumbre de estimar esa varianza (`scripts/04_potencia.py:46-52`).

   **Arreglo:** piloto específico de D4, semillas emparejadas, simulación del contraste y TOST definitivos. Justificar científicamente 0,05 bits, que representa el 32 % de la ganancia CUE. Resolver la posible aceptación simultánea de superioridad y equivalencia. Si H1, H2 y H4 siguen siendo confirmatorias, corregir multiplicidad.

6. **Alto — Fugas y precisión** (`scripts/02_desplegar.py:16-30`, `scripts/modelo.py:54-66`). El índice actual es correcto. Para predecir \(s_n\), usar exclusivamente \(\gamma_n\). Incluir \(\gamma_{n+1}\) filtraría el objetivo. Tampoco deben suministrarse fases históricas al modelo enmascarado, pues sus diferencias codifican separaciones. El despliegue descarta los radios certificados y solo cuenta solapamientos.

   **Arreglo:** reconstruir las bolas Arb, recalcular solapamientos, evaluar seno y coseno antes de convertir a flotante y verificar alineación mediante pruebas automáticas. Añadir una prueba cronológica extrapolativa. La partición intercalada actual mide interpolación.

7. **Medio — Protocolo incompleto** (`:128,134-138`). Los 39 entrenamientos excluyen los controles heredados y los lineales. CUE ganó con dos capas en el piloto. Además, el bootstrap concatena tramos discontinuos (`scripts/04_potencia.py:33`). Corregir presupuesto, especificar todas las configuraciones y remuestrear dentro de tramos.

## Novedad

- [Odlyzko, 1987](https://www-users.cse.umn.edu/~odlyzko/doc/arch/zeta.zero.spacing.pdf), figuras 13–15, ya encontró los picos espectrales de primos y sus potencias en las separaciones.
- [Shanker, 2012](https://camo.ici.ro/journal/vol14/v14c24.pdf) utilizó redes neuronales para predecir ceros. [Chen et al., 2021](https://doi.org/10.1016/j.rinp.2021.104449) predijeron series de separaciones. [Shanker, 2024](https://doi.org/10.36227/techrxiv.171822467.73136863/v3) aplicó transformers a conteos en intervalos de Gram.
- [Bogomolny–Keating, 2013](https://arxiv.org/abs/1307.6012) ya combinaron primos pequeños y universalidad matricial para derivar correlaciones.

La novedad defendible sería **cuantificar en bits la predictibilidad residual fuera de muestra al incorporar progresivamente información aritmética**. No encontré un antecedente exactamente equivalente.

Revisé el plan, piloto y scripts, contrasté las fuentes y recalculé la potencia. No reproduje los entrenamientos ni abrí la prueba. Sin cambios en archivos.

**¿Se puede fijar? No todavía. Fijaría una v5 tras corregir el estimando, simetrizar CUE y completar el piloto específico de D4.**
