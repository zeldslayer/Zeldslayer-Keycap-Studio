# ZKS-LP-01.4-CIERRE-FO-RV01-IMPL

Fecha 2026-12-30 (Lima). Implementación experimental mínima autorizada por el titular. No constituye reauditoría integral ni cierre formal de LP-01.4.

## 1. Autoridad y entrada

Plan ratificado: [RV01-PLAN-RAT](ZKS-LP-01.4-CIERRE-FO-RV01-PLAN-RAT.md) y [acta de seis Sí](ZKS-LP-01.4-CIERRE-FO-RV01-PLAN-RAT-CIERRE.md). RV-D01–06 y RV-T01–12 intactos. HEAD remoto de entrada cafdd7d1c21d297c0879b6da0b7e804e50d8f2b4; local 3a7eb545978e446fc8d7ce1771b022c09819ccc7, cotejo 4/4 blobs (PM, manifiesto, plan, acta). PR #4 draft/open/unmerged, base main 5f 06aabe3baf60de4aca23f69ba4714d2d60ad1c9a. Actions #24, 52746223711, completed/success. Reproducción local de entrada: 47 PM, 292 motor, 13 diagnósticos, 29 casos no temporales, 79 hashes, pip check limpio; sonda FO 89/94, cinco incompatibilidades de identidad demostradas. Python local 3.12.16/Linux; Shapely 2.2.0, GEOS 3.14.1, NumPy 2.6.0, pytest 9.2.0. Warning anyio preexistente del anfitrión.

## 2. TDD y alcance

Seams ya ratificados: S-P resolve_selection/evaluate_drawing y S-G import_svg; Drawing completo, región explícita. Referencia independiente: registros sintéticos literales con hash derivado del SVG original y medición declarada 4 mm; no construir registro a partir del resultado de PM. No mocks privados. Una función privada compartida compara tipos por dominio antes de igualdad de diccionarios; se mantienen completitud, claves, historial, estados, procedencia v2 y errores externos. No hay cambio de interfaz, dependencia, formato, geometría, tolerancia o normalización.

| Vertical | RED real (subcasos) | GREEN observado |
|---|---|---|
| 1 RV-T01–02 | 1 método: 4 fallos (igualdad bool/int/float) y 2 errores (array ambiguo) | 1/1 |
| 2 RV-T03–04 | 2 métodos: 3 fallos (bool por eje y np.int64), 1 error (array) | 2/2 |
| 3 RV-T05–08 | 5 métodos: 19 errores de comparación (arrays en cada campo textual) | 5/5 |
| Guardas RV-T09–11 | 3 métodos añadidos tras verticales: pasan inicialmente, caracterizaciones | 8/8 total |

Los fallos/errores de subcasos no equivalen al número de tests. Los cinco originales de la sonda son un conjunto separado, preservado íntegro. En vertical 3, mezcla de estados y recalculado/Guard pasaban ya con las dos primeras correcciones; no se les atribuye RED ficticio. Sin refactor ni migración.

## 3. Trazabilidad dirigida

| Criterio | Evidencia pública añadida / existente | Disposición local |
|---|---|---|
| RV-T01–02 | test_RV_T01_T02_mask_requires_boolean_identity | bool genuino conserva observación, números/arrays/null/opuesto excluidos |
| RV-T03–04 | test_RV_T03_T04_pitch_requires_positive_finite_real_tuple | equivalencia exacta int/float, orden, tupla/null; bool, extremos, inf/nan, contenedores y escalares NumPy excluidos |
| RV-T05 | test_RV_T05_literal_text_keys_and_complete_context | 19 campos textuales, claves exactas, literalidad, desconocidos, reordenamiento |
| RV-T06 | test_RV_T06_only_applicable_records_in_aggregate | cuatro estados históricos excluidos sin mutar; estados legítimos y agregación preservados |
| RV-T07–08 | test_RV_T07_T08_recompute_and_guard_independence | v2 válida no vence identidad inválida, historial y resultados manipulados, pitch reconstruido, Guard válido/fuera/sin región, SVG y bloqueos preservados |
| RV-T09 | test_RV_T09_existing_invalid_input_errors | región/Drawing inválidos, variante/superficie e identidad óptica inválidas, errores previos |
| RV-T10 | test_RV_T10_invalid_record_envelope_and_status_still_raise | ValueError previo para envoltorio/contexto/status |
| RV-T11 | test_RV_T11_all_combinations_and_compatible_methods | cinco combinaciones, siete pares técnica/combinación, ambos métodos; 14 pares, escala válida y ausente |
| RV-T12 | regresión y sondas de §4, CI posterior a publicación | local conforme; CI remota debe confirmarse |

## 4. Regresión local de salida

| Control | Entrada | Salida |
|---|---:|---:|
| PM automático | 47/47 | 55/55 (8 nuevos métodos) |
| Motor 5f | 292/292 | 292/292 |
| Diagnósticos separados | 13/13 | 13/13 |
| Benchmarks (5+7+17, no tiempos) | 29/29 | 29/29 |
| Manifiesto de base | 79/79 | 79/79 |
| pip check | limpio | limpio |
| Sonda histórica F01–F03 | 60/62 | 60/62 (2 positivos legacy degradados intencionalmente) |
| Sonda FO sucesora | 62/62 | 62/62 |
| O01 sucesora | 5/5 | 5/5 |
| Sonda FO-revalidación total | 89/94 | 94/94 |
| Desglose FO métrica / O01 / identidad | 80/80, 4/4, 5/10 | 80/80, 4/4, 10/10 |

No combinar estos denominadores: los diagnósticos, benchmark y sondas no son pruebas automáticas acumuladas del motor. CI existente ejecuta las pruebas automáticas, no las sondas manuales; no se afirma su ejecución remota. No certificación de tiempos.

## 5. Preservación y puerta siguiente

No editar ni renumerar las matrices previas. Se preservan base 5f y 79 hashes, 12 contratos, 11 reservas abiertas, 5 AT, 24 T, 6 FO-D, 16 FO-T, las 6 RV-D y 12 RV-T, 70 celdas (14 SVG; 28 P/42 B), nueve Wayfinder, OAS/KIS v1.3, GMK, 39 familias, Unicode, calibraciones, Q24 parcial. C08/C09, T17 y FO-T10 conservan disposición de suficiencia de entrada hasta la reauditoría. Ninguna observación física añadida, no certificación industrial, no auditoría externa independiente, sin GUI, producción, nueva capacidad, cierre de issues #1/#3, LP-01.5/5g.1 ni merge del PR #4. Próxima puerta: FO-RV01-REVALIDACIÓN integral previa a cualquier cierre formal.

## 6. Revisión de código (dos ejes)

Revisión paralela interna con contextos nuevos, conforme a code-review, entre 3a7eb54 y b1cc1b4. No constituye auditoría externa.

- **Spec:** 0 defectos funcionales o de alcance; 2 observaciones de cobertura (snapshot previo de entradas; positivo de lista pública que retorna tupla) y RV-T12 sujeto a evidencias ejecutadas. Se fortalecieron las dos caracterizaciones sin cambios al código de producción; snapshot previo de historial y argumentos en ambos seams, positivo de lista explícito. 55/55 PM tras ajuste. No nuevo RED: pasan de entrada.
- **Standards:** 0 infracciones documentales; observaciones menores de legibilidad de fixture posicional y snapshot (resuelto en parte con argumentos nombrados y snapshots). Se mantiene fixture local de tupla y validación de pitch separada de _layout_pitch por semánticas ratificadas distintas; unificarlas alteraría el alcance. Sin bloqueo. git diff --check limpio.

Total: 0 defectos funcionales / 0 infracciones normativas; observaciones de cobertura atendidas, recomendaciones de legibilidad no bloqueantes. Se registra CI efectiva por comentario de PR #4 e issue #3, vinculada al SHA publicado; no se anticipa resultado remoto.
