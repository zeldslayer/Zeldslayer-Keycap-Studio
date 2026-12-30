# ZKS-LP-01.4-V3 — Integración Profile Manager / Geometry Guard

Fecha 2026-12-29 (Lima). Estado: V3 implementada y revisada localmente; CI remota pendiente de este commit. Autorización V3 T06/T07/T08/T09/T12/T13/T14/T24 exclusivamente. No V4/V5, LP-01.5, 5g.1, producción ni fusión.

## Entrada
- Main 5f 06aabe3baf60de4aca23f69ba4714d2d60ad1c9a; HEAD V2 8a345ae6e37e86c2713496fd691ed747f168a67c, PR #4 borrador/no fusionado, Actions #12 success. V2 local fijo 86cea5c (SHA local sintético), módulo, dos suites, workflow y manifiesto cotejados byte a byte con remoto.
- [LP-01.2-CIERRE](ZKS-LP-01.2-CIERRE.md), [LP-01.3-PLAN](ZKS-LP-01.3-PLAN-CAL-TDD.md) §3.3/4/4.1, [LP-01.3-CIERRE](ZKS-LP-01.3-CIERRE.md), [V1](ZKS-LP-01.4-V1.md), [V2](ZKS-LP-01.4-V2.md), [AGENTS](../../AGENTS.md). 12 contratos, 11 reservas abiertas, 5 AT, 24 criterios, 70 celdas (28 P/42 B; 0 observaciones). 79 hashes, manifiesto SHA256 5914baac0819ed799e8aeb95b85cf0bd667046e9c4995cf32f58f18a6c5d0961 idéntico remoto/local.
- Entrada real: 292 regresión, 13 diagnósticos, 29 casos benchmark no temporales (5+7+17), pip check limpio, 79 hashes, 9 métodos V1/V2. Revisados test_arc_guard.py:11–17/99–103 (T24/T12), test_svg.py (CAL-01/08, CAL-06a/b, CAL-07a/b) y test_guard.py (borde/exclusión). La cobertura nueva completa los casos CAL literales y el transporte S-P, no modifica la suite original.

## Interfaz S-P
Se conservan constructor, catalog, resolve_selection y descriptores/nulos/evidencia V1/V2. evaluate_drawing(selection, drawing, *, safe_region=None) requiere descriptor generado por resolve_selection (no autentica exhaustivamente todos sus metadatos; V5 pendiente), ID/familia/proceso coherentes, variante/superficie y draftEligible coherentes con 1u estándar/top, Drawing admitido. Región explícita inválida: GeometryError, incluso para no elegible (reutiliza validate_polygon existente internamente, sin nuevo seam de pruebas). Región válida y selección elegible: invoca assess_containment(drawing,safe_region) con Drawing completo, jamás drawing.geometry. Sin ajuste/recorte/rotación/escala/exportación.

| Salida | Semántica |
|---|---|
| containment | valid/outside/uncertain exactos de Guard o null si no evaluado |
| regionScope | absent si no se aporta; experimental si se aporta, aun no evaluada |
| evaluatedRegion | región Shapely efectivamente evaluada, con forma/huecos; null si no evaluada |
| evaluationReason | region_absent (prioridad cuando falta región); selection_ineligible si explícita pero no elegible; null si evaluada |
| topologyStatus | drawing.topology_status original, independiente |
| totalBoundMm | drawing.analysis_error.total_bound_mm original, Fraction exacta o null, aun sin región |
| calibrationStatus, productionAllowed | unverified y false |

No existe región documentada verificable; toda región aportada es experimental, no se instala como safeRegionMm ni se atribuye fabricante. No nuevo formato de persistencia; Shapely/Fraction son valores Python. T20 preserva rechazos de entrada inválida, SVG no admitido, Drawing completo e identidad; se sustituye exclusivamente NotImplementedError para región positiva de V2 por valid experimental, conforme V3. No deducir correspondencia de contención ni habilitar producción.

## TDD y caracterizaciones ejecutados

| Criterio | Caso/oráculo | Resultado |
|---|---|---|
| T06 | CAL-01, [0,0]–[6,6], bbox [1,1,5,5], área 16, cinco LP sin mutar perfil | RED 1 método/5 errores NotImplementedError; GREEN 10/10 acumulados |
| T06/C02 | homing, 2u vertical, desconocida, side, identidad incompleta/incoherente; no evaluar ni aceptar región inválida | RED 2 métodos V3/5 fallos; GREEN 11/11 |
| T07 | caja [2,2]–[5,5], 4>3; outside sin modificar maestro | PASS inicial 3 V3 |
| T08 | 6×6 con exclusión [2,2]–[3,3]; testigo (2.5,2.5) dentro del arte y excluido | PASS inicial 4 V3 |
| T09 | CAL-03 contacto exacto valid; desplazamiento 0.001 mm outside | PASS inicial 5 V3 |
| T12 | fixture arco sin certificado: GEOS cabe pero Drawing uncertain | PASS inicial 6 V3 |
| T13 | CAL-06a/b, 16−4=12, centro (3,3) excluido, bbox [1,1,5,5], valid | PASS inicial 7 V3 |
| T14 | CAL-07a/b y CAL-01 equivalencia; CAL-08 canvas 22.6771653543×25.4/96=5.999999999991875 mm, diferencia −8.125e−12 mm; tolerancia 0.001 mm digital no fabril | PASS inicial 8 V3 |
| T24 | semielipse centro (3,3), radios (2,1): valid/unverified/null; fixture afín certificado existente: Fraction original incluso sin región | RED 9 V3/1 KeyError topologyStatus; GREEN 18/18 |

Tres RED/GREEN reales y seis caracterizaciones PASS inicial, no defecto nuevo 5f. T12 amplía oráculo de salida unverified/null tras GREEN T24, inicialmente pasa. Local diff 86cea5c...b559288; commits 7f235a2/0e74179/8edeaeb/1b8a63b/b559288. Ejecución real local Python 3.12.16, Shapely 2.2.0, NumPy 2.6.0, GEOS 3.14.1, pytest 9.2.0, dependencias existentes temporales. Comandos PYTHONPATH=/tmp/zks-v2-deps:motor PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s profile_tests -v; PYTHONPATH=/tmp/zks-v2-deps python ci/run_audit.py. Salida 18/18 (4 V1+5 V2+9 V3), 292/292, 13/13, 29/29, pip check limpio, 79/79. Aviso PytestRemovedIn10Warning de plugin anyio anfitrión (no proyecto). Benchmark compara sin tiempos.

## Revisión y cierre
Mattpocock-skills tdd, codebase-design, code-review. Estándares: 0 infracciones bloqueantes, dos heurísticas bajas (predicado elegibilidad duplicado; campos dict interdependientes); no refactor especulativo; centralizar predicado si evoluciona. Especificación: 0 bloqueantes; documentadas semántica regionScope/precedencia y limitación de descriptor resuelto. 18/18 reproducidas por ambos, estándares además 79/79 y diff limpio. No auditoría externa independiente.
Delta: módulo, nuevo test_profile_containment.py, test_profile_dimensions.py solo expectativa T20 positiva, renombre paso CI V1–V3, acta. No cambia motor, config, dependencias ni manifiesto. CI remota 4 entornos con 292+13+29+79+18 independientes; registrar logs en issue #3/PR #4.
Preservados 12 LP-C, 11 LP-R abiertas, 5 LP-AT, 70 celdas 0 observaciones, Wayfinder, GMK, OAS/KIS v1.3, Unicode, 39 fuentes, calibraciones y Q24 parcial. No GUI, producción, contacto, fabricación, importación externa. Main 5f, issues #1/#3 abiertos, PR #4 borrador sin fusión. V4 T10/T11 requiere autorización; no iniciar. Si surge brecha en seam auxiliar de reposicionamiento, pedir ratificación.
