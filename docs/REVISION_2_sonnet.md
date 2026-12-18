# Revisión del plan v2 (z1: ceros de zeta frente a CUE)

## Graves

1. **La no estacionariedad de zeta puede inflar G_ζ sin que haya historial útil.**
   - **Qué pasa:** el bloque A recorre alturas de t ≈ 7·10⁴ a 1,2·10⁶, es decir, ln(t/2π) va de 9,3 a 12,2. Las correcciones de altura finita (∝1/ln²t) cambian en torno a un 35 % dentro del bloque. CUE es estacionario por construcción.
   - **Por qué importa:** la CDF y la marginal se estiman en entrenamiento, que es la parte baja del bloque. En prueba, que es la parte alta, la marginal está desajustada. El modelo con historial puede inferir el régimen local desde las 64 entradas y recupera esos bits. G_ζ sube por deriva y no por dependencia entre separaciones, y D > 0 sale casi gratis.
   - **Arreglo:**
     - La referencia de G debe adaptarse localmente, por ejemplo una marginal condicionada a la altura o a una media móvil lejana (>256 separaciones).
     - O bien se reporta G también con CDF reestimada por tramos de prueba.
     - Hay que fijar de antemano el tamaño del tramo, y la deriva debe poder fallar la prueba.
     - El control (ii) de permutación debería reportar G con la CDF de entrenamiento, para que muestre este sesgo.

2. **Faltan un control positivo y un control con la misma estructura de cadena única.**
   - **Qué falta:** el control (i) usa matrices independientes, así que no ejercita ni el bootstrap de cadena larga ni la deriva. No hay ningún proceso con D conocido y no nulo que muestre que el procedimiento detecta 0,001 bits.
   - **Por qué importa:** un TOST «equivalente» podría deberse solo a falta de sensibilidad.
   - **Arreglo:**
     - Control negativo con deriva: una serie CUE concatenada, con N variable para imitar la deriva de ln t, y el mismo bootstrap.
     - Control positivo: CUE con dependencia inyectada de tamaño conocido (por ejemplo mezcla con N = 256 o una perturbación AR débil) a 0,001, 0,003 y 0,01 bits. Debe recuperar D dentro de su IC.

3. **La inferencia sobre D no está definida.**
   - **Qué pasa:** el piloto habla de «diferencia pareada», pero zeta y CUE no están pareados. D es la diferencia de dos medias independientes, y cada G es a su vez una diferencia pareada entre modelo y marginal.
   - **Qué falta:** el plan no dice cómo se combinan las 5 semillas con el bootstrap. Con 5 semillas hay 4 g.l. para la varianza entre semillas.
   - **Por qué importa:** el bloque de 1.000 separaciones puede subestimar la dependencia de largo alcance de zeta, que es justo la hipótesis que se estudia. Purgar 256 separaciones tampoco la elimina.
   - **Arreglo:**
     - Bootstrap independiente por proceso (por bloques en zeta, por matrices en CUE).
     - Entrenar el modelo de nuevo en cada semilla y promediar la pérdida de prueba, o usar un conjunto de semillas.
     - Reportar el IC final con la varianza entre semillas incluida.
     - Subir la sensibilidad de bloques a 16.000 separaciones.

## Medios

4. **Potencia insuficiente para H2 y para el TOST.**
   - **Cuentas:** con ~2·10⁵ separaciones de prueba, una desviación típica de ~0,2–0,3 bits por separación en las diferencias modelo−marginal da un EE de ~0,0006 por proceso. Para D el EE es ~0,0008, y mayor con la varianza de semillas. Detectar 0,001 con 80 % exige un EE de ~0,0004.
   - **Qué no está simulado:** H2 es una diferencia de diferencias (4 estimaciones) y el piloto solo simula D. Un TOST con margen ±0,001 casi seguro no puede declarar equivalencia.
   - **Arreglo:** simular la potencia de H2 y del TOST antes de abrir la prueba. Justificar 0,001 bits (¿por qué ese margen?) o subir la prueba al 20–30 %. Fijar el α del TOST (¿0,025 o 0,05?).

5. **La purga no cubre la robustez R1.** Con contexto 256, una ventana abarca 257 separaciones y la purga es de 256, así que hay solapamiento entre fronteras. Debe ser ≥ contexto + 1 en cada caso.

6. **La rama «recalcular» del plan choca con la ficha.**
   - El plan dice que se recalcula con más precisión cuando dos bolas se solapan. La ficha dice que se excluye la separación.
   - Excluir separaciones pequeñas recorta la cola baja y sesga la marginal de zeta frente a CUE.
   - Hay que fijar «recalcular siempre» y reportar cuántos casos hubo.

7. **El procedimiento de hiperparámetros es ambiguo.** «Mismo presupuesto» no fija un criterio idéntico. La validación de zeta sufre la deriva de (1) y la de CUE no, así que los óptimos pueden diferir de forma sistemática. Fija la rejilla, no solo el número de pruebas.

## Menores

8. **Las R1–R6 y los controles se corren sobre la misma prueba.** Declara que son solo informativas y que la conclusión se toma de la especificación principal. Declara también cómo se genera Haar (QR con corrección de fase de Mezzadri).

9. **H2 puede cumplirse sin estructura no lineal en la secuencia.** El transformer y el AR lineal son estimadores distintos con eficiencia muestral distinta. D_nl > 0 puede reflejar solo la deriva de (1) captada por el transformer, y el lineal no la capta. Resolver (1) resuelve esto en buena parte.

**¿Se puede fijar?** No todavía. Falta resolver 1 a 3 (deriva, controles positivo y de cadena única, inferencia de D), simular la potencia de H2 y del TOST, y ajustar 5 y 6. Con eso, y sin tocar la lógica, se puede fijar como v3.
