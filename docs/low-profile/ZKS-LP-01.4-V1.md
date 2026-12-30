# ZKS-LP-01.4-V1 — Selección de perfiles y evidencia (T01/T04)

Fecha: 2026-12-29 (Lima). Estado: implementación mínima V1 y revisión local completas; comprobación remota/CI posterior al commit. No autoriza V2–V5, LP-01.5, 5g.1, producción ni fusión. Autorización del titular: «ZKS-LP-01.4-V1 — Implementación mínima mediante TDD de la selección de perfiles MBK y LPF y sus estados de evidencia mediante S-P, conforme a T01 y T04, preservando los contratos ratificados y la base 5f.»

## 1. Entrada y alcance

- Main 5f `06aabe3baf60de4aca23f69ba4714d2d60ad1c9a`; PR #4 borrador, head previo `c26284dd0318b26df2df71ac3515cd397111caf4`; 4 documentos añadidos contra 5f, ningún archivo existente modificado. Actions #10 cuatro success (anterior).
- Autoridades: [LP-01.1](ZKS-LP-01.1-AUDITORIA.md), [LP-01.2-CIERRE](ZKS-LP-01.2-CIERRE.md), [LP-01.3-PLAN](ZKS-LP-01.3-PLAN-CAL-TDD.md), [LP-01.3-CIERRE](ZKS-LP-01.3-CIERRE.md), [AGENTS](../../AGENTS.md). 12 contratos, 11 reservas abiertas, 5 AT ratificadas, 24 criterios candidatos. T01/T04 solamente. Local `ci/check_baseline.py` 79/79, manifiesto idéntico al remoto.
- Seams: S-P resolución de selección aprobada en AT02. S-G import_svg/assess_containment y S-D regresión existentes, no modificados. No implementar operación de evaluación de Drawing, geometría, modelo dimensional, calibración, política óptica ni adaptador físico. Los registros nuevos son **descriptores de combinación**, no perfiles geométricos listos para consumo de Geometry Guard; por eso no exponen todavía campos dimensionales/márgenes: V2 debe representarlos explícitamente como null donde no exista evidencia, nunca inferirlos. No se cambia el esquema histórico.

## 2. Interfaz pública V1

`from zks_profiles import ProfileManager`; constructor recibe el mapping `profiles` histórico de config-inicial.json (sin modificación). `catalog()` devuelve una copia independiente de los cinco registros históricos completos y los cinco descriptores LP. `resolve_selection(profile_id, *, variant="1u-standard", surface="top")` resuelve exclusivamente LP-01…LP-05 en V1; ID no incluido → KeyError, no fallback a otro perfil. Los históricos siguen disponibles sin transformación en el catálogo; no se pretende nuevo resolver histórico. Selección devuelve descriptor con profileId, solicitud variante/superficie, draftEligible, variantStatus y evidencia. Solo 1u-standard/top elegible para borrador; fuera de ese alcance: informativa si consta por familia, not_in_catalogue si no consta. No promete editor, existencia comercial específica ni región. `process` rotula la combinación aprobada (dye-sub, shine-through, laser-opaque), no taxonomía separada del método de marcado; esa distinción semántica/óptica se implementará únicamente en vertical V5 aprobada.

| ID | Familia, combinación | Stock | Custom | Editor | Física |
|---|---|---|---|---|---|
| LP-01 | MBK dye-sub | documented (F01/F05/F12) | not_confirmed (F09) | unverified | unverified |
| LP-02 | MBK shine-through | documented (F01/F06) | listed (F09) | unverified | unverified |
| LP-03 | LPF dye-sub | not_confirmed (F02/F08) | not_confirmed (F09) | unverified | unverified |
| LP-04 | LPF láser opaco | not_confirmed (F07/F08) | not_confirmed (F09) | unverified | unverified |
| LP-05 | LPF shine-through | documented (F07/F08) | listed (F09) | unverified | unverified |

Fuente histórica LP-01.1, alcance de evidencia combination_catalogue; listed ≠ editor verificado, not_confirmed ≠ no disponible. `productionAllowed=False` es invariante de este descriptor, no nueva lógica de exportación. Inventario cualitativo MBK 10 claves, LPF 11 claves (incluido 1u estándar), con referencias F/C por familia a párrafo Tamaños de LP-01.1; `family_catalogue_not_process`, no atribuir disponibilidad de cada variante a cada proceso. Sin valores dimensionales, márgenes o nuevos esquemas. Las 11 reservas siguen abiertas, 0 levantadas; 70 celdas de calibración planificadas, 0 observadas.

## 3. TDD realmente ejecutado (local)

Python 3.12.16 stdlib unittest; copia de 5f verificada por manifiesto, sin paquetes pytest/Shapely locales. También se ejecutó suite nueva final en /usr/bin/python3 (3.13). La regresión geométrica completa corresponde exclusivamente a CI, no se inventa ejecución local. Comando `PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s profile_tests -v`. RED/GREEN por un método nuevo de aceptación cada vez:

| Ciclo | Test | RED local (exit 1, resumen real) | GREEN local (exit 0) |
|---|---|---|---|
| 1 | test_T01_catalog_adds_exactly_five_combinations_and_preserves_historical | import ausente inicialmente; scaffold mínimo, luego AssertionError faltaban LP-01–LP-05; Ran 1, failures=1 | Ran 1, OK |
| 2 | test_T01_only_standard_top_1u_is_draft_eligible | AttributeError resolve_selection ausente; Ran 2, errors=6 (subtests) | Ran 2, OK |
| 3 | test_T04_stock_custom_editor_and_physical_evidence_are_distinct | KeyError evidence; Ran 3, errors=5 (subtests) | Ran 3, OK |
| 4 | test_T01_documented_variants_are_informational_with_source_scope | KeyError variantEvidence; Ran 4, errors=5 (subtests) | Ran 4, OK |

Los RED son carencias de comportamiento nuevo, no defectos matemáticos de 5f. Revisión intermedia fortaleció el oráculo de preservación histórica: deserialización independiente y comparación completa del objeto de entrada; inicialmente pasa, no nuevo RED. Rerun final 4/4 en 3.12 y 3.13. Los comandos y salidas observados localmente, no números de tests parametrizados adicionales. No modificar motor, config-inicial, calibraciones ni `ci/run_audit.py`. Worktree local sintético fijo `744644bd...` (copia 5f, no SHA GitHub), commits a9cd73d, 46c9045, 5544b27 como trazas locales; GitHub recibe delta revisado de forma atómica.

## 4. Revisión en dos ejes (skill code-review)

Estándares: 79 hashes, S-P puro sin dependencias, CI original separada. Observación: oráculo histórico compartido podía ocultar mutación; corregido con snapshot independiente (4/4 final). Observación condicional: null dimensional pertenece a V2, no perfiles geométricos; documentado en código/acta. Heurística no bloqueante: tuplas posicionales con estados podrían permutarse; pruebas literales verifican estados; no introducir abstracción especulativa. Revisión posterior de solo lectura: conforme, sin incumplimiento nuevo, 79 hashes y 4 tests OK. El revisor de estándares no cotejó las fuentes remotas F/C, sí el revisor de especificación.

Especificación: T04 conforme inicialmente. T01 parcial por ausencia de inventario cualitativo de variantes con procedencia: corregido en ciclo 4, revisión posterior confirma inventario MBK/LPF de 10/11 claves, scope familiar, variante desconocida distinta de documentada y sin prometer edición. T01/T04 conformes. Observación no bloqueante: etiqueta process mezcla rótulo de combinación con óptica; separación técnica reservada a V5. No modificación de contratos ni avance V2–V5; revisión de agentes de solo lectura no equivale a auditoría externa independiente.

## 5. Integración y frontera

Cambios exclusivos: `zks_profiles.py`, `profile_tests/test_profile_manager.py`, adición de un paso unittest independiente a `.github/workflows/ci.yml` (mismo matrix y suite 292/13/29; no alterar el contador canónico), y esta acta. No añadir dependencias ni editar manifiesto histórico (79). Verificar diff remoto, identidad de archivos, cuatro lanes y logs de 292 + 13 diagnósticos + 29 benchmarks no temporales + 79 hashes + 4 pruebas V1 independientes; registrar resultado en issue #3/PR #4 sin otro commit innecesario.

Q24 parcial, Wayfinder, GMK, OAS/KIS, Unicode, 39 familias, calibraciones, separación SVG/GEOS/referencia y producción bloqueada preservados. No conectar con editor ni realizar contacto/muestras. Issue #1/#3 abiertos y PR #4 borrador sin fusionar. V2 requiere autorización y debe implementar identidad, nulos y rechazo explícito de región inválida conforme T02/T03/T05/T20/T21; no iniciar ahora.
