# ZKS-LP-01.4-V4 — Preservación del maestro y reposicionamiento (T10/T11)

Fecha 2026-12-29 (Lima). Estado al commit: V4 implementada y revisada localmente; CI remota pendiente. Autorización V4 T10/T11 exclusivamente: preservación de maestro/dimensiones/offsets al cambiar perfil, reposicionamiento mediante capacidades existentes. No V5, LP-01.5, 5g.1, producción ni fusión.

## Entrada
- Main 5f 06aabe3baf60de4aca23f69ba4714d2d60ad1c9a; V3 remoto f2c0ca993e2684e12d77de237378657ee9fca2fb, PR #4 borrador/no fusionado, Actions #13 success. V3 local fijo 92290b6 (SHA local sintético), acta, módulo, suites, CI/manifiesto cotejados byte a byte con remoto.
- Autoridad [LP-01.2-CIERRE](ZKS-LP-01.2-CIERRE.md) C04/C05/C10/C11, [LP-01.3-PLAN](ZKS-LP-01.3-PLAN-CAL-TDD.md) §3.1/3.3/4/4.1, [LP-01.3-CIERRE](ZKS-LP-01.3-CIERRE.md) AT02/AT05, [V3](ZKS-LP-01.4-V3.md), [AGENTS](../../AGENTS.md), ESPECIFICACION y OAS/KIS v1.3 P28. 12 contratos, 11 reservas abiertas, 5 AT, 24 criterios, 70 celdas (28 P/42 B; 0 observaciones); 79 hashes, manifiesto SHA256 5914baac0819ed799e8aeb95b85cf0bd667046e9c4995cf32f58f18a6c5d0961.
- Entrada real local: 292 regresión, 13 diagnósticos, 29 benchmarks no temporales (5+7+17), pip check limpio, 79 hashes, 18 métodos V1–V3. Guard.py y test_guard.py prueban capacidades previas: place_from_master, reposition_rectangle, colisión conservadora, manual override. Suficientes; sin nuevo método público/seam auxiliar ni tests directos nuevos de esos helpers. Se amplían kwargs opcionales S-P existente bajo autorización V4; auxiliares solo internos, pruebas S-P/import_svg, Offsets como dato. Si aparece brecha de capacidades o nuevo seam, detener y ratificar.

## Semántica S-P V4
evaluate_drawing(selection, drawing, *, safe_region=None, offsets=None, allow_reposition=False, obstacles=(), manual_overrides_optical=False). Sin opciones nuevas, salida V3 intacta. Evalúa Drawing completo conforme V3, y exclusivamente si se solicita se agrega placement separado, sin reconstruir Drawing ni certificar candidato. Offsets absolutos anchor/optical/manual/geometric del Guard, no se mutan ni actualizan automáticamente. place_from_master con Drawing poligonal y política manual explícita. Precondiciones: región experimental explícita válida y selección 1u/top elegible; sin ellas not_evaluated. Curva/no poligonal uncertain sin candidato aun si Guard demuestra contención original; no degradar a GEOS. Reposición solo con booleano True explícito, default False; offsets omitidos en ajuste => Offsets() cero. Obstáculos solo con autorización de reposicionamiento, se transfieren al Guard. Colisión/contacto conservador no devuelve candidato; región irregular rechaza ajuste GeometryError (evaluación V3 sin ajuste sigue admitida). Sin algoritmo irregular, rotación, escala, deformación, clipping, búsqueda alternativa ni cambio peso/composición.

| Campo placement | Semántica |
|---|---|
| inputOffsets, manualOverridesOptical | aportados o cero al solicitar ajuste; sin acumulación |
| status | not_evaluated/uncertain/valid/outside/repositioned/no_fit/collision_unresolved |
| containment | evaluación del contorno posicionado sin ajuste, o valid del candidato aceptado tras ajuste; null sin evaluación/candidato de ajuste |
| candidateGeometry | geometría poligonal experimental propuesta solo si valid y, al ajustar, no colisión con obstáculos aportados; null si no solución |
| additionalOffsetMm | corrección extra relativa a offsets absolutos aplicados; (0,0) si no hace falta, null sin candidato; nunca añade automáticamente al maestro/offsets |

Salida superior conserva containment/regionScope/evaluatedRegion/topologyStatus/totalBoundMm del maestro original, no candidato. Original outside puede coexistir con propuesta válida. Calibración unverified, producción false. La corrección se propone, no se guarda; no nueva persistencia, Shapely/Offsets valores Python. No certificar montaje o fabricación. Validación de componentes de offsets/obstáculos por helpers cuando procede operación geométrica (no inspección universal sin región o Drawing no poligonal); tipos/política explícita y rechazos V3 de entrada se mantienen. No afirmar ausencia de todas las colisiones cuando no se aportan obstáculos, ni garantizar restricciones de grupo/niveles ópticos fuera de esta vertical.

## TDD y caracterizaciones locales ejecutadas
| Caso | Oráculo | Resultado |
|---|---|---|
| T10 | CAL-01 6×6, bbox [1,1,5,5], área 16, suma offsets (+0.25,+0.25), MBK→LPF→MBK, sin región no candidato | RED 1 V4/3 TypeError offsets; GREEN 19/19 |
| T11 | [2,1]–[6,5], delta (+1,0); anchor +0.25, extra +0.75; sin permiso no ajuste | RED 2 V4/5 TypeError allow_reposition; GREEN 20/20 |
| T11 | no_fit, irregular, curva uncertain, ausencia/no elegible | PASS inicial 3 V4 |
| T11 | colisión y contacto, no candidato/delta, obstáculos sin permiso error | RED 4 V4/1 TypeError obstacles; GREEN 22/22 |
| T10 | manual override existente, suma (+0.125,+0.5), sin óptico | RED 5 V4/1 TypeError manual_overrides_optical; GREEN 23/23 |
| T11 | no bool, manual sin offsets, tipo inválido, NaN y obstáculo vacío al aplicar | PASS inicial 6 V4; 24/24 |

Cuatro RED/GREEN de comportamiento nuevo y dos caracterizaciones PASS inicial, no defecto de 5f. Commits locales fde6869/076dad8/696154f/07ed6b5/3775ea7/1460a53/01a61ba. Comandos PYTHONPATH=/tmp/zks-v2-deps:motor PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s profile_tests -v; PYTHONPATH=/tmp/zks-v2-deps python ci/run_audit.py. Python 3.12.16, Shapely 2.2.0, NumPy 2.6.0, GEOS 3.14.1, pytest 9.2.0 (deps existentes temporales). Salida 24/24 (4 V1+5 V2+9 V3+6 V4), 292/292, 13/13, 29/29, pip check limpio, 79/79. Aviso PytestRemovedIn10Warning plugin anyio anfitrión (no proyecto), no latencia validada.

## Revisión y frontera
mattpocock-skills tdd, codebase-design, code-review. Estándares 0 bloqueantes; heurísticas bajas Data Clumps/Primitive Obsession (argumentos y campos interdependientes), duplicación pequeña de ramas de candidato válido, no refactor especulativo. Reproducción retrospectiva de cuatro RED y dos PASS contra commit padre confirma reproducibilidad (no cronología; ejecución real arriba). Spec T10/T11 conforme, observación sobre validación diferida documentada y caracterización adicional inicialmente PASS. Ambos revisores 24/24, estándares 79/79 y diff limpio. No auditoría externa independiente.
Delta módulo, nuevo test_profile_placement.py, renombre paso CI V1–V4, acta; tests V1–V3 intactos. No motor/config/deps/manifest. CI cuatro entornos 292+13+29+79+24 independientes, registrar logs en issue #3/PR #4. 12 contratos/11 reservas abiertas/5 AT/70 celdas 0 observaciones, 9 Wayfinder, GMK, OAS/KIS v1.3, 39 fuentes, Unicode, calibraciones, Q24 parcial preservados. No GUI, producción, contacto, fabricación, importación externa. Main 5f, issues #1/#3 abiertos, PR #4 borrador sin fusión. V5 T15–T19, LP-01.5, 5g.1 no iniciados.
