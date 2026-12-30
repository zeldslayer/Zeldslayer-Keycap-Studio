# ZKS-LP-01.4-CIERRE-FO-RV01-PLAN-RAT

Fecha 2026-12-30 (Lima). **Propuesta para ratificación explícita, no ratificada, no implementada.** Alcance: identidad contextual tipada del registro histórico de evidencia, subordinada a C06/C08/C09/C11, T17, FO-T10, FO-D01–06 y LP-AT01–05. No nuevo contrato/reserva canónica, sin cierre integral.

## 1. Autoridad y preflight

- HEAD remoto f69a1461bc1fb5b9b2383bd117d62a40d642089a, copia local 62d4f99; base main 5f 06aabe3baf60de4aca23f69ba4714d2d60ad1c9a. PR #4 draft/open/unmerged. Cotejo 8/8 blobs relevantes (módulo PM, acta revalidación, sonda/resultados, dos trazas, plan FO, manifiesto). Autoridad: LP-01.2-CIERRE, LP-01.3-PLAN §§2.4,3.3,4, FO-PLAN-RAT §§2–5 y FO-PLAN-RAT-CIERRE, FO-REVALIDACION.
- Actions #22 success, logs de cuatro jobs cotejados: 47/47 PM, 292/292 5f, 13/13 diagnósticos, 29/29 casos no temporales (5+7+17), 79/79 hashes, pip check limpio. Reproducción local real antes de edición: mismas cifras; warning anyio de anfitrión. Sonda histórica 60/62 (dos positivos legacy intencionales), sucesora 62/62 y O01 5/5, FO nuevos 89/94 (80/80 métricos, 4/4 O01, 5/10 identidad); las cinco discrepancias coinciden con FO-RV01. No nuevo RED/GREEN, sin nuevos tests ni cambio de código. No se certifican latencias ni mediciones.
- 12 contratos, 11 reservas abiertas, 5 AT, 24 T, 6 FO-D, 16 FO-T y 70 celdas (14 SVG; 28 P/42 B), 0 observación externa registrada; estados de suficiencia de entrada: T17 y FO-T10 parciales, C08/C09 parciales. F03-R01/O01 conformes dirigidos. Q24 parcial. Sin levantar reservas ni promover cierre.
- Se consultaron domain-modeling, codebase-design y tdd para diseño; S-P resolve_selection/evaluate_drawing, S-G import_svg/assess_containment y S-D documental/CI son los seams ya ratificados. No añadir interfaz, modelo canónico, GLOSSARY/ADR antes de una decisión de dominio ratificada.

## 2. Definición de dominio y causa

**Identidad de selección:** valores que delimitan la observación dentro de una combinación y configuración concretas. **Identidad histórica:** declaración registrada en record.context, distinta de la selección y del resultado aplicable. **Compatibilidad contextual tipada:** identidad completa según reglas ya existentes + coincidencia de todos los campos con tipos semánticamente admitidos. **No aplicable:** un registro existe y se preserva, pero no se atribuye a la selección actual; no significa rechazo observado, falsedad, ni falta industrial. **Procedencia métrica:** contrato v2 separado, que solo se considera después de atribución contextual. **Estado agregado:** resultado exclusivamente sobre observaciones aplicables; unverified si ninguna califica.

Causa localizada: zks_profiles.py en _digital_evidence usa igualdad Python de diccionarios; True==1==1.0, False==0==0.0, también dentro de tuplas. Los cinco contraejemplos se reprodujeron en ambas operaciones públicas; también en código anterior da583ed con registro cualitativo. No es regresión v2 ni problema de Guard. No autenticar observaciones ni ampliar a un modelo de persistencia.

Alternativas: A) comparar tipos exactos recursivamente para todos los datos (rechazaría equivalencias legítimas int/float y podría ampliar compatibilidad de contenedores sin decisión); B) comparar por semántica de los 21 campos existentes en un solo mecanismo de aplicabilidad, antes de métrica (recomendada); C) nuevo esquema, migración o normalización de todo historial (no justificado, impacto mayor). Elegir B: localidad, profundidad de Profile Manager, preservación de las dos interfaces. No exponer helper ni añadir adaptadores.

## 3. Contrato candidato de identidad: 21 campos existentes

No se añade, renombra ni elimina un campo. El conjunto de claves de record.context debe coincidir exactamente con el de identidad de selección; orden de claves irrelevante, ausencia no equivale a null, extra no se descarta. No rellenar ni recortar historia. Validar la compatibilidad de tipos de los valores comparados antes de su igualdad (incluido el lado de selección reconstruido al reevaluar si fue adulterado). Mantener sin cambios las reglas actuales de completitud y contexto conocido, restricciones de tipo en entradas públicas y elegibilidad geométrica. No inferir orientación, pitch, técnica o confirmación.

| Grupo | Campos (21 en total) | Tipo y equivalencia propuesta |
|---|---|---|
| Identificadores de contexto (9) | provider, channel, material, mold, revision, editor, editorVersion, editorConfiguration, markingMethod | string o null según representación existente; igualdad textual literal, sin casefold/trim/coerción; completitud y marcadores desconocidos existentes gobiernan aplicabilidad |
| Identidad de combinación (5) | profileId, profile, process, variant, surface | texto o null solo según reglas existentes; igualdad literal; ninguna herencia o interpretación de variante no catalogada |
| Contexto de diseño (3) | orientation, sourceSha256, intent | string o null según representación existente; hash exacto derivado del maestro; no añadir formato ni calcular a partir de otro SVG |
| Óptica contextual (2) | led, polarity | string o null según reglas vigentes; null solo coincide con null; conservar obligatoriedad por proceso |
| Confirmación (1) | confirmMask | bool genuino (type is bool), o null en identidad incompleta donde ya existe; True/False no equivalen a 1/0, 1.0/0.0, cadenas, arrays u otro tipo; null no equivale a False ni promueve completitud |
| Pitch (1) | layoutPitchMm | null o tupla existente (X,Y) de longitud 2, ambos int/float incorporados reales, finitos y positivos; bool excluido, overflow degrada; equivalencia numérica exacta por eje entre int y float permitidos; mantener orden; sin tolerancia, string o coerción |

Se preserva la regla de texto existente (string, no conversiones), y no se promete resistencia universal frente a clases Python hostiles con operadores sobrecargados; no ampliar a objetos arbitrarios. Comparar primero dominios compatibles, no aplicar igualdad de contenedores a arrays/tipos inválidos que puedan producir valores ambiguos. Los tipos NumPy numéricos no amplían la clase int/float genuinos ya aprobada. La lista en el argumento layout_pitch_mm de resolve sigue admitida por la interfaz actual y retorna tupla; una lista histórica no equivale a tupla, tal como antes. No convertir list a tuple en historial, no introducir roundtrip JSON ni serializador nuevo. Magnitudes comparadas con igualdad numérica existente de valores int/float admitidos (17=17.0; valor adyacente distinto); la aritmética decimal racional de mediciones v2 no se reutiliza para pitch. No imponer precisión ni tolerancia de fabricación. Números extremos no representables degradan, no excepción incidental de comparación del registro.

## 4. Disposición de datos y errores

| Situación | Resultado candidato |
|---|---|
| Registro dict con context dict, claves y tipos completos compatibles y coincidencia literal/numérica admisible | continuar reglas existentes de fuente, observación, fecha, method, status y procedencia v2; no asegurar aceptación |
| Context dict con campo incompatible, faltante, extra, o valor distinto | conservar registro literal en history; excluirlo completamente de applicable y de agregado; unverified si ningún otro registro aplicable |
| Registro inválido mezclado con registros válidos de contexto exacto | no contamina agregado; solo estados de registros aplicables, orden/historia preservados |
| Identidad histórica inválida con status rejected | no convertir a rechazo en otro contexto; no cambiar status histórico, ni degradar a relative aplicable |
| Registro no dict/context no dict, status no admitido | conservar ValueError previo tal como está; no ampliar tolerancia ni capturar genéricamente errores |
| Entrada pública inválida ajena a identidad histórica | mantener contrato anterior y errores de O01/óptica/región/Drawing; no editar fallos no relacionados |

No mutar inputs, history ni copiar valores de selección al registro. No introducir nuevos estados ni campo de diagnóstico; no fabricar registro aplicable con measurementMm=null. Si no aplicable, no hay observación aplicable ni medida; la medida original permanece en history. Si se manipulan los resultados derivados status/applicable/physical o contexto histórico antes de evaluate, recomputar aplicabilidad desde registro y selección conforme a contrato existente. Identidad reconstruida de selección de tipos incompatibles no atribuye evidencia; sin cambiar el comportamiento de Guard ni crear nuevo error de selección. No convertir incompatibilidad histórica en prohibición geométrica: mismo Drawing, misma región y misma elegibilidad producen mismo Guard. Producción false, calibración unverified y evidencia física unverified.

## 5. Matriz de criterios candidatos subordinados (no ejecutados)

No renumeran T01–24 ni FO-T01–16. S-P ambas operaciones con Drawing completo por S-G; S-D verificación. Esperados literales, no derivados de helper. 10 casos históricos deben conservar entradas y oráculo, objetivo 10/10 y total 94/94, sin editar sonda original. Los criterios son obligaciones de comportamiento, no número de métodos de test.

| ID | Linaje | Escenarios / oráculo esperado |
|---|---|---|
| RV-T01 | T17/FO-T10/C08 | confirmMask=True frente a 1 y 1.0 => no applicable, unverified en ambas operaciones; True genuino conserva accepted/m. |
| RV-T02 | T17/FO-T10/C06,C08 | confirmMask=False frente a 0/0.0 => no applicable; False genuino aceptable; True≠False; null/string/array incompatibles. |
| RV-T03 | T17/FO-T10/C08 | pitch (1,17) vs (True,17) y bool en eje Y => no applicable; positivos genuinos y cambio de eje; 17 y 17.0 compatibles. |
| RV-T04 | T17/FO-T10/C08 | pitch histórico 0, negativo, NaN/inf, bool, texto, overflow, longitud errónea, list/array, null frente a tupla => incompatibles, sin excepción incidental; tupla válida, null/null y orden válidos. |
| RV-T05 | T17/C08 | campo textual incompatible (número, bool, lista/array), diferente capitalización/espacios, sourceSha256 distinto, campo ausente/extra => no aplicable. Claves reordenadas no cambian atribución; conservar regla de desconocido y completitud. |
| RV-T06 | T17/FO-T09,C08,C09 | Registro inválido accepted/rejected/relative/inconclusive sin otros => unverified + history literal; mezcla con positivo o rechazo exacto y reordenación mantienen solo aplicables y agregado previo. |
| RV-T07 | T17/T18/FO-T10 | Reevaluar con historial modificado y salida status/applicable falsificada: recomputar, identidad tipada incompatible no aplicable; v2 correcta pero identidad inválida no se atribuye; identidad exacta/escala insuficiente sigue relative/null para screenshot. |
| RV-T08 | T17/T19/C10,C11 | Evaluar valid/outside y ausencia de región con evidencia inválida: Guard independiente, maestro y estados físicos/producción sin cambios; identidad de selección manipulada con tipo incompatible no habilita evidencia. |
| RV-T09 | T03/T20/FO-T11–15 | Región inválida, Drawing inválido, selección inválida O01, confirmMask de entrada inválido; mantener errores existentes, no relajar. |
| RV-T10 | T17/T18 | Registro no dict/context no dict y status no admitido: conservar ValueError previo, sin captura indiscriminada. |
| RV-T11 | T17/FO-T10 | Cinco combinaciones × técnicas compatibles y editor/screenshot: tipos válidos conservan observaciones positivas y nulidad métrica según v2; no agregar capacidad ni calibración. |
| RV-T12 | T23/FO-T16 | Reejecutar 47 PM preexistentes más tests mínimos, 292/13/29/79, pip check, histórico 60/62, sucesora 62/62, O01 5/5, sondas revalidación intactas objetivo 94/94 (80+4+10), cuatro CI; no alterar expectativas ni archivos protegidos. |

TDD futuro: vertical 1 (RV-T01/02; RED de booleano y GREEN mínimo) → vertical 2 (RV-T03/04, bool anidado y equivalencia lícita) → vertical 3 (RV-T05–08, coincidencia semántica / historial / integración) → caracterizaciones y guardas RV-T09–12. Solo crear RED para fallos realmente observados; si pasan inicialmente, caracterizaciones. Mantener implementación única de aplicabilidad; no probar helpers privados ni introducir nuevos seam.

## 6. Decisiones propuestas (pendientes del titular)

| ID | Decisión recomendada | Consecuencia |
|---|---|---|
| RV-D01 | Adoptar compatibilidad contextual tipada de los 21 campos existentes, con claves exactas e igualdad textual literal, completitud previa sin cambios | Sí; delimita corrección, sin añadir formato ni campos |
| RV-D02 | Exigir bool genuino para confirmMask histórico (null solo como representación existente, nunca confirmación) | Sí; impide 1/0 y otros tipos semánticamente inválidos |
| RV-D03 | Mantener pitch histórico null o tupla positiva finita int/float, excluyendo bool, equivalencia numérica válida exacta por eje, sin conversión de lista ni tolerancia | Sí; evita falso rechazo de 17 frente a 17.0 y nuevas coerciones |
| RV-D04 | Conservar historial de context dict incompatible pero excluirlo de applicable/agregado; conservar ValueError de envoltorio/status inválido y reglas externas | Sí; no atribuir medidas, ni convertir un registro inválido en rechazo, ni ampliar recuperación de errores |
| RV-D05 | Aplicar en resolve y evaluate de forma compartida antes de métrica, sin nuevos estados/seams, ni cambios a Guard, v2 u O01 | Sí; corrige atribución, no geometría ni autenticación |
| RV-D06 | Ratificar RV-T01–RV-T12 y la secuencia TDD, sondas originales intactas, 94/94 como objetivo, regresión y cuatro CI; reauditoría posterior antes del cierre | Sí; habilita futura planificación/implementación solo mediante autorización separada |

No se registra ratificación tácita ni se cierra FO-RV01 por adoptar propuesta. Preservar 12 contratos, 11 reservas, 5 AT, 24 T, 6 FO-D, 16 FO-T, 70 celdas, 9 Wayfinder, OAS/KIS v1.3, GMK, 39 familias, Unicode, calibraciones, Q24 parcial y base 5f. Sin GUI, producción, LP-01.5/5g.1, merge o cierre de issues #1/#3. Solo documento nuevo; CI documental de salida pendiente de ejecución efectiva tras publicación y registro en PR #4/issue #3. Puerta siguiente: respuestas explícitas RV-D01–RV-D06 y cierre documental de planificación; no código antes de autorización.
