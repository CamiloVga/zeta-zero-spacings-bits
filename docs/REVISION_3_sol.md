| Problema | Estado | Comprobación |
|---|---|---|
| Sonnet 9 · Interpretación de H2 | **Parcial** | Ambos predictores reciben la altura, pero \(D_{nl}>0\) aún puede reflejar distinta eficiencia de los modelos y el plan atribuye la ventaja a autocorrelación si H2 no se rechaza. [Plan, L83](PLAN_ANALISIS.md:83) |
| Sonnet 1 · Deriva con la altura | **Parcial** | La CDF y la referencia se condicionan a la altura, la partición es intercalada y la permutación usa tramos fijos, pero un fallo del control de deriva no bloquea la conclusión. [Plan, L78](PLAN_ANALISIS.md:78) |
| Sonnet 2 · Controles positivo y de cadena única | **Parcial** | Incluye el control positivo en los tres niveles pedidos y la cadena CUE con deriva, pero queda sin especificar si esa cadena se remuestrea por bloques como zeta. |
| Sonnet 3 · Inferencia de \(D\) | **Resuelto** | Fija remuestreos independientes por proceso, cinco reentrenamientos, varianza entre semillas con cuatro grados de libertad y sensibilidad hasta bloques de 16.000. |
| Sonnet 4 · Potencia de H2 y TOST | **Parcial** | Incluye ambos en el piloto y fija el margen y el \(\alpha\) del TOST, pero falta el efecto alternativo para calcular la potencia de H2. |
| Sonnet 5 · Purga para R1 | **Resuelto** | La purga de 512 cubre las 257 separaciones de la ventana más larga y las ventanas se construyen tras dividir. |
| Sonnet 6 · Bolas solapadas | **Resuelto** | Plan y ficha ordenan recalcular con más precisión y la ficha exige registrar cuántos casos hubo. |
| Sonnet 7 · Hiperparámetros | **Resuelto** | Fija la misma rejilla para ambos procesos y selecciona por validación dentro de cada uno. |
| Sonnet 8 · Robusteces y generación Haar | **Resuelto** | Las robusteces quedan como informativas y la generación Haar usa QR con corrección de fase de Mezzadri. |
| Codex 1 · Estimando principal | **Resuelto** | \(D\) resta las ganancias del historial medidas en la prueba propia de cada proceso y deja \(\Delta H\) como transferencia descriptiva. |
| Codex 2 · Correcciones de altura finita | **Parcial** | Delimita la conclusión al CUE asintótico y fija ventanas interiores, pero omite los controles locales con las correcciones teóricas. |
| Codex 3 · Aislamiento de correlaciones | **Parcial** | Sustituye B2 por cuantiles estimados en entrenamiento e incorpora permutación, AR y CUE contra CUE, pero faltan los sustitutos que preservan marginal y autocorrelación y las repeticiones para estimar falsos positivos. |
| Codex 4 · Potencia para 0,001 bits | **Resuelto en el diseño** | El piloto previo a la prueba incorpora varianza de largo plazo y entre semillas, permite ampliar la muestra y distingue contraste, equivalencia e inconclusión. |
| Codex 5 · Ventajas triviales y cambio de distribución | **Resuelto** | Iguala datos y presupuesto, reserva matrices completas, fija densidad continua y resoluciones alternativas, y limita B y C a transferencia descriptiva o análisis exploratorio. |
| Codex 6 · Despliegue y precisión | **Resuelto** | Fija la rama continua de theta, la resta en Arb antes de `float64`, el recálculo de solapamientos y la prohibición de cruzar huecos. |

La potencia empírica queda pendiente del piloto.

**¿Se puede fijar? No todavía.** Un fallo del control de deriva aún permitiría aceptar H1, y no rechazar H2 no basta para atribuir la ventaja a la autocorrelación.
