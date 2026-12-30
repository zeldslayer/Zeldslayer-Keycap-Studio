# ZKS-LP-01.4-CIERRE-F03-R01–O01-PLAN-RAT

Fecha 2026-12-30 (Lima). **Propuesta técnica para ratificación, no ratificada ni implementada.** Autoridad: LP-01.2-CIERRE (C01–C12/R01–R11), LP-01.3-PLAN §2.4, §3.3 y §4 (T03/T17/T18/T19/T23), LP-01.3-CIERRE (AT01–05), calibracion/LEEME, acta de revalidación F01–F03. No añadir obligaciones canónicas ni levantar reservas. Se aplicaron domain-modeling, codebase-design y tdd como planificación; no se crea nuevo seam, modelo canónico, ADR ni prueba canónica antes de aprobación.

## 1. Entrada y objetivo

HEAD remoto 5954bb2d9028f3653a3b7ae7f9a5adbb710a84a4; copia local 4442adb; acta revalidación cotejada exacta. PR #4 draft/open/unmerged; main 5f 06aabe3baf60de4aca23f69ba4714d2d60ad1c9a; Actions #18 success. Reproducción local real previa a edición: 39/39 PM, 292/292 5f, 13/13 diagnósticos, 29/29 casos no temporales, 79/79 hashes, pip check limpio. Sondas históricas 57/62, cinco fallos F03, cinco casos O01 separados. Warning anyio anfitrión, sin nuevas dependencias. F01/F02 conforme probado, T18 parcial y C08/C09 parciales; O01 menor de entrada. 12 contratos, 11 reservas abiertas, 5 AT, 14 SVG/70 celdas (28 P/42 B), 0 ejecución externa; Q24 parcial. Ninguna promoción por CI verde.

El defecto F03-R01 no se reduce a nombres de tipo: `screen`, `pantalla`, `screen width`, `2x`, `DPI 96` combinados con kind métrico infieren accepted/4 a partir de metadatos no métricos. Una lista más larga de sinónimos no garantiza procedencia. Propuesta: unión discriminada cerrada de dos fuentes con datos específicos, trazabilidad a la observación y comprobación aritmética mínima de consistencia, no cálculo geométrico ni autenticación. O01: discrepancia entre resolve_selection y evaluate_drawing de variant/surface.

## 2. Contrato candidato: procedencia métrica declarada v2

S-P mantiene las dos operaciones y campos públicos existentes; se propone una versión de la representación interna al registro `scaleReference`. No nueva base de datos, importador, autenticación, lectura de capturas, adquisición ni adaptador. `measurementMm` conserva su carácter de magnitud declarada, no medida por ZKS. El tipo de observación `method` sigue siendo editor/screenshot, distinto del método de marcado y de la procedencia de medida. Contexto F01/F02 exacto y fuente SVG intactos antes de considerar la escala.

Campos comunes obligatorios de scaleReference v2: `schemaVersion` igual al entero 2 (no bool); `kind` exactamente metric_artifact/editor_dimension; `unit` exactamente mm; `observationSource` identificador textual no vacío, conocido según regla de identificadores existente e igual literalmente a record.source; `targetId` identificador textual conocido de la dimensión/posición observada. El contexto de registro conserva editor/versión/configuración, fecha, hash y observación literal. `observationSource` es vínculo declarativo al mismo registro/vista, no verificación del archivo. `reference` opcional string descriptivo no normativo (si presente, string o null); no confiere validez, no se usa como única prueba, no inferir por palabras. Conjunto cerrado: campos específicos del otro tipo o extras no reconocidos en scaleReference v2 son insuficiencia métrica, no excepción ni mutación histórica. No recorrer ruta/url ni cargar fuente.

| kind | Campos adicionales obligatorios | Interpretación y consistencia declarada |
|---|---|---|
| metric_artifact | artifactId, featureId, referenceLengthMm, referenceSpanPx, targetSpanPx | Identidad de artefacto y segmento de longitud conocida, observado en la **misma vista** que objetivo; longitud >0 mm, span referencia >0 px, span objetivo finito (puede ser 0 o firmado para desplazamiento declarado). Comprobar m*referenceSpanPx = targetSpanPx*referenceLengthMm; sin inferir a partir de DPI, zoom, tamaño SVG nominal o solo pantalla. |
| editor_dimension | editorFieldId, reportedValueMm | Identificador del campo/lectura explícita de dimensión o posición del editor en mm referido al targetId; valor finito (puede ser 0 o firmado). Comprobar m = reportedValueMm; no confundir tamaño de viewport con dimensión reportada. |

Identificadores específicos: strings no vacíos y conocidos según reglas de LP-01.4, igualdad literal donde aplica. Números: int/float reales finitos representables sin overflow, excluidos bool, strings numéricos, NaN/inf y magnitudes no representables; degradar, no excepción incidental. Para las igualdades usar significado decimal de números declarados (representación decimal de entrada disponible en Python, no bits de float) y aritmética racional exacta en biblioteca estándar; no introducir tolerancia arbitraria ni dependencia. La igualdad es **consistencia de declaraciones**, no precisión del instrumento ni medida de imagen. Ejemplo 4*180=120*6, 4 mm consistente. Si hay redondeo discordante, conservar literal y degradar hasta aclaración; no introducir tolerancia de fabricación. No calcular m si falta ni sustituir m por el valor de lectura. Si m ausente/null y estructura suficiente, no inventar mm; conservar observación cualitativa; si m presente pero inválido/discordante, insuficiencia métrica.

Ejemplos v2 sintéticos (no medidas de proveedor):
```json
{"schemaVersion":2,"kind":"metric_artifact","unit":"mm","observationSource":"capture-01","targetId":"art-width","artifactId":"ruler-01","featureId":"span-6mm","referenceLengthMm":6,"referenceSpanPx":180,"targetSpanPx":120}
```
Con record.source=capture-01, method=screenshot, measurementMm=4 y contexto exacto: accepted/4. Con m=5: relative/null. No acceso a imagen ni inferencia de escala.
```json
{"schemaVersion":2,"kind":"editor_dimension","unit":"mm","observationSource":"editor-readout-01","targetId":"art-width","editorFieldId":"reported-width-mm","reportedValueMm":4}
```
Con record.source=editor-readout-01, method=editor o screenshot que registra esa lectura explícita, m=4: accepted/4 en su contexto. Con reportedValueMm=6 y m=4: discordancia. Un texto 'screen' no pasa por declararse kind: faltan los datos de la fuente. Un declarante puede inventar estructura/medidas; no se garantiza autenticidad ni detección semántica universal de etiquetas, ni se presume acceso a una fuente.

## 3. Estados y compatibilidad

| Situación en contexto aplicable | Observación screenshot accepted | Observación editor accepted | Historial |
|---|---|---|---|
| v2 completa + m válido y consistente | accepted/m | accepted/m | Literal |
| v2 completa + m ausente o null | accepted/null (no medida inventada) | accepted/null o campo ausente como entrada | Literal |
| Legacy (sin v2), v2 incompleta, clase no métrica, fuente discordante o m inválido/discordante | relative/null | accepted cualitativo, m null si presente | Literal |
| rejected/relative/inconclusive con procedencia insuficiente | Estado original, m null si presente (screenshot explicita null) | Estado original, m null si presente | Literal |
| Identidad incompleta/cambiada F01/F02 | no aplicable, unverified si ningún otro registro | Igual | Literal |

Con evidencia métrica suficiente, estados rejected/relative/inconclusive se conservan, sin ascenso ni nuevo m. Agregación existente por estados se conserva y no se eleva calibrationStatus, evidencia física ni productionAllowed. No mezclar rechazo en otro contexto, ni etiquetar desconocido como rechazo. Aplicar al resolver y al reevaluar Drawing, no fiarse de status mutable. Datos v1/legado completos pero sin estructura nueva **pierden aplicabilidad métrica, no la observación histórica**: sin migración automática, inferencia o modificación de registros. Una reobservación o nueva declaración explícita v2 puede agregarse como nuevo registro. Se preserva escala nominal del maestro, separación GEOS/ref matemática y prohibición de producción.

Dos positivos originales de las 62 sondas llevan schema legado (sin v2) y esperaban accepted/4. No reescribir archivo histórico ni fingir 62/62 con el mismo oráculo anterior. Si se aprueba esta semántica, reproceso histórico esperado (no ejecutado aún) = 60/62, dos diferencias positivas intencionales; preservar los 5 negativos como entradas idénticas. Sonda sucesora 62/62 esperada con solo los dos positivos enriquecidos a v2, y añadir pruebas explícitas de degradación histórica, sin modificar afirmaciones de los tests válidos. Los fixtures positivos canónicos que reclaman mm deben declarar la información v2; los de aceptación digital sin medida no requieren modificar su resultado. Registros antiguos quedan intactos.

## 4. O01 — identidad de variante/superficie

Scope exclusivo de variant/surface (sin retocar errores de profileId, optical, regiones, Drawing o dependencias). Omitir parámetros en resolve conserva defaults 1u-standard/top; null explícito no es omisión. Se propone aceptar null genuino en ambas operaciones, conservarlo literal y no aplicar selección geométrica/evidencia incompleta; si se aporta región, validar región según contrato actual y devolver containment=null/selection_ineligible, no candidato, sin fallback (region_absent si no región). No añadir estado geométrico ni forzar certificar correspondencia. Con variante null, variantStatus=not_in_catalogue; con variante conocida/superficie null, informational; estos rótulos describen catálogo, no elegibilidad. String no vacío (incluidos identificadores no catalogados) conserva valor literal sin coerción/trim; desconocido informativo/inaplicable según reglas existentes; solo 1u-standard/top habilita borrador. String vacío o compuesto solo de espacios y cualquier tipo distinto de str/null (bool, int, float, list, dict, etc.) => ValueError explícito que identifique variant o surface, antes de catálogo/Guard. evaluate exige presencia de ambas claves explícitas (ausencia no se convierte en null/default) y verifica draftEligible/identidad consistente como hoy. Null en campos opcionales de contexto mantiene semántica anterior. No captura genérica de errores; no TypeError accidental para estos dos campos.

Cinco casos históricos: variant=None → not_in_catalogue sin evaluación; surface=None → informational sin evaluación; variant=2, variant=[], surface=2 → ValueError homogéneo desde resolve y frente a selección manipulada en evaluate. Para estos últimos no puede existir selección válida derivada de resolve; usar copia de selección admitida con valor cambiado en prueba de evaluate. Casos adicionales vacío/blancos, bool, dict, omisión vs null, string desconocido, claves faltantes y draftEligible falsificado. Geometría inválida sigue rechazada incluso si selección no elegible, según condición ya vigente.

## 5. Matriz de aceptación candidata (no tests ejecutados)

Seams acordados S-P resolve_selection/evaluate_drawing para comportamiento y S-G import_svg para Drawing completo; S-D controles documentales/CI. Ninguna prueba de helpers privados. RED/GREEN por vertical, sin generalizar nuevo motor, jamás nuevos RED ficticios. Tabla de 16 criterios subordinados a T03/T17/T18/T19/T23 (no renumerar T01–T24).

| ID | Linaje | Escenario/oráculo literal | Resultado esperado |
|---|---|---|---|
| FO-T01 | F03/T18/C08,C09 | Cinco entradas residual sin v2, mismas 4 mm, fuente de pantalla/ampliación/DPI | relative/null las cinco, historial intacto |
| FO-T02 | F03/T18 | Artefacto v2 6 mm, 180 px, objetivo 120 px, m4 | accepted/4, sin inferir desde píxeles solos |
| FO-T03 | F03/T18 | Lectura editor v2 campo width, valor 4, m4, editor y screenshot | accepted/4 |
| FO-T04 | F03/T18 | Mismo artefacto m5, lectura 6 m4, misma etiqueta kind | discrepancia: relative/null screenshot, editor accepted cualitativo/null |
| FO-T05 | F03/T18 | Campo requerido ausente, tipo incompatible, versión bool/otra, unidad px, extra/mezcla de clases | insuficiencia métrica, historial literal y no excepción incidental de escala |
| FO-T06 | F03/T18 | referenceLengthMm/refSpan 0, negativos, inf/NaN, bool/string, numéricos extremos; target/lectura 0 o firmado consistente | insuficientes los inválidos; cero/signo declarado válido para objetivo |
| FO-T07 | F03/T18 | observationSource no coincide literal con record.source o ID faltante/desconocido | no mm aplicable, no inventar referencia |
| FO-T08 | F03/T18 | m omitido/null; m no finito/bool/cadena; lectura válida no implica m | no inventar mm; comparar regla de estados |
| FO-T09 | F03/T18/C09 | Legacy 2 positivos sin v2; negativa contextual y mezcla/reordenación estados | legacy degradado, registro intacto; estados preservados, agregación existente |
| FO-T10 | F03/T17,T19 | cambiar identidad, reevaluar Drawing; estado digital falsificado, región valid/outside | recomputar aplicabilidad, preservar SVG y evidencia física/producción |
| FO-T11 | O01/T03 | variant=None y surface=None por separado; región explícita válida | identidad null preservada, ineligible, containment null sin candidato |
| FO-T12 | O01/T03 | variant=2/list y surface=2, tipos inválidos adicionales por ambas operaciones | ValueError explícito de campo, sin evaluar geométricamente |
| FO-T13 | O01/T03 | variante/superficie vacías/blancos; identificador no catalogado no vacío | error explícito vs información/inaplicabilidad sin fallback |
| FO-T14 | O01/T03,T19 | omisión resolve vs null explícito; clave faltante en evaluate o draftEligible adulterado | defaults solo al omitir en resolve, error para selección inconsistente |
| FO-T15 | O01/T03,T20 | variante o superficie null, región inválida | rechazo de región se conserva; región ausente no evaluada |
| FO-T16 | T23 | 39 pruebas preexistentes (fixtures enriquecidos solo cuando expresan mm), sondas original y sucesora, 292/13/29/79 y 4 CI | expectativas sucesoras ratificadas; sin regresión protegida ni expansión |

## 6. Decisiones propuestas para ratificación

| ID | Decisión candidata recomendada | Elección/impacto |
|---|---|---|
| FO-D01 | Adoptar scaleReference v2 como unión cerrada de dos procedencias, con IDs y fuente del registro vinculados | Sí recomendado; rechazar etiqueta kind aislada; formato anterior solo histórico |
| FO-D02 | Aceptar reglas aritméticas exactas de consistencia declarativa y tipos finitos (sin tolerancia ni cálculo de m ausente) | Sí recomendado; conserva 0/signo del objetivo, discrepancia por redondeo se degrada conservadoramente; no certifica medida |
| FO-D03 | Conservar historial íntegro, legacy queda relativo/null para screenshot o editor cualitativo; rechazo y no aplicabilidad no se convierten en aceptación | Sí recomendado; dos positivos anteriores cambian por contrato de procedencia, no por debilitar prueba |
| FO-D04 | En O01, null explícito legítimo se mantiene como desconocido/no elegible en ambas operaciones; defaults solo ante omisión de resolve | Sí recomendado; sin Guard de selección desconocida, validar región inválida como vigente |
| FO-D05 | Tipos inválidos y strings vacíos/blancos variant/surface: ValueError homogéneo explícito; strings no vacíos desconocidos informativos/inaplicables; claves ausentes de selección inválidas | Sí recomendado; limitar a variant/surface, no cambiar errores ajenos |
| FO-D06 | Ratificar FO-T01–FO-T16, seams S-P/S-G/S-D, prueba sucesora y puerta de implementación posterior | Sí recomendado; no autoriza código ahora ni altera los 24 criterios fuente |

Alternativas consideradas: ampliar lista de palabras (delta mínimo pero no elimina dependencia textual); crear calibrador/lector/autenticador de capturas (fuera de alcance); v2 declarativa (recomendada, coste de nuevos campos y fixtures, rechazo conservador y migración sin inferencia). No se cambia una decisión previa ratificada: ésta es especificación subordinada para corregir suficiencia, pendiente de aceptación del titular. No registrar ratificación tácita. No iniciar implementación, LP-01.5/5g.1 ni fusionar. La siguiente puerta depende de seis respuestas explícitas; después acta de ratificación, RED/GREEN dirigido y reauditoría antes de cierre formal. CI de salida documental a verificar en #3/#4; no constituye ratificación ni Green de corrección.
