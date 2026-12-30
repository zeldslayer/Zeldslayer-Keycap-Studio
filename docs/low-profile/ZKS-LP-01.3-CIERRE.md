# ZKS-LP-01.3-CIERRE — Acta de aprobación técnica y preservación de 5f

Fecha: 2026-12-29 (Lima). Estado: ratificación técnica documental, con 11 reservas abiertas y salida condicionada a comprobación remota/CI del commit. Autorización literal del titular: «Ratifico LP-AT01–LP-AT05. Ejecuta ZKS-LP-01.3-CIERRE, consolida la aprobación técnica y verifica la preservación de los 12 contratos, las 11 reservas y la base 5f. No inicies LP-01.4 ni fusiones el PR #4.»

## 1. Fuentes y control de entrada

- Base `06aabe3baf60de4aca23f69ba4714d2d60ad1c9a`: main idéntico, PR #4 abierto en borrador y sin fusión. HEAD anterior `792e167024b72be9bbc993ed7ef20006ebe17a4b`; diff acumulado 3 documentos añadidos, 411 líneas, 0 eliminaciones; ningún archivo de 5f modificado.
- [LP-01.1](ZKS-LP-01.1-AUDITORIA.md) blob `340773392b9a54012523f196e2068d7c66d605c9`; [LP-01.2-CIERRE](ZKS-LP-01.2-CIERRE.md) blob `991e1dcbc89e5cd908fa9e6cedb76725ab8a463d`; [LP-01.3-PLAN-CAL-TDD](ZKS-LP-01.3-PLAN-CAL-TDD.md) blob `8da819f234ee06b3c02bf5659bc10aa1de15c7e4` (fuente técnica inmutable en HEAD anterior). [Issue #3, propuesta R01](https://github.com/zeldslayer/Zeldslayer-Keycap-Studio/issues/3#issuecomment-8205470881); [registro de salida LP-01.3](https://github.com/zeldslayer/Zeldslayer-Keycap-Studio/issues/3#issuecomment-8206204098).
- Cinco decisiones LP-AT01–LP-AT05 presentadas al titular al cierre de la respuesta LP-01.3, ahora ratificadas en la autorización literal anterior. La fuente de su contenido técnico es el plan fijado; no se enmienda ni sustituye el plan ni LP-01.2.
- Comprobación real local `python public/ci/check_baseline.py`: 79/79 hashes, manifiesto local igual al remoto, SHA256 `5914baac0819ed799e8aeb95b85cf0bd667046e9c4995cf32f58f18a6c5d0961` (blob remoto 4cdd057443fae46c9be10f604dd243069396d62c). [Actions #9](https://github.com/zeldslayer/Zeldslayer-Keycap-Studio/actions/runs/52655136149) cuatro trabajos success en el HEAD de entrada; evidencia anterior, no nueva ejecución.
- [AGENTS](../../AGENTS.md), [ESPECIFICACION](../../ESPECIFICACION.md), [config-inicial](../../config-inicial.json), [calibración](../../calibracion/LEEME.md) conservados. Límite de la tarea: no código, pruebas nuevas, nuevos SVG, configuración modificada, dependencias, adaptadores, contacto con fabricante, mediciones, imports en configurador, interfaz gráfica, producción, release/tag o fusión.

## 2. Registro de aprobación técnica

| ID | Decisión presentada (texto conservado) | Alcance aprobado según plan (no implementación) | Trazabilidad | Estado |
|---|---|---|---|---|
| LP-AT01 | Adoptar la alternativa arquitectónica B | Profile Manager pequeño de resolución y evaluación de contexto, sin duplicar geometría; descartar A y C como solución inicial | LP-C01–LP-C12; plan §3.2–3.3 | Sí, ratificada |
| LP-AT02 | Aprobar S-P como nueva interfaz pública de Profile Manager | Seam conceptual de resolver selección/evidencia y evaluar Drawing en ámbito explícito; S-G previamente acordado, S-D control. Nombres, firma y representación concretos quedan para la primera vertical autorizada, sin nuevo seam auxiliar tácito | LP-C03,C05,C08,C10,C11; plan §3.3 | Sí, ratificada |
| LP-AT03 | Aprobar los 24 criterios candidatos y el orden de las cinco verticales TDD | T01–T24 exactamente como fuente; V1–V5 y guardas transversales T22/T23; caracterización previa no es RED. No escribir pruebas ni código en este corte | LP-C01–LP-C12; plan §4 y §4.1 | Sí, ratificada |
| LP-AT04 | Aprobar la matriz de 70 celdas y mantener las restricciones de calibración digital | 14 SVG originales × 5 combinaciones; 28 P condicionadas (26 monocromo, 2 máscara), 42 B, 0 observaciones. CAL-09 externo; no convertir color ni inferir tolerancias físicas; no autoriza ejecución ahora | LP-C01,C02,C05,C06,C08,C09,C11; plan §2 | Sí, ratificada |
| LP-AT05 | Preservar los límites del motor 5f, sin desarrollar nuevas capacidades geométricas | Conservar import_svg, assess_containment, Drawing completo, certificados/estados separados, reposicionamiento solo cuando capacidad existente y seam acordado; monocromo negro/none; producción bloqueada; detener ante necesidad de ampliar | LP-C04,C05,C06,C07,C10,C11,C12; plan §3.1–3.3 | Sí, ratificada |

5/5 ratificadas, 0 rechazadas/modificadas. Alternativa B y alcance semántico de S-P aprobados; el documento no fija firmas o esquemas de persistencia no incluidos en el plan. Los helpers de posicionamiento/export existentes no se convierten en nuevos seams de prueba aprobados. No se introduce una capacidad de color, cálculo de top, reescalado o solver irregular. T24 es especialmente obligatorio: Guard valid sobre maestro con referencia de contención específica no convierte topology_status unverified en certificado de correspondencia ni habilita producción.

## 3. Conciliación de obligaciones y criterios

Preflight textual realizado con filas de los documentos remotos: 12/12 IDs LP-C01–LP-C12 contiguos, únicos, textos y vínculos idénticos a propuesta R01, 12 «Sí, ratificado». 11/11 IDs LP-R01–LP-R11 contiguos, únicos, evidencia faltante y disposición inicial idénticas a LP-01.1, 11 «Abierta, conciliada». No se levantan reservas ni se vuelven a ratificar contratos ya aceptados: se preservan exactamente.

Trazabilidad de LP-01.3 verificada en ambos sentidos a partir de T01–T24; inversas de contratos y reservas coinciden con las matrices del plan. Los criterios se aprueban sin cambios: referencia normativa única es la tabla completa en [LP-01.3 §4](ZKS-LP-01.3-PLAN-CAL-TDD.md#4-criterios-candidatos-tdd-24-criterios-no-tests-escritos). No son 24 tests escritos, PASS ejecutados o RED/GREEN.

| Contrato preservado | Criterios del plan (vínculos exactos) |
|---|---|
| LP-C01 | T01, T04 |
| LP-C02 | T01, T03 |
| LP-C03 | T02, T03, T05, T21 |
| LP-C04 | T06, T10, T11, T14, T20, T21 |
| LP-C05 | T05, T06, T07, T08, T09, T11, T12, T13, T14, T19, T20, T21, T24 |
| LP-C06 | T04, T15, T16, T19 |
| LP-C07 | T02, T16 |
| LP-C08 | T03, T04, T15, T16, T17, T18, T19, T21 |
| LP-C09 | T17, T18, T22 |
| LP-C10 | T06, T07, T08, T09, T11, T12, T13, T14, T20, T23, T24 |
| LP-C11 | T05, T06, T07, T08, T09, T10, T12, T13, T15, T17, T18, T19, T20, T23, T24 |
| LP-C12 | T22, T23 |

| Reserva preservada | Criterios del plan (vínculos exactos) | Sondas directas del plan | Disposición |
|---|---|---|---|
| LP-R01 | T01, T04, T15, T17, T19, T22, T23 | CAL-09 | Abierta, conciliada |
| LP-R02 | T01, T04, T15, T17, T19, T22, T23 | CAL-09 | Abierta, conciliada |
| LP-R03 | T02, T05, T17, T19, T21, T22, T23 | Ninguna directa: evidencia documental/mecánica requerida | Abierta, conciliada |
| LP-R04 | T02, T03, T17, T19, T21, T22, T23 | Ninguna directa: evidencia documental/mecánica requerida | Abierta, conciliada |
| LP-R05 | T03, T05, T06, T07, T08, T09, T10, T11, T12, T17, T18, T19, T20, T21, T22, T23, T24 | CAL-01, CAL-02, CAL-03, CAL-04, CAL-10a, CAL-10b, CAL-10c | Abierta, conciliada |
| LP-R06 | T05, T06, T07, T09, T10, T11, T13, T17, T18, T19, T22, T23, T24 | CAL-05, CAL-06a, CAL-06b | Abierta, conciliada |
| LP-R07 | T12, T13, T14, T15, T16, T17, T18, T19, T20, T22, T23 | CAL-01, CAL-02, CAL-03, CAL-04, CAL-05, CAL-06a, CAL-06b, CAL-07a, CAL-07b, CAL-08, CAL-09, CAL-10a, CAL-10b, CAL-10c | Abierta, conciliada |
| LP-R08 | T01, T04, T15, T17, T19, T22, T23 | CAL-09 | Abierta, conciliada |
| LP-R09 | T15, T16, T17, T18, T19, T22, T23 | CAL-09 | Abierta, conciliada |
| LP-R10 | T02, T03, T16, T17, T19, T22, T23 | Ninguna directa: evidencia documental/mecánica requerida | Abierta, conciliada |
| LP-R11 | T02, T03, T05, T08, T11, T17, T19, T21, T22, T23, T24 | Ninguna directa: evidencia documental/mecánica requerida | Abierta, conciliada |

Balance reservas: 11/11 abiertas, 0 levantadas, 0 añadidas. Agrupaciones B01–B06 son brechas de cobertura, no nuevas reservas. Evidencia de stock ≠ custom; PFF no sustituye LPF. No certificar fabricación, tolerancias, región de impresión, óptica ni compatibilidad mecánica.

## 4. Matriz y frontera TDD aprobadas

| Control | Valor |
|---|---|
| SVG existentes | 14, IDs de inventario y matriz coinciden, todos en manifiesto protegido |
| Combinaciones | 5 exactamente: LP-01…LP-05; prioridad 1u superior estándar |
| Celdas | 70 = 14×5; 28 P candidatas condicionadas, 42 B bloqueadas por canal personalizado sin confirmación |
| Observaciones externas efectuadas | 0; no se autoriza calibración efectiva en este cierre |
| Criterios | 24 IDs T01–T24 únicos, cobertura 12/12 y 11/11, enlaces inversos exactos |
| S-P | Aprobado en alcance conceptual de LP-01.3; no implementado |
| S-G | import_svg y assess_containment, previamente acordados; no ampliar |
| S-D | Controles documentales y regresión existentes, no seam de nuevo comportamiento |

Las cinco verticales futuras se conservan literalmente en su orden: V1 T01/T04; V2 T02/T03/T05/T20/T21; V3 T06/T07/T08/T09/T12/T13/T14/T24; V4 T10/T11; V5 T15–T19. T22/T23 son controles transversales. No convertir automáticamente CAL-09 ni forzar reescalado. Caso inicial ya aprobado como principio de orden, no código escrito: comenzar V1 con un comportamiento público mínimo evaluable, demostrar RED real si falta, GREEN mínimo, regresión, y revisar; si ya pasa, caracterizar. No ampliar el motor ni probar seams no aprobados. Si surge una decisión fuera de este contrato, detener y solicitar autorización. No iniciar LP-01.4 por el hecho de que el plan esté aprobado.

## 5. Verificación bilateral y salida

| ID | Control | Estado al momento de crear documento |
|---|---|---|
| P03C-01 | Entrada identidad main/HEAD, PR abierto borrador, 3 docs anteriores; manifest 79/79 local | PASS |
| P03C-02 | 5 decisiones autorizadas, alcance y fuente | PASS documental |
| P03C-03 | 12 contratos, fidelidad textual con propuesta, 12 ratificados | PASS |
| P03C-04 | 11 reservas, evidencia y disposición textual con auditoría, 11 abiertas | PASS |
| P03C-05 | IDs T01–T24, referencias C/R válidas e inversas exactas, sin huérfanos | PASS |
| P03C-06 | Inventario 14 y matriz 70, 28 P/42 B, inversas de sondas exactas, 0 ejecutadas | PASS documental |
| P03C-07 | Preservación normativa, no código/GUI/producción, 5g.1 suspendido | PASS de alcance de este documento; verificación de delta tras commit |
| P03C-08 | Cotejo remoto del documento, delta acumulado y nueva CI, inspección de logs | Pendiente al momento del commit; registrar evidencia posterior en issue #3 y PR #4 |
| P03C-09 | P03-08 del plan (aprobación técnica) | 5/5 ratificadas, sin autorización de empezar LP-01.4 |

Conservar nueve rondas Wayfinder, OAS/KIS v1.3, GMK, Unicode, 39 familias, calibraciones, Q24 parcial y separación maestro SVG/GEOS/referencia matemática. Issue #1 y #3 abiertos; PR #4 sin fusionar, main sin cambio, no release/tag, no reclamación de auditoría externa independiente.

**Siguiente puerta autorizable, no iniciada:** LP-01.4-V1 — implementación mínima TDD de selección y estados de evidencia por S-P para 1u superior estándar, comenzando por un único comportamiento público de V1 (T01/T04), con control de regresión y sin activar producción. Requiere nueva autorización. No adelantar V2–V5 ni 5g.1. Calibración externa solo con contexto y alcance autorizados conforme LP-01.3.
