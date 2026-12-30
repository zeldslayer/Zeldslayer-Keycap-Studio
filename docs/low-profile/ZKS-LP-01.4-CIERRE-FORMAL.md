# ZKS-LP-01.4-CIERRE-FORMAL — Cierre documental de la implementación experimental MBK/LPF

Fecha: 2026-12-30 (Lima). **LP-01.4 CERRADA documentalmente en alcance experimental, con 11 reservas abiertas.** No es release, aceptación fabril, validación física ni cierre del programa LP. Se materializa la decisión de procedencia de [FO-RV01-REVALIDACIÓN](ZKS-LP-01.4-CIERRE-FO-RV01-REVALIDACION.md) y la autorización expresa del titular en este corte: «ZKS-LP-01.4-CIERRE-FORMAL — Formalización del cierre documental de la implementación experimental MBK y LPF, consolidación de V1–V5 y sus correcciones, conciliación definitiva de las 64 unidades revalidadas y preservación de la base 5f, los doce contratos y las once reservas abiertas, sin iniciar LP-01.5 ni fusionar el PR #4.»

## 1. PQA de entrada y autoridad

- PR #4 draft/open/unmerged; HEAD remoto 2f48fdca4511b6de1beae92a518da6b21e484d37, copia local c794fe1; main 5f 06aabe3baf60de4aca23f69ba4714d2d60ad1c9a. Comparación remota con 5f: 20 commits, 43 archivos (42 añadidos y workflow CI modificado previamente, 4 adiciones/0 eliminaciones). Corrección de recuento documental de la reauditoría: a 8ee5381 había 39 archivos acumulados, no 40; 2f48fdc añade cuatro. El texto histórico no se reescribe. No afecta a controles, oráculos, código ni dictamen.
- 24 blobs relevantes cotejados (23 exactos; LP-01.2-CIERRE.md conserva discrepancia de espacio final preexistente, equivalencia textual verificada en reauditoría, autoridad remota, no modificar). Incluye cinco actas V1–V5, informes de corrección/revalidación, ratificaciones, módulo PM, manifiesto, workflow y expediente RV01 completo. SHA256 manifiesto 5914baac0819ed799e8aeb95b85cf0bd667046e9c4995cf32f58f18a6c5d0961. Sin cambio a motor, código, suites, fuentes, contratos ni dependencias.
- Actions [#26](https://github.com/zeldslayer/Zeldslayer-Keycap-Studio/actions/runs/52750953526), completed/success, cuatro logs nuevamente cotejados: 55 PM, 292 regresión, 13 diagnósticos, 29 benchmark no temporales, 79 hashes, pip check limpio en cada job.
- Reproducción local real antes de formalizar: mismos recuentos; 137 resultados de la sonda nueva reproducidos byte por byte respecto del informe publicado. Python local 3.12.16/Linux, Shapely 2.2.0, GEOS 3.14.1, NumPy 2.6.0, pytest 9.2.0. Aviso de anyio anfitrión preexistente; no certificar latencias.
- Cotejo de IDs y fuentes: 12 LP-C ratificados, 11 LP-R abiertas, 5 LP-AT ratificadas, 6 FO-D ratificadas, 16 FO-T, 6 RV-D ratificadas, 12 RV-T, 24 T únicos/contiguos. 132 pares posibles C/R cotejados bilateralmente (74 relaciones positivas, 58 ausencias de relación, 0 discrepancias), 24/24 vínculos directos T→C/R iguales a plan fuente. 14 SVG originales presentes y protegidos; 70 celdas (28 P, de ellas 2 máscara; 42 B), 0 observaciones externas registradas. No se adquieren evidencias.

## 2. Consolidación de las cinco verticales y correcciones

| Corte y autoridad | Alcance consolidado | Métodos PM acumulados históricos | Disposición formal |
|---|---|---:|---|
| [V1](ZKS-LP-01.4-V1.md) | T01/T04; 5 combinaciones y stock/custom/editor/físico, variante informativa | 4 | Cierre experimental |
| [V2](ZKS-LP-01.4-V2.md) | T02/T03/T05/T20/T21; dimensión, pitch y nulos, rechazo de región | 9 | Cierre experimental |
| [V3](ZKS-LP-01.4-V3.md) | T06–T09/T12–T14/T24; Drawing completo, Guard y región explícita, correspondencia separada | 18 | Cierre experimental |
| [V4](ZKS-LP-01.4-V4.md) | T10/T11; maestro/offsets y reposicionamiento autorizado existente | 24 | Cierre experimental |
| [V5](ZKS-LP-01.4-V5.md) | T15–T19; óptica, contexto, evidencia y bloqueo | 31 | Cierre experimental con correcciones sucesoras |
| [F01–F03](ZKS-LP-01.4-CIERRE-F01-F03-IMPL.md), [revalidación](ZKS-LP-01.4-CIERRE-F01-F03-REVALIDACION.md) | Método de marcado separado, identidad conocida, procedencia métrica conservadora; residual F03-R01 y O01 transferidos | 39 | Correcciones iniciales preservadas |
| [F03-R01/O01](ZKS-LP-01.4-CIERRE-F03-R01-O01-IMPL.md), [revalidación](ZKS-LP-01.4-CIERRE-F03-R01-O01-REVALIDACION.md) | Procedencia estructurada v2, consistencia declarativa exacta y dominio homogéneo de entradas; residual FO-RV01 transferido | 47 | Correcciones revalidadas |
| [FO-RV01](ZKS-LP-01.4-CIERRE-FO-RV01-IMPL.md), [revalidación](ZKS-LP-01.4-CIERRE-FO-RV01-REVALIDACION.md) | Compatibilidad contextual tipada de 21 campos, sin atribución por igualdad accidental | 55 | Corrección revalidada y cerrada experimentalmente |

T22/T23 transversales: matriz, preservación y CI conforme. No renumerar ni redefinir TDD histórico. Las actas y oráculos previos permanecen inmutables, sus estados históricos se conservan; este acto registra la disposición sucesora. No nuevo RED/GREEN, no nueva revisión funcional ni nuevos tests. Se incorporan los resultados de los dos ejes de revisión interna del corte RV01 (Spec 0 defectos materiales y 0 scope creep; Standards 0 infracciones, heurísticas menores no bloqueantes); no afirmar auditoría externa independiente.

## 3. Cierre de las 64 unidades y reservas

[TRAZA-FORMAL](ZKS-LP-01.4-CIERRE-FORMAL-TRAZA.tsv): 64 filas, preservadas las siete columnas fuente de la matriz revalidada (igualdad íntegra de filas y encabezado en esas columnas, no nueva numeración). Se añaden exclusivamente disposición formal y límite de alcance. Los 64 criterios/oráculos/linajes fueron cotejados contra fuentes ratificadas o trazas normativas, sin cambio literal.

| Grupo | Unidades | Disposición |
|---|---:|---|
| RV-D01–06 | 6/6 | Ratificadas, implementadas, revalidadas y cierre documental |
| RV-T01–12 | 12/12 | Conforme experimental |
| FO-T01–16 | 16/16 | Conforme experimental, incluido FO-T10 |
| T01–24 | 24/24 | Conforme experimental, incluido T17 |
| LP-C06–11 | 6/6 | Conforme experimental, incluidos C08/C09 |
| Total explícito | 64/64 | Cierre documental experimental |

FO-D01–06 permanecen 6/6 ratificadas y conformes por referencia a FO-T01–16; no incrementar denominador. LP-C01–05 y C12 preservados, no convertidos en certificación de manufactura ni nueva capacidad. Los 12 contratos siguen ratificados: su significado y relaciones están intactos. Q24 continúa parcial sin demostración de alcanzabilidad natural.

[RESERVAS-FORMAL](ZKS-LP-01.4-CIERRE-FORMAL-RESERVAS.tsv): reproducción de las seis columnas originales de LP-01.2-CIERRE y una de situación al cierre, solo constatación de continuidad. Las once reservas se mantienen abiertas, 0 nuevas, 0 levantadas, 0 descartadas. No sustituir observación de diseño por evidencia de proveedor; no inferir holgura, top, tolerancias, iluminación, disponibilidad custom ni interoperabilidad. No convertir 28 P candidatas en calibraciones ejecutadas; 42 B siguen bloqueadas. Ningún contacto, muestra, pedido ni importación externa.

## 4. Evidencia de salida reproducida

| Control | Local | CI entrada #26 (cada job) |
|---|---:|---:|
| PM | 55/55 | 55/55 |
| Motor 5f | 292/292 | 292/292 |
| Diagnósticos separados | 13/13 | 13/13 |
| Benchmarks no temporales | 29/29 | 29/29 |
| Hashes | 79/79 | 79/79 |
| pip check | limpio | limpio |
| F01–F03 histórica | 60/62, 2 legacy intencionales | no ejecutada |
| FO sucesora/O01 | 62/62 y 5/5 | no ejecutadas |
| FO original revalidación | 94/94 (80+4+10) | no ejecutada |
| RV01 complementaria | 137/137, salida idéntica | no ejecutada |

Los denominadores de criterios, tests, diagnósticos, benchmarks y sondas son distintos; no sumarlos como tests. Diferencia legacy se conserva sin redefinir oráculos. No prolongar pruebas exploratorias no persistidas como denominador oficial. No prometer cobertura universal de clases hostiles Python ni autenticar evidencia declarada. Reproducción desde raíz con entorno existente: PYTHONPATH=motor:. (PowerShell motor;.), python ci/check_baseline.py, python -m unittest discover -s profile_tests -v, python ci/run_audit.py, scripts históricos y RV01 existentes bajo docs/low-profile. No dependencias nuevas.

## 5. Acto de cierre y frontera

LP-01.4 queda **cerrada documentalmente con reservas en el alcance de implementación experimental ratificado**. F01/F02/F03, F03-R01/O01 y FO-RV01 no presentan bloqueantes residuales en el alcance examinado; se conserva su linaje y limitaciones. Esta decisión no implica cierre de la cuestión #3, integración en main, publicación de release/tag, habilitación productiva ni aceptación por fabricante. Sin tareas de LP-01.5 iniciadas o autorizadas; 5g.1 sigue suspendido. No fusionar PR #4, cerrar issues #1/#3, lanzar GUI ni exportación productiva. Preservar nueve Wayfinder, OAS/KIS v1.3, GMK, 39 familias, Unicode, calibraciones, maestro SVG/GEOS/referencia matemática independientes y Q24 parcial. Ningún dato físico nuevo.

PQA de salida: solo tres archivos documentales añadidos (acta, traza y reservas), cotejo remoto/local exacto y CI de salida a registrar tras publicación en PR #4/issue #3, sin anticipar resultado ni modificar el pasado. Si falla la puerta de salida, no declarar publicación validada y documentar bloqueo. Próxima puerta **LP-01.5 — planificación de conciliación y retorno a la rama v2.7**, exclusivamente por autorización separada, sin adelantar 5g.1.
