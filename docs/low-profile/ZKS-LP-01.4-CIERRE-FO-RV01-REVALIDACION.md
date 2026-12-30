# ZKS-LP-01.4-CIERRE-FO-RV01-REVALIDACIÓN

Fecha: 2026-12-30 (Lima). **Reauditoría integral conforme en alcance experimental; cierre formal de LP-01.4 procedente con las 11 reservas abiertas, no ejecutado en este corte.** FO-RV01 corregido y revalidado; F03-R01/O01 mantienen conformidad. No certificación física, industrial, externa ni universal. La autorización de este corte es determinar procedencia, no emitir por anticipado el acto de cierre formal o promover main.

## 1. PQA de entrada y autoridad

- PR #4 draft/open/unmerged, HEAD de entrada remoto 8ee53810220a74ad9d3a18748411365bdd2a50c8; local 5a33f91; main 5f 06aabe3baf60de4aca23f69ba4714d2d60ad1c9a. Diff de corrección entre 3a7eb54 y 5a33f91: 3 archivos, 337 adiciones/1 eliminación; 19 líneas añadidas y una sustituida en PM, 8 métodos nuevos, acta. Diff limpio. Comparación remota acumulada con 5f: 40 archivos, solo workflow CI previo, documentación LP, tests PM y módulo PM; ningún archivo protegido tocado.
- 16 blobs relevantes remotos/locales cotejados: 15 exactos, LP-01.2-CIERRE.md difiere por espacio final preexistente (igualdad de líneas tras retirar espacios finales, fuente remota prevalece, no reescribir). Plan/acta RV, módulo, pruebas, manifiesto, acta IMPL, cuatro documentos de autoridad y trazas/sondas originales comprobados. SHA256 manifiesto 5914baac0819ed799e8aeb95b85cf0bd667046e9c4995cf32f58f18a6c5d0961.
- Autoridad: LP-01.2-CIERRE, LP-01.3-CIERRE/PLAN-CAL-TDD, FO-PLAN-RAT/CIERRE, FO-REVALIDACION-TRAZA-FO/T y RV01-PLAN-RAT/CIERRE/IMPL. Cotejo de IDs: 12 C ratificados, 11 R abiertas, 5 AT ratificadas, 6 FO-D ratificadas, 6 RV-D ratificadas, 16 FO-T, 12 RV-T, 24 T únicos/contiguos; 24/24 vínculos directos C/R iguales al plan. 14 SVG originales listados y presentes, 70 celdas, 28 P (26 mono + 2 máscara), 42 B. Cero observaciones externas registradas: no se realizaron en este corte ni se promovió un estado.
- Reproducción real antes de añadir sondas y documentos; Python 3.12.16/Linux, SHAPELY 2.2.0, GEOS 3.14.1, NumPy 2.6.0, pytest 9.2.0. Warning anyio anfitrión preexistente. Actions #25 run 52749572473 completed/success; cuatro logs cotejados individualmente, todos con recuentos indicados abajo. Ninguna afirmación de latencia comparable.

## 2. Regresión y revalidación original

| Evidencia | Resultado |
|---|---:|
| PM automático | 55/55 (47 previos + 8 RV01) |
| Motor 5f | 292/292 |
| Diagnósticos especializados separados | 13/13 |
| Benchmarks no temporales | 29/29 (5+7+17) |
| Manifiesto protegido | 79/79 |
| pip check | sin requisitos rotos |
| Sonda histórica F01–F03 (sin alterar) | 60/62; dos positivos legacy intencionalmente degradados |
| FO sucesora / O01 | 62/62 y 5/5 |
| FO-revalidación original intacta | 94/94 (80 métrica, 4 O01, 10 identidad) |
| CI #25 | 4/4 (Linux/Windows histórico/actual) |

Los cinco contraejemplos históricos confirmMask=1/1.0, 0/0.0 y pitch (True,17) no producen evidencia aplicable ni agregación en contexto incompatible. Se conservan los cinco controles positivos/negativos restantes. FO-metric 80/80 y O01 no regresionan. Las sondas no son pruebas unitarias acumuladas y no se ejecutan por el CI actual.

## 3. Reauditoría adversarial complementaria

Brecha de cobertura concreta en IMPL: los 19 campos textuales fueron cruzados con tipos incorrectos, pero no se había sistematizado la diferencia literal de **cada uno de los 21 campos en las cinco combinaciones**, ni la igualdad accidental de pitch histórico/reconstruido cuando ambos contienen un tipo inválido. No ampliar semántica. Script separado, sin mocks ni helper interno: [SONDAS](ZKS-LP-01.4-CIERRE-FO-RV01-REVALIDACION-SONDAS.py), [salida literal](ZKS-LP-01.4-CIERRE-FO-RV01-REVALIDACION-RESULTADOS.txt). Oráculos construidos desde declaración ratificada y valores sintéticos independientes del resultado; hash de SVG exacto, discrepancia de hash derivada de bytes distintos (un salto final), no inferir identidad por equivalencia geométrica. S-P resolve_selection/evaluate_drawing y S-G import_svg. Drawing CAL-01 completo, área rectangular experimental 6×6, registro sintético con lectura declarada 3 mm; pitch 1 mm solo estrés de tipo, no dimensión real.

| Grupo | Resultado | Alcance |
|---|---:|---|
| literal-control | 5/5 | una evidencia positiva por combinación |
| literal-mismatch | 105/105 | 21 campos × 5 combinaciones, alteración de un campo de tipo admitido |
| crossed-pitch | 12/12 | selección reconstruida y registro con el mismo pitch inválido, salida falsificada |
| null | 7/7 | null legítimo, ausencia de clave y tipos incompatibles en campos opcionales dye-sub |
| mixed | 8/8 | editor/screenshot, rechazo/aceptación válida y registro incompatible, ambos órdenes |
| Total | 137/137 | todos inicialmente conformes; no nuevo RED/GREEN ni cambio de producción |

Se comprobó conservación del historial y entradas, estados de bloqueo físico/calibración/producción y Guard cuando procede. Valid/outside/ausencia siguen cubiertos en RV-T08. No se promete resistencia a clases Python hostiles ni recuperación distinta a la ratificada. Las representaciones repr de registros sintéticos con arrays ayudan a contrastar tipos y valores en este conjunto, no son igualdad estructural universal.

Reproducción desde raíz con entorno ya instalado, PYTHONPATH=motor:. (PowerShell: motor;.), sin optimización -O. La sonda nueva imprime oráculos y retorna fallo si al menos una comparación discrepa. No está añadida al gate de CI.

## 4. Code Review separado, interno

Punto fijo 3a7eb545978e446fc8d7ce1771b022c09819ccc7; comparación de corrección hasta 5a33f91. Dos agentes frescos, alcance solo lectura con skills code-review y tdd consultadas.

### Standards
0 infracciones documentales. Se respetan AGENTS, plan LP-01.3, seams, dependencias y base; oráculos independientes y no falsificar RED. Heurísticas no bloqueantes: fixture privado con tupla e índices posicionales (legibilidad), duplicación aparente del pitch público/histórico pero semánticas deliberadamente distintas, snapshot repr no universal. No refactorizar ni unir contratos.

### Spec
0 defectos materiales y 0 desviaciones de alcance. RV-D01–05/RV-T01–11 conformes en alcance probado; RV-D06/T12 sustentados por regresión y cuatro CI reproducidos. El revisor ejecutó 8/8 métodos RV01 y 94/94 sonda original, además comunicó 61/61 casos exploratorios de tipos históricos adversos y orientación manipulada. Estos 61 no se incorporan a denominadores oficiales porque no hay script/salida persistidos; los 137 nuevos sí son reproducibles. No atribuir observación de tipos incompatibles ni cambiar errores previos de entradas públicas ajenas a historial. T17/FO-T10/C08/C09: desaparece residual experimental.

Balance: Standards 0 infracciones, recomendaciones menores; Spec 0 hallazgos materiales y 0 scope creep. No auditoría externa independiente.

## 5. Conciliación integral (64 unidades explícitas)

[TRAZA](ZKS-LP-01.4-CIERRE-FO-RV01-REVALIDACION-TRAZA.tsv): 64 filas únicas, no nueva numeración ni obligación canónica. Se conserva la disposición histórica de las fuentes (no se reescriben) y se materializa una disposición sucesora. Los 6 FO-D previos se preservan y concilian adicionalmente por referencia: D01–03 FO-T01–10, D04–05 FO-T11–15, D06 FO-T16, con 6/6 conformes en alcance aprobado.

| Grupo | Entrada de suficiencia integral | Salida experimental |
|---|---|---|
| RV-D01–06 | seis ratificadas, implementación dirigida | 6/6 |
| RV-T01–12 | implementación dirigida | 12/12 |
| FO-T01–16 | 15 conformes, FO-T10 parcial | 16/16 |
| T01–24 | 23 conformes, T17 parcial | 24/24 |
| LP-C06–11 | cuatro conformes dirigidos, C08/C09 parciales | 6/6 |

C06 intención/método y metadatos; C07 separación mecánica; C08 identidad y atribución tipada; C09 historial/procedencia declarada y ausencia de observación externa; C10 mismas interfaces geométricas; C11 independencia Guard/correspondencia/calibración y bloqueo. Todas las disposiciones son de suficiencia experimental, no resolución de las reservas. C01–05/C12 íntegros y sin reinterpretar. 24 T no son 24 tests, 64 controles no son 64 nuevas pruebas. C08/C09/T17/FO-T10 pasan de parciales a conformes en el alcance ratificado y probado, no prueba matemática universal.

## 6. Disposición y PQA de salida

**FO-RV01: revalidado. F01/F02/F03-R01/O01: mantienen conformidad. Cierre formal LP-01.4: procedente con reservas**, mediante siguiente autorización de cierre documental, sin confundir con lanzamiento, producción, validación industrial ni resolución de reservas. No se identificaron defectos bloqueantes nuevos en este alcance; no afirmar inexistencia universal.

Base 5f, 12 C, 11 R abiertas (0 nuevas/levantadas), 5 AT, 6 FO-D, 16 FO-T, 6 RV-D, 12 RV-T, 24 T, 70 celdas, nueve Wayfinder, OAS/KIS v1.3, 39 familias, GMK, Unicode, calibraciones y Q24 parcial preservados. Sin cambios a PM, tests automáticos, motor, contratos, sondas anteriores, CI, dependencias. Sin GUI, exportación de producción, LP-01.5/5g.1, merge, cierre #1/#3, muestras ni contactos. Solo cuatro archivos de reauditoría añadidos. 79 hashes verificados de nuevo. CI documental de salida por ejecutar tras publicación; registrar resultados efectivos en issue #3/PR #4, no modificar el expediente para anticipar éxito.

Siguiente puerta: **ZKS-LP-01.4-CIERRE-FORMAL — formalización documental del cierre de la implementación experimental con las once reservas abiertas y preservación de todas las restricciones, sin iniciar LP-01.5 ni fusionar PR #4.** Requiere autorización separada.
