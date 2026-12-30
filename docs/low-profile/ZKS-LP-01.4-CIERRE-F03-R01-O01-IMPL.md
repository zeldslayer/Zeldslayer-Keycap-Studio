# ZKS-LP-01.4-CIERRE-F03-R01–O01-IMPL

2026-12-30 (Lima). Implementación experimental mínima de las seis decisiones FO-D01–FO-D06 ratificadas; no es cierre formal de LP-01.4. Entrada: HEAD remoto 8691361a0d5873fb21e5999aea84982f7c78c138, copia local da583ed, main 5f 06aabe3baf60de4aca23f69ba4714d2d60ad1c9a, PR #4 draft/open/unmerged; Actions #20 success.

## TDD real (commits locales de trabajo; publicación acumulativa)

| Vertical | RED real | GREEN y evidencia |
|---|---|---|
| O01 tipos/claves | 1 método: 12 fallos y 2 errores de subcaso | 40 PM, 44a58f7 |
| O01 null y región | 2 métodos: 2 errores | 41 PM, ea002d4 |
| F03 procedencia/consistencia | 3 métodos: 6 fallos | 3 métodos dirigidos y luego 42 PM, 04bd572 |
| F03 límites, legado, reevaluación | 7 métodos inicialmente verdes como caracterizaciones | tras cotejo con §3, RED adicional de 1 KeyError para screenshot con m omitido; GREEN 46 PM, 3eb7fc4 |

Tras F03, tres métodos de los 42 fallaron por expectativas métricas positivas todavía declaradas en formato legado. Se enriquecieron exclusivamente las declaraciones positivas en test_profile_closure.py y test_profile_optics.py, sin cambiar las afirmaciones preexistentes. El cambio de oráculo de dos positivos históricos está explícitamente ratificado; no se reescribieron las sondas anteriores.

## Revisión interna en dos ejes

Especificación: se reprodujo un defecto adicional de tipo no textual (array NumPy en kind/unit): 2 fallos y 2 errores incidentales en RED, GREEN 47 PM tras guarda explícita str, 3726952; NumPy ya forma parte del entorno, solo se usa en prueba. Estándares: sin defecto bloqueante; se incorporó caracterización adicional de reevaluación de v2 discordante pese a estado aplicable adulterado, inicialmente verde. No se afirma revisión externa.

## Implementación y matriz

S-P conserva resolve_selection y evaluate_drawing; S-G importa Drawing completo. scaleReference v2 es una unión cerrada, con fuente literal y IDs conocidos; solo admite números int/float finitos sin overflow (no bool). Fraction(str(valor)) compara representaciones decimales disponibles en Python, no mediciones ni precisión física. No se calcula m ausente; screenshot normaliza ausencia a null en applicable, no en history. Editor conserva m omitida. Legado o insuficiencia degrada screenshot accepted a relative y elimina mm aplicable; editor conserva aceptación cualitativa. No se autentica fuente, no se accede a imágenes, no se introduce tolerancia de redondeo. Una declaración fabricada pero consistente puede pasar; no representa certificación.

Variant/surface explícitos null preservan desconocido e inelegibilidad, sin Guard/candidato; región inválida sigue rechazada. Defaults solo por omisión al resolver, claves faltantes al evaluar y tipos inválidos/vacíos se rechazan con ValueError que identifica campo. Strings no catalogados no se normalizan; no hay fallback. Sin cambios al motor.

| FO-T | Evidencia local |
|---|---|
| 01–04 | test_FO_T01_T02_T03_T04_structured_provenance_and_consistency; cinco negativos históricos y dos positivos v2 |
| 05,07 | test_FO_T05_T07_closed_schema_and_literal_provenance; campos ausentes, extras, cruces, fuente literal |
| 06,08 | test_FO_T06_T08_finite_numbers_signed_target_and_no_inference; extremos, cero/signo, ausencia/null |
| 09 | test_FO_T09_legacy_and_status_aggregation_remain_contextual; ambas clases legadas y estados |
| 10 | test_FO_T10_evaluation_recomputes_applicability_and_retains_master; estado manipulado, cambio contexto, valid/outside |
| 11,14,15 | test_FO_T11_T14_T15_null_identity_is_preserved_without_evaluation |
| 12–14 | test_FO_T12_T13_T14_invalid_identity_fails_explicitly_in_both_operations |
| 16 | 39 preexistentes + 8 nuevos = 47 PM; sondas separadas, 5f y CI |

## Verificación local

Entrada 39/39 PM; salida 47/47. 292/292 regresión 5f, 13/13 diagnósticos separados, 29/29 casos no temporales (5+7+17 de tres benchmarks; tiempos descriptivos), 79/79 SHA256 protegidos, pip check sin requisitos rotos. Advertencia anyio del anfitrión en pytest, no dependencia nueva. Reejecución de sonda histórica: entrada 57/62, salida 60/62; las únicas diferencias restantes son los dos positivos legacy, degradados por FO-D03. Sonda sucesora ZKS-LP-01.4-CIERRE-FO-IMPL-SONDAS.py, salida registrada .txt: 62/62, O01 5/5 por separado, 68b9d8e. Ambos negativos y positivos mantienen historia; solo dos declaraciones positivas se enriquecieron. CI de salida se registra en PR #4 e issue #3 tras publicación; no se afirma resultado antes de ejecutarlo.

## Guardas y puerta

12 contratos, 11 reservas abiertas, 5 AT, 24 criterios T existentes, 14 SVG / 70 celdas (28 P/42 B), calibraciones y Q24 parcial sin modificación. Maestro SVG, análisis GEOS y referencia matemática siguen independientes. No adquisición física, certificación, expansión geométrica, nuevas dependencias, GUI o exportación de producción. No fusiones ni inicio LP-01.5/5g.1. Los 16 FO-T son subordinados, no reemplazan T01–T24 ni cierran por sí solos C08/C09; reauditar F03-R01/O01 y suficiencia global antes de cierre formal. Revisión interna, no auditoría externa independiente.
