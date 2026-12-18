# Anclajes del paper «Measuring in bits what transformers learn from Riemann zeta zero spacings beyond random matrix theory» (versión 5)

Rutas relativas a `sites/investigacion/ideas/2026-12_primos/z1-ceros-vs-gue/` salvo que se indique otra cosa.
`cifras.json` = `paper/materiales/cifras.json`. Las líneas de `HALLAZGOS.md` son las de la versión corregida el
2026-12-18 en la rama `feature/paper-zeta-v3` (H3 ganó 3 líneas: las referencias desde la línea 66 se corrieron +3). Todas las cifras son de entrenamiento o validación; ninguna usa la
partición de prueba. La v5, como la v2, la v3 y la v4, es solo del caso zeta: el caso PRISM salió del paper (ver §5).

## 1. Cifras

| Cifra en el paper | Ubicación (sección / tabla) | Fuente (`archivo:línea` o script) | Unidad y reserva |
|---|---|---|---|
| 2.000.000 ceros desde n = 10^5 | Abstract, §4.1 | HALLAZGOS.md:12 | ceros certificados (Arb) |
| 1.999.999 separaciones; media 1,0000001 | §4.1 | HALLAZGOS.md:12-13; cifras.json:3-4 | separaciones desplegadas |
| Ningún par de bolas dudoso | §4.1 | HALLAZGOS.md:13 | — |
| log t entre 11,22 y 13,98 | §4.1, Apéndice A | HALLAZGOS.md:13; cifras.json:5-6 | — |
| t ≈ 7·10^4 a 1,2·10^6 | Abstract, §4.1, §5 | HALLAZGOS.md:19 | alturas bajas (reserva H1) |
| Odlyzko: ceros cerca del 10^22-ésimo (índice, no altura) | §2, §4.1 | HALLAZGOS.md:19-21 (corregido); odlyzko2001 | es índice, no altura |
| Odlyzko 1987: ceros cerca del 10^12-ésimo | §2 | resumen de odlyzko1987 (Crossref) | literatura |
| Bloques B (2·10^5 desde n = 10^8) y C (5·10^4 desde n = 10^10); alturas hasta ~3·10^9; no calculados | §4.1, §5, §7 | FICHA_DATOS.md:10-11; PLAN_ANALISIS.md:93; HALLAZGOS.md:21-22 | el plan registrado no se modifica |
| Python-flint 0.9; θ en Arb a 128 bits | §4.1 | HALLAZGOS.md:15-16 | — |
| Tramos de 20.000; patrón E,E,E,V,P; purga de 512 a cada lado de cada frontera entre particiones | §4.1 | HALLAZGOS.md:34; experimental_log.md:5-7; scripts/modelo.py:6,15-18 | — |
| 1.250 matrices Haar N = 2048, 80 % interior, 60/20/20 por matriz | §4.2 | HALLAZGOS.md:35; experimental_log.md:8-9 | — |
| Segunda serie independiente de 1.250 matrices para el control CUE contra CUE | §3.5, §4.2 | experimental_log.md:9 | generada; control no corrido |
| N_eff 2,16–2,80 en el bloque A (sustituye a «≈2–5» de la v2) | §4.2, §5 (limitación 5), Apéndice A | `paper/v5/scripts/recalculo.py` (salida en `recalculo.txt`) | extrapolación formal de una aproximación heurística asintótica (v4) |
| N_eff ≈ 7,74 y 11,30 en las comparaciones de Bogomolny et al. (2006) | §2, §4.2, §5 (limitación 5) | bogomolny2006, arXiv:math/0602270, §4 (Neff = 7,7376 cerca de E = 2,504·10^15; 11,2976 cerca de E = 1,307·10^22) | literatura; leído en el PDF el 2026-12-18 |
| 276.632 (2 capas) y 541.592 (4 capas) parámetros; contexto 64, ancho 128, mezcla de 8 logísticas | §4.3, Apéndice A | `paper/v5/scripts/parametros.py` sobre `scripts/modelo.py:70-86` (salida en `parametros.txt`); experimental_log.md:10-12; PLAN_ANALISIS.md:47-49 | recálculo v4; sustituye a «~1 M» (PLAN_ANALISIS.md:47 no se edita) |
| Rejilla tasa {3e-4, 1e-3} × capas {2, 4} | §4.3 | PLAN_ANALISIS.md:49; HALLAZGOS.md:36 | — |
| 10.000 pasos, lote 1.024, T4, 2 semillas | §4.3 | experimental_log.md:13-14; HALLAZGOS.md:36 | 2 semillas (reserva) |
| Cinco semillas en el diseño registrado | §5 | PLAN_ANALISIS.md:68 | — |
| Controles nulos (i)-(iv) y positivo (0,001 / 0,003 / 0,01 bits) de la v3 | §3.5, §4.4 | PLAN_ANALISIS.md:52-59, 87-88 | especificados; no corridos |
| Permutación en tramos de 10.000 | §3.5 | PLAN_ANALISIS.md:52-53 | — |
| Sustituto «solo primos»; propuesto por la revisión Sonnet de la v4 | Abstract, §3.5, §4.7 | PLAN_ANALISIS.md:181-185; REVISION_5_sonnet.md:82 | borrador v5; no corrido |
| Regla de decisión v5 (fuga, sustituto ≥ 90 %, CUE contra CUE ≈ 0) | §4.7 | PLAN_ANALISIS.md:224-228 | borrador no fijado |
| Placebos compuestos no nulos (ambas revisiones de la v4) | §3.5, §4.7, §6, Tabla 1 | REVISION_4_codex.md:22; REVISION_5_sonnet.md:37-38 | — |
| Sonda lineal propuesta como exploratoria en la v4 | §4.6 | PLAN_ANALISIS.md:130 | v4 no fijada; no corrida |
| G_ζ = 2,19 bits (transformer) | Abstract, §1, §4.5, Fig. 1, §8 | HALLAZGOS.md:27; cifras.json:294 | validación; mejor valor de la rejilla (ya no «cota inferior»: ver §6) |
| G_CUE = 0,156 bits (transformer) | Abstract, §1, §4.5, §8 | HALLAZGOS.md:27; cifras.json:299 | validación |
| AR(64): 0,6154 frente a 0,1455 | §4.5, Fig. 1 | HALLAZGOS.md:28-29 (corregido); cifras.json:295,300 | validación; la v1 decía 0,15 |
| Transformer CUE 0,1561 frente a AR(64) 0,1455 | §4.5 | cifras.json:299-300 | validación |
| Mejor configuración: 1e-3 con 4 capas (zeta) y 2 (CUE) | §4.5 | HALLAZGOS.md:30; cifras.json:296,301 | — |
| Tabla 2 (10 filas, medias y DE entre semillas) | Tabla 2 | cifras.json:128-290 | 4 decimales tal como en el JSON |
| Diferencia 2,03 bits; ~2.000 veces el umbral 0,001 | §4.5, §6 | HALLAZGOS.md:79,82; PLAN_ANALISIS.md:253 | validación |
| 2,0326 bits; ~2.033 veces 0,001 | Apéndice A | `recalculo.py` | recálculo exacto de lo anterior |
| Rango del transformer zeta 1,40 a 2,19 (1,3964–2,1887) | §4.5, Apéndice A | HALLAZGOS.md:43-45 (corregido); cifras.json:260,269,278,287; `recalculo.py` | — |
| Rango del transformer CUE 0,1557 a 0,1561 | §4.5 («pocas diezmilésimas»), Apéndice A | `recalculo.py`; Tabla 2 | — |
| Umbral del plan v3: 0,001 bits | §4.4, §6 | PLAN_ANALISIS.md:70-72 | — |
| Picos tramo log(t/2π) ≈ 9,47: 0,0732 … 0,2709; potencias 322, 330, 269, 220, 161, 132 | §4.6, Tabla 3 | HALLAZGOS.md:53-55; cifras.json:9-66 | entrenamiento |
| Potencias de primo 4, 8, 9: 94, 40, 69 | §4.6, Tabla 3 | HALLAZGOS.md:56; cifras.json:43-57 | entrenamiento |
| Tramo log(t/2π) ≈ 12,11: seis más fuertes 0,0907, 0,133, 0,1607, 0,1981, 0,2119, 0,234 (p = 3, 5, 7, 11, 13, 17) | §4.6, Apéndice A | HALLAZGOS.md:57-61 (corregido); cifras.json:118-125; `recalculo.py` | entrenamiento |
| p = 2 en ese tramo: 0,0573, 3.473 veces la mediana, fuera de los seis más fuertes | §4.6, Tabla 3 | HALLAZGOS.md:59-60; cifras.json:72-76 | 3.472,9 redondeado |
| log 17 / log(t/2π) = 0,2340 | Apéndice A | `recalculo.py` | recálculo |
| Coincidencia ≤ 0,001 | §4.6 | HALLAZGOS.md:54 | — |
| Desvío máximo 0,0001 frente a la predicción tabulada, redondeada a 4 decimales | Apéndice A | `recalculo.py` (`predicha(json)` = valor tabulado redondeado) | recálculo; no es la precisión de los picos |
| n = 20.000 y 19.488 por tramo | §4.6 (texto), Tabla 3 | cifras.json:11,70 | — |
| log(t/2π) ≈ 9,4 a 12,1 (bloque A) | §4.7 | REVISION_5_sonnet.md:9; `recalculo.py` (9,39 a 12,15) | redondeado |
| Primos hasta X = 1000 (v4) | §4.7 | PLAN_ANALISIS.md:107-113 | v4 no fijada |
| Red pequeña con muchos insumos sinusoidales (v4) | §4.7 | REVISION_5_sonnet.md:15; REVISION_4_codex.md:9 | parafraseado; sin la cifra «1 M» de la revisión |
| Revisión 3: seis asuntos parciales, dos bloqueantes; «¿Se puede fijar? No todavía» | §4.4, Tabla 1 | REVISION_3_sol.md:3-17,19; corregidos en PLAN_ANALISIS.md:54-57,82-90 | sustituye a «two partial issues» |
| Selección de los seis picos: orden de potencia, separación > 0,004 ciclos/cero | §4.6 | scripts/05_materiales.py:44-50 | — |
| Búsqueda de cada pico de la Tabla 3 entre 20 casillas por debajo y 19 por encima de la casilla más cercana a la frecuencia predicha (plegada a [0, 1/2]) | §4.6, pie de la Tabla 3 | scripts/05_materiales.py:38-42 (`slice(j - 20, j + 20)`) | nueva en la v5 |
| Índice 13.999.526: límite de la regla de Rosser en FLINT | §4.1 | flintzeros (documentación leída el 2026-12-18) | nueva en la v5; literatura |
| Desviaciones del plan v3: mezcla logística sobre el logit (plan: truncada a [0,1]); número de ventanas no igualado entre procesos (plan: mismo número de ventanas) | §4.3, limitación 1 | PLAN_ANALISIS.md:46,48; scripts/modelo.py:24-32,54-67,98-107 | nueva en la v5; sin cifra (los conteos de ventanas de PILOTO.txt siguen excluidos) |
| v3 fijada tras correcciones sin nueva revisión | §3.2, §4.4, Tabla 1, limitación 1 | REVISION_3_sol.md (última línea: «¿Se puede fijar? No todavía»); commit 1ac1aa1 añade a la vez REVISION_3 y el plan v3 fijado; ninguna revisión posterior de la v3 | nueva en la v5 |
| Escala de la densidad del predictor v5 ajustada en entrenamiento | §4.7 | PLAN_ANALISIS.md:172-173 | sustituye a «without any learning» |
| Dictámenes de la v4: Codex, revisión mayor (interpretación aritmética excede lo identificado; nulo CUE asimétrico; potencia sin demostrar); Sonnet, dos fallos graves (H4 casi tautológica; D4 no aísla) | Abstract, §1, §4.7, Tabla 1, limitación 12, lecciones, conclusión | REVISION_4_codex.md:1,5,9,22,26; REVISION_5_sonnet.md:3,7,14 | sustituye a «rechazada por ambos como tautológica» |
| Desviación típica de la Tabla 2: ddof=1 de las medias por semilla de log-densidad de validación de cada configuración (no de G) | Tabla 2 | scripts/05_materiales.py:73-87 | — |
| Cinco revisiones, dos familias (Codex gpt-6.3-astra, Claude Sonnet 5.5, Codex gpt-6.2-sol) | Tabla 1, §4.4, Use of AI tools | HALLAZGOS.md:76; REVISION_1…5; PLAN_ANALISIS.md:3 | un solo caso |
| US$7,55 GPU; ~US$1 CPU; VM de 2 núcleos | §6 | HALLAZGOS.md:115-116 | sin suscripciones |

Cifras excluidas a propósito: todas las de `PILOTO.txt` (EE bootstrap, DE entre semillas redondeada, potencia
para D = 0,001, efecto mínimo detectable) y la potencia recalculada por Codex en REVISION_4, porque no están en
HALLAZGOS ni en cifras.json (decisión del autor 5). Todas las cifras del caso PRISM (H5), que salió del paper
(decisión del autor 2).

## 2. Referencias

Verificadas el 2026-12-18 para la v1 (ver `paper/v1/ANCLAJES.md` §2); la v2 no añade referencias. «Crossref» =
`https://api.crossref.org/works/<DOI>`; «arXiv» = `https://export.arxiv.org/api/query?id_list=<id>`.

| Clave BibTeX | Obra | Verificada en (URL/DOI) | Qué respalda en el paper |
|---|---|---|---|
| montgomery1973 | Montgomery, The pair correlation of zeros of the zeta function, Proc. Symp. Pure Math. 24 | https://public.websites.umich.edu/hlm/paircor1.pdf (copia del autor); MR 0337821 | correlación de pares bajo la hipótesis de Riemann y conjetura, §1-2 |
| odlyzko1987 | Odlyzko, On the distribution of spacings…, Math. Comp. 48 | https://doi.org/10.1090/S0025-5718-1987-0866115-0 (Crossref); texto en https://web.physics.rutgers.edu/grad/682/papers/zeta.pdf, figs. 13-14 | picos espectrales de primos y potencias; diagnóstico conocido del título, Abstract, §1, §2, §4.6, §8 |
| odlyzko2001 | Odlyzko, The 10^22-nd zero…, Contemp. Math. 290 | https://doi.org/10.1090/conm/290/04578 (Crossref) | índice de los ceros de Odlyzko, §2, §4.1 |
| berry1985 | Berry, Semiclassical theory of spectral rigidity, Proc. R. Soc. A 400 | https://doi.org/10.1098/rspa.1985.0078 (Crossref) | primos como órbitas periódicas, §1-2, §5, §7 |
| bogomolny1996 | Bogomolny & Keating, PRL 77 | https://doi.org/10.1103/PhysRevLett.77.1472 (Crossref) | derivación heurística (conjetura de Hardy-Littlewood) más allá de la aproximación diagonal, §1-2 |
| berrykeating1999 | Berry & Keating, SIAM Review 41 | https://doi.org/10.1137/S0036144598347497 (Crossref) | fórmula explícita, analogía, §1-2, §4.6 |
| bogomolny2013 | Bogomolny & Keating, J. Phys. A 46 | https://doi.org/10.1088/1751-8113/46/30/305203; arXiv:1307.6012 | derivación heurística de la correlación de tres puntos (resumen de arXiv:1307.6012), §2, §4.6 |
| bogomolny2006 | Bogomolny, Bohigas, Leboeuf, Monastra, J. Phys. A 39 | https://doi.org/10.1088/0305-4470/39/34/010; arXiv:math/0602270 | N_eff (aproximación heurística asintótica; valores 7,74 y 11,30 de su §4), §2, §4.2, §5 |
| forrester2015 | Forrester & Mays, Proc. R. Soc. A 471 | https://doi.org/10.1098/rspa.2015.0436; arXiv:1506.06531 | correcciones de tamaño finito, §1-2 |
| bornemann2017 | Bornemann, Forrester & Mays, Stud. Appl. Math. 138 | https://doi.org/10.1111/sapm.12160; arXiv:1608.04638 | correcciones de tamaño finito, §1-2 |
| johansson2017 | Johansson, Arb, IEEE Trans. Comput. 66 | https://doi.org/10.1109/TC.2017.2690633 (Crossref) | cálculo certificado de ceros, §4.1 |
| mezzadri2007 | Mezzadri, Notices AMS 54 | arXiv:math-ph/0609050 (journal_ref: Notices AMS 54 (2007) 592-604) | muestreo Haar, §4.2 |
| vartziotis2023 | Learn2Extend | arXiv:2312.01507 | ML sobre ceros, §2 |
| chen2021 | Chen et al., Results in Physics 27 | https://doi.org/10.1016/j.rinp.2021.104449 (Crossref) | ML sobre ceros, §2 |
| shanker2024 | Shanker, Generative AI predicts the Riemann zeta zero distribution (TechRxiv) | https://doi.org/10.36227/techrxiv.171822467.73136863/v3 (Crossref, resumen) | transformer en conteos de Gram, §2 |
| he2025 | He, Lee, Oliver, Pozdnyakov, Murmurations of elliptic curves, Exp. Math. 34 | https://doi.org/10.1080/10586458.2024.2382361; arXiv:2204.10140 | ML en teoría de números, §1-2 |
| davies2021 | Davies et al., Nature 600 | https://doi.org/10.1038/s41586-021-04086-x (Crossref) | IA guiando intuición matemática, §1-2 |
| romeraparedes2024 | FunSearch, Nature 625 | https://doi.org/10.1038/s41586-023-06924-6 (Crossref) | búsqueda de programas, §1-2 |
| novikov2025 | AlphaEvolve | arXiv:2506.13131 | búsqueda de programas, §1-2, §7 |
| openevolve | OpenEvolve: an open-source evolutionary coding agent (software) | https://pypi.org/project/openevolve/ (v0.4.1, Apache-2.0, autor codelion; el README de PyPI dice «open-source evolutionary coding agent», verificado el 2026-12-18) | extensión propuesta, §2, §7 |
| flintzeros | FLINT documentation, Zeros of the Riemann zeta function (acb_dirichlet) | https://flintlib.org/doc/acb_dirichlet/zeta-zeros.html (releída el 2026-12-18 para la v5: cada cero se aísla en un intervalo con un solo cambio de signo de Z(t); la rutina Riemann–Siegel usa la ley de Gram para n ≤ 126, la regla de Rosser para n ≤ 13.999.526 y el método de Turing por encima; nuestros índices van de 10^5 a ~2,1·10^6, así que aplica Rosser) | certificación de los ceros, §4.1 (atribución corregida en la v5), disponibilidad de código |
| elazar2021 | Elazar, Ravfogel, Jacovi, Goldberg, Amnesic Probing: Behavioral Explanation with Amnesic Counterfactuals, TACL 9:160-175 | arXiv:2006.00995 (API de arXiv: título y cuatro autores; comentario «TACL journal»); https://doi.org/10.1162/tacl_a_00359 (Crossref: TACL, vol. 9, pp. 160-175, 2021) | sonda lineal = decodificabilidad; probar uso requiere intervenciones, §7 (nueva en la v5) |
| cranmer2023 | PySR | arXiv:2305.01582 | extensión propuesta, §2, §7 |
| nosek2018 | The preregistration revolution, PNAS 115 | https://doi.org/10.1073/pnas.1708274114 (Crossref) | pre-registro, §2 |
| vanmiltenburg2021 | Preregistering NLP research, NAACL 2021 | https://doi.org/10.18653/v1/2021.naacl-main.51 (Crossref) | pre-registro en NLP, §2 (sin la frase sobre ensayos clínicos, quitada en la v4) |
| kapoor2023 | Leakage and the reproducibility crisis…, Patterns 4 | https://doi.org/10.1016/j.patter.2023.100804 (Crossref) | fuga, §1-2 |
| morris2019 | Using simulation studies…, Stat. Med. 38 | https://doi.org/10.1002/sim.8086 (Crossref) | estudios de simulación (sesgo, cobertura, potencia), §2, §6; el uso como controles adversariales es recomendación propia |
| gneiting2007 | Strictly proper scoring rules…, JASA 102 | https://doi.org/10.1198/016214506000001437 (Crossref) | log-loss como métrica, §2-3 |
| schreiber1996 | Improved surrogate data…, PRL 77 | https://doi.org/10.1103/PhysRevLett.77.635 (Crossref) | IAAFT: conserva la marginal empírica y aproximadamente la autocorrelación, §2, §3.5, §7 |
| liang2024 | Can LLMs provide useful feedback on research papers?, NEJM AI 1(8) | https://doi.org/10.1056/AIoa2400196 (Crossref) | revisión con IA, §2, §5 |
| checco2021 | AI-assisted peer review, HSSC 8 | https://doi.org/10.1057/s41599-020-00703-8 (Crossref) | revisión con IA, §2 (ya no en la limitación 11) |

Referencias quitadas en la v2: **kirk2024** (PRISM, NeurIPS 2024 D&B), que solo respaldaba el caso PRISM.
liang2024 y checco2021 **no** quedaron huérfanas: siguen respaldando el párrafo de revisión con IA (§2) y la
limitación 11 (§5), que tratan de la revisión del plan de zeta por modelos, no de PRISM. morris2019 sigue
respaldando el elemento 5 del protocolo.

El trabajo aparte «Can existing LLM preference data detect human–AI chemistry?» se nombra en §6 como «in
preparation», sin cita ni cifras.

## 3. Recálculos

| Script | Qué recalcula | Resultado | Diferencia con HALLAZGOS |
|---|---|---|---|
| `paper/v5/scripts/recalculo.py` | t y log(t/2π) del bloque A desde `logt_min/max` | t 74.921–1.183.767; log(t/2π) 9,386–12,146 | ninguna |
| ídem | N_eff = log(t/2π)/√(12·1,57315) | 2,16–2,80 | dentro de «≈2–5» |
| ídem | log q / log(t/2π) frente a las frecuencias tabuladas y observadas | desvío máx. 0,0001 en ambos tramos | más fino que «≤ 0,001» |
| ídem | q de la tabla entre los seis picos más fuertes de cada tramo | tramo 9,47: 2, 3, 5, 7, 11, 13; tramo 12,11: 3, 5, 7, 11, 13 y 0,234 = log 17/L | coincide con HALLAZGOS.md:57-61 corregido |
| ídem | D = 2,1887 − 0,1561 y cociente con 0,001 | 2,0326 bits; 2.033× | coincide con «~2.000×» |
| ídem | AR(64) zeta y CUE | 0,6154 y 0,1455 | coincide con HALLAZGOS.md:28 corregido |
| ídem | rango del transformer zeta y CUE en la rejilla | 1,3964–2,1887; 0,1557–0,1561 | coincide con HALLAZGOS.md:43 corregido |
| `paper/v5/scripts/figura_piloto.py` | Figura 1 desde `cifras.json` → `piloto_resumen` | etiquetas 0,6154 / 0,1455 / 2,1887 / 0,1561 | la figura de la v1 redondeaba a 2 decimales (0,15 / 0,16) |

| `paper/v5/scripts/parametros.py` | parámetros entrenables de `scripts/modelo.py` (contexto 64, ancho 128) | 276.632 (2 capas), 541.592 (4 capas); AR(64) 1.584 | «about one million» de la v3 era incorrecto |

Salida completa en `paper/v5/scripts/recalculo.txt` y `paper/v5/scripts/parametros.txt`. `figuras/espectro.pdf` es copia sin cambios de
`paper/materiales/figuras/espectro.pdf`.

## 4. Correcciones llevadas a HALLAZGOS (2026-12-18)

Aplicadas en esta rama con el formato de la plantilla (tachado y nota con fecha y motivo; nada borrado):

- H1 (HALLAZGOS.md:19-22): «Odlyzko (10^22)» es el índice del cero, no la altura; se añade que los bloques B y C
  no se calcularon.
- H2 (HALLAZGOS.md:28-29): AR(64) en CUE ~~0,15~~ 0,1455.
- H2 (HALLAZGOS.md:43-45): rango del transformer de zeta ~~1,37 a 2,21~~ 1,40 a 2,19.
- H3 (HALLAZGOS.md:57-63): en el tramo log(t/2π) ≈ 12,11, p = 2 no está entre los seis más fuertes (sí es un pico,
  3.473 veces la mediana); los seis más fuertes son p = 3, 5, 7, 11, 13 y 17.
- H5 (HALLAZGOS.md:91-101): el «estimador ingenuo» ya es la versión corregida y el contraste es z > 1,96 unilateral;
  la potencia «~0 %» solo vale con confusores de fuerza 1 (0 % y 0,5 %); con fuerza 2 es 22,5 % y 44 %.

No tocados a propósito: PLAN_ANALISIS.md:93 («alturas hasta ~3·10^9», «Odlyzko (10^22)») y :253 («0,145»), porque
el plan registrado no se edita; el paper aclara en §4.1 que los bloques B y C no se calcularon y usa 0,1455.

## 5. Cambios de la v1 a la v2 que afectan a los anclajes

- Título nuevo (decisión del autor 1); el abstract y la introducción abren con que los picos de los primos son el
  diagnóstico conocido (Odlyzko 1987; fórmula explícita).
- Sale el caso PRISM (§5 de la v1, Tabla 4, fila 10 de limitaciones, viñeta de ciencias sociales en Extensiones,
  frases del abstract y del protocolo). Sus anclajes de la v1 (filas «PRISM…», «20 clústeres», «200 réplicas»,
  «10,5 %», «Placebo 15,5 %», «θ medio», «Cuantiles 97,5 %», «Umbral 0,11», «Potencia…», «Estimador sin
  calibrar…») ya no aplican.
- El elemento 5 del protocolo pasa de «nulos sintéticos adversariales sobre el diseño real» (justificado con PRISM)
  a «synthetic nulls and controls with known answers», justificado con los controles especificados para zeta
  (PLAN_ANALISIS.md:52-59, 181-185) y declarado como no corrido.
- Nueva sección «Use of AI tools» según `sites/investigacion/papers/encargos/DECLARACION_IA.md` (rama
  `feature/declaracion-ia`), sin PaperOrchestra, Gemini ni Haiku, que no se usaron en este paper.

## 6. Cambios de la v2 a la v3 (verificación Codex de la v2)

Sin cifras nuevas: la v3 solo corrige redacción y anclajes. `recalculo.py` se copió de la v2 (cambian la ruta y el
docstring) y su salida es idéntica a la de la v2. Las figuras son copia sin cambios de las de la v2.

- Transformer frente a datos: abstract, §1, §4.6 y §8 separan (a) la ganancia en bits del transformer y (b) los
  picos del periodograma, calculado sobre los datos sin modelo (HALLAZGOS H2 y H3). Se dice que no se mostró qué
  frecuencias usa el transformer (sondas: §7, sin correr; PLAN_ANALISIS.md:130). La intro explica el título como
  información asociada a los primos en los datos según la teoría, no como mecanismo probado.
- §3.1: se quitó «G_X es cota inferior de la información mutua condicional». Ahora: cada entropía cruzada en datos no
  vistos acota por arriba (en esperanza) la entropía condicional; la diferencia no acota la IM salvo que la
  referencia sin historia esté calibrada exactamente. Sin cifra; respaldo: gneiting2007 (log-loss propia).
- «guaranteed»/«settled»/«fixed by theory» → «predicted by theory»/«expected» (abstract, §1, §4.6, §4.7, Tabla 1,
  §5, §6). HALLAZGOS.md:80-81 conserva «garantizado» como cita de las revisiones de la v4.
- Revisiones: cada una precedió a los resultados de su propia versión; las de la v4 fueron posteriores al piloto de
  la v3 (REVISION_4_codex.md y REVISION_5_sonnet.md citan el piloto; orden en el historial git).
- §4.5 y limitación 8: la ganancia CUE por repulsión y que un modelo mayor ganaría más pasan a interpretación /
  conjetura; 2,19 bits es el mejor valor observado en la rejilla.
- §4.6: tramos de 20.000 y 19.488 separaciones (cifras.json:11,70); HALLAZGOS H3 corregido igual.
- Use of AI tools: «the author reviewed the analyses, figures, numbers and citations» (sin «every»); «numbers are
  anchored to scripts or to the findings file»: no todas vienen de un script (H4 y H6 son de lectura de documentos
  y de `modal billing summary`).
- N_eff: 2,16–2,80 (bloque A) en lugar de «2–5» en abstract, §4.2 y limitación 5.
- Apéndice A: el desvío 0,0001 es frente a las frecuencias tabuladas redondeadas a 4 decimales.

## 7. Cambios de la v3 a la v4 (dos revisiones independientes de Codex)

Sin cifras nuevas de datos: la v4 corrige redacción, una cifra (parámetros) y anclajes. `recalculo.py` y
`figura_piloto.py` se copiaron de la v3 (cambian ruta y docstring) y la salida de `recalculo.py` es idéntica.
Nuevo `parametros.py`. Las figuras son copia sin cambios. Título, autor, correo, URL y licencia no cambian.

| # | Corrección | Cambio en la v4 | Ancla |
|---|---|---|---|
| 1 | D > 0 «predicted by theory» | «expected» / «qualitatively motivated by known arithmetic correlations» en abstract, §1, §4.6, limitación 2, lecciones; la literatura respalda la estructura espectral, no el signo de la diferencia de ganancias; berry1985/bogomolny1996/berrykeating1999 ya no se citan en la limitación 2 | — |
| 2 | Periodograma: disponibilidad, no uso | §1, §4.6, limitación 2 y conclusión: «available in the input; it does not show that the model uses it»; sin atribuir la ganancia a los primos | HALLAZGOS H3 (sin modelo) |
| 3 | N_eff 2,16–2,80 | «formal extrapolation» de una aproximación heurística asintótica; comparada por Bogomolny et al. con N_eff ≈ 7,74 y 11,30; los efectos de altura finita «may contribute… we did not measure how much» (§2, §4.2, limitación 5, Apéndice A) | arXiv:math/0602270 §4 |
| 4 | «exactly calibrated» | «predictive distribution is equal to the true conditional distribution given height» (§3.1) | — |
| 5 | Bogomolny-Keating heurísticos | bogomolny1996 y bogomolny2006: heurísticos, basados en la conjetura de Hardy-Littlewood; bogomolny2013: «derive heuristically the three-point correlation function» | resumen arXiv:1307.6012; PDF math/0602270 |
| 6 | IAAFT | «preserve the empirical marginal distribution and approximately preserve the autocorrelation» (§2, §7) | schreiber1996 |
| 7 | vanmiltenburg2021 | quitada la frase sobre ensayos clínicos | — |
| 8 | FLINT | nueva @misc `flintzeros` (§4.1, disponibilidad de código) | flintlib.org (leída) |
| 9 | Morris, Checco, Berry, Montgomery | Morris: recomendación propia separada; sesgo de estimador, cobertura y potencia de prueba distinguidos (§2, lecciones). Checco fuera de la limitación 11 (solo liang2024). Berry en §7: rigidez espectral/órbitas periódicas. Montgomery: correlación de pares bajo RH (§1) | — |
| 10 | bib | openevolve: «OpenEvolve: an open-source evolutionary coding agent»; liang2024 pages = AIoa2400196 | PyPI; Crossref |
| 11 | Parámetros | «about one million» → 276.632 (2 capas) / 541.592 (4 capas); en §4.7 «a small network» | `parametros.py` |
| 12 | Revisión 3 | seis asuntos parciales, dos bloqueantes, «no todavía»; corregidos antes de fijar la v3 (§4.4, Tabla 1) | REVISION_3_sol.md; PLAN_ANALISIS.md:54-57,82-90 |
| 13 | «before it was tested» | «The positive sign of D observed in the validation pilot was expected»; el test confirmatorio no se corrió | — |
| 14 | Purga | 512 separaciones a cada lado de cada frontera | scripts/modelo.py:15-18 |
| 15 | DE de la Tabla 2 | pie de tabla: DE muestral (ddof=1) entre dos semillas de la log-densidad media de validación; no es DE de G | scripts/05_materiales.py:73-87 |
| 16 | Seis picos | criterio: orden de potencia y separación > 0,004 ciclos/cero | scripts/05_materiales.py:44-50 |
| 17 | Limitación 1 | «All predictive and spectral results use training or validation data only»; las alturas se calculan sobre el bloque completo (también en el abstract) | scripts/05_materiales.py:24 |
| 18 | Menores | p ∈ {2,3,5,7,11,13} en el pie de la Fig. 2; «the two one-sided tests (TOST) procedure»; limitación 12 reescrita | — |

Resumen: 1.901 caracteres (≤ 1.920); se quitó «that zeta beats CUE was expected», ya cubierto por la frase sobre el signo.
PDF: 20 páginas (la v3 tenía 19).

## 8. Cambios de la v4 a la v5 (revisión final independiente, fase 2)

Fuente: `paper/revision_final/fase2_literatura.md` y `paper/revision_final/fase2_resto.md` (líneas de la v4). Sin
cifras nuevas de datos: `recalculo.py`, `figura_piloto.py` y `parametros.py` se copiaron de la v4 (cambian ruta y
docstring) y la salida de `recalculo.py` es idéntica. Figuras sin cambios. Título, autor, correo (por decisión del
autor), URL y licencia no cambian. Nueva referencia: elazar2021. Única cifra nueva: 13.999.526 (documentación de
FLINT) y la ventana de −20/+19 casillas (código).

| # | Gravedad | Problema (línea v4) | Cambio en la v5 | Verificado en |
|---|---|---|---|---|
| 1 | Alta | 46, 109, 536-539, 596; ARXIV_METADATA:12: ambos revisores «rechazan por tautología» | Se diferencian: Codex pide revisión mayor (interpretación aritmética excede lo identificado; nulo asimétrico; potencia); Sonnet, H4 casi tautológica y D4 no aísla. Abstract, §1, §4.7, Tabla 1 (dos filas v4), limitación 12, lecciones, conclusión, ARXIV_METADATA | REVISION_4_codex.md, REVISION_5_sonnet.md |
| 2 | Media | 108-109, 390-391, 688-689: «before the test partition was spent/opened» | «while the test partition remained unopened» | — |
| 3 | Media | 226-230, 357-360: v3 fijada sin revisión nueva | Excepción explícita al protocolo (§3.2, §4.4, Tabla 1 «not re-reviewed», limitación 1) | REVISION_3_sol.md; commit 1ac1aa1 |
| 4 | Media | 328-329: «removes» | «aims to reduce»; no elimina deriva de la dependencia | scripts/modelo.py:35-51 |
| 5 | Media | 330-331, 342-343: desviaciones no declaradas | Párrafo nuevo en §4.3 (mezcla sobre logit frente a truncada; ventanas no igualadas) y limitación 1 | PLAN_ANALISIS.md:46,48; scripts/modelo.py |
| 6 | Media | 495-497: búsqueda de picos | Pie de la Tabla 3 y §4.6: búsqueda entre −20 y +19 casillas alrededor de la predicha; los seis más fuertes, en cambio, a ciegas | scripts/05_materiales.py:38-42 |
| 7 | Media | 546: «without any learning» | «without neural networks (only the scale … is fitted on training data)»; también §7 («non-learned» → «without neural networks») | PLAN_ANALISIS.md:172-173 |
| 8 | Media | 378, 537-539, 611-614: fórmula explícita | Expectativa cualitativa, no garantía de ganancia residual (Tabla 1, §4.7, lecciones) | bogomolny2013 |
| 9 | Media | 264-265: IAAFT con ventaja ≈ 0 | Comparar la ventaja observada con su distribución en múltiples sustitutos (lo que pedía la v3 se cita como tal) | schreiber1996 |
| 10 | Media | 449-450, 526, 588-589: marginal verdadera / información disponible | Ganancia frente a la referencia ajustada; no se cuantifica la información disponible (§4.5, §4.6, limitaciones 3 y 9) | gneiting2007 |
| 11 | Baja | 287-289: Turing | Regla de Rosser para estos índices; Turing más allá de 13.999.526 | flintzeros (releída) |
| 12 | Baja | 657-659: sonda lineal | Decodificabilidad, no uso; intervenciones (elazar2021) o filtrado | arXiv 2006.00995; Crossref 10.1162/tacl_a_00359 |
| 13 | Baja | 388-389: «a the two one-sided tests» | «the two one-sided tests» | — |
| 14 | Baja | 23: correo | Se conserva por decisión del autor | — |

Resumen: 1.910 caracteres (≤ 1.920); se quitaron «probes are left as an extension» (lo dice §7) y «themselves».
PDF: 21 páginas (la v4 tenía 20). Compilado con TeX Live (pdflatex + bibtex) sin errores ni «??».
