# Ficha de datos: ceros no triviales de la función zeta de Riemann, calculados con Arb

## Fuente
Cálculo propio con la biblioteca Arb/FLINT (python-flint 0.9, `acb.zeta_zeros(n, k)`): cada cero sale como bola de
intervalo con radio certificado (≈1e-8 a altura 1e8). Script `scripts/01_ceros.py` (por escribir). Las tablas de
Odlyzko y LMFDB no se usan: LMFDB exige un control anti-robots y la cadena TLS del servidor de Odlyzko termina en una
raíz que el almacén del sistema no reconoce. No se desactivó ninguna verificación.

## Cobertura
Bloques contiguos por índice n del cero: A) n = 10^5 a 10^5 + 2·10^6 (entrenamiento, validación y prueba; se amplía si el piloto de potencia lo pide);
B) 2·10^5 ceros desde n = 10^8; C) 5·10^4 ceros desde n = 10^10 (prueba a otra altura). Alturas t entre ~7·10^4 y ~3·10^9.

## Unidad
Una fila es un cero γ_n (parte imaginaria, punto medio de la bola y radio). La unidad de análisis es la separación
desplegada s_n = θ(γ_{n+1})/π − θ(γ_n)/π, con θ la función theta de Riemann-Siegel (media 1).

## Faltantes frente a ceros
No hay faltantes: Arb enumera los ceros por índice. Control: los índices son consecutivos y la cuenta coincide con
N(t). Si dos bolas se solapan, se recalcula con más precisión (nunca se excluye: excluir recortaría la cola baja); se reporta cuántos casos hubo.

## Licencia y términos de uso
Resultado matemático calculado por nosotros con software libre (FLINT, LGPL). Sin restricciones.

## Datos personales y anonimización
No aplica: no hay datos personales.

## Versión y fecha de descarga
Se calcula a partir del 18-dic-2026 en vm-libre; se guarda en `~/datos/zeta/` (fuera del repo) con sha256 por bloque.
