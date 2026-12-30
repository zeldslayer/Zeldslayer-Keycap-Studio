# ZKS-LP-01.4-V2 — Identidad dimensional, nulos y rechazo de región (T02/T03/T05/T20/T21)

Fecha: 2026-12-29 (Lima). Estado al commit: implementación mínima V2 y revisión local completas; CI remota pendiente de este commit. Autorización literal del titular: «ZKS-LP-01.4-V2 — Implementación mínima mediante TDD de la identidad dimensional, representación explícita de parámetros no verificados mediante valores nulos y rechazo de regiones inválidas, conforme a T02, T03, T05, T20 y T21, preservando V1, los doce contratos ratificados, las once reservas y la base 5f.» No autoriza V3–V5, LP-01.5, 5g.1, producción ni fusión.

## Entrada y linaje

- Base 5f main 06aabe3baf60de4aca23f69ba4714d2d60ad1c9a; PR #4 borrador/no fusionado; HEAD V1 27ca1770a0b5946cec12ae324461379886359495; Actions #11 success, cuatro jobs. Comparación acumulada de entrada: 8 archivos; solo CI original modificado (paso adicional V1), motor/config original intactos.
- [LP-01.1](ZKS-LP-01.1-AUDITORIA.md), [LP-01.2-CIERRE](ZKS-LP-01.2-CIERRE.md), [LP-01.3-PLAN](ZKS-LP-01.3-PLAN-CAL-TDD.md) §3.3/4/4.1, [LP-01.3-CIERRE](ZKS-LP-01.3-CIERRE.md), [LP-01.4-V1](ZKS-LP-01.4-V1.md), [AGENTS](../../AGENTS.md). 12 contratos, 11 reservas abiertas y cinco ratificaciones AT, matriz 70 celdas 28 P/42 B, 0 observaciones y 24 criterios preservados. Manifiesto SHA256 idéntico local/remoto, 5914baac0819ed799e8aeb95b85cf0bd667046e9c4995cf32f58f18a6c5d0961, 79/79. V1 local 5544b27 es copia sintética, no SHA remoto; módulo, pruebas, workflow y AGENTS cotejados byte a byte con V1 remoto.
- Reproducción real premodificación y final: 292 regresión, 13 diagnósticos, 29 coincidencias de casos no temporales (5+7+17), pip check limpio, 79 hashes; 4 V1 entrada y 9 V1/V2 salida. Python 3.12.16, Shapely 2.2.0, NumPy 2.6.0, GEOS 3.14.1, pytest 9.2.0, defusedxml 0.7.1 en directorio temporal, sin modificar dependencias del proyecto. Un aviso PytestRemovedIn10Warning por plugin anyio instalado en el entorno anfitrión, no por el proyecto; no falsificar ausencia de avisos. Comandos: PYTHONPATH=/tmp/zks-v2-deps python ci/run_audit.py; PYTHONPATH=/tmp/zks-v2-deps:motor python -m unittest discover -s profile_tests -v.

## 1. Interfaz S-P y datos

Se conserva el constructor y catalog()/resolve_selection() de V1; se amplía exclusivamente la descripción LP con campos adicionales, no el esquema histórico. resolve_selection(profile_id, *, variant="1u-standard", surface="top", layout_pitch_mm=None, physical_orientation=None). Pitch real del layout solo como dato de caller con dos números finitos positivos en mm; dato omitido null. La orientación física es metadato explícito, nunca transformación SVG, con status caller_provided o unverified; no equivale a certificar orientación/montaje. Cada dato conocido dimensional/de identidad usa {value,status,refs,scope}; refs F/C remiten a LP-01.1 (evidence.source). Se separan familia, stem, variante, unidades u, molde/revisión nulos, orientación, pitch real y típico, dimensiones nominales vs referenciales, top y zonas.

| Dato 1u estándar | MBK | LPF | Procedencia/alcance |
|---|---|---|---|
| X/Y nominal mm | 17.5/16.5 | null/null | F01; LPF sin cota FKcaps |
| Z nominal mm | 4 | 4.6 | F02, no tolerancia ni datum fabril |
| X/Y referencia mm | null/null | 18.3/18.3 | C02/C03, no norma ni plano |
| Pitch típico mm | 18/17 | 19.05/19.05 | F03/C01 o F03/C02, convención de layout |
| Stem | Choc V1 | MX cross | F01/F03/F12 o F02/F03/F07/F10, clasificación familiar |
| Molde/revisión, compatibilidad mecánica | null | null | Evidencia insuficiente |

Para variantes distintas de 1u-standard, dimensiones y referencia de envolvente 1u no se heredan (null); pitch típico permanece convención familiar, no cota de variante ni layout real. u se documenta solo si la etiqueta del inventario V1 lo indica (homing 1u, etiquetas numéricas; variante desconocida o thumb sin u quedan null); orientación física no se deduce de etiqueta 2u-vertical ni rotación. Las dimensiones nominales están en el marco de catálogo; no se permutan por una orientación aportada. No elevar evidencia familiar a proceso/moldes específicos.

Campos explícitamente nulos: topProjectedMm/topRadiiMm, drawingAreaMm/safeRegionMm, marginMm, minStrokeMm/minGapMm, resolutionMm, registrationToleranceMm, repeatabilityMm. No se calcula área segura, radios, tolerancia industrial ni región a partir de caja, pitch o 12×12. calibrationStatus=unverified, regionScope=absent, containment=null. Estados comerciales/evidencias V1 intactos; productionAllowed=False. Los valores externos a perfil continúan en config original bajo provisional (12×12, 0.50, 0.001), no se transfieren ni se interpreta tolerancia digital como fabril.

evaluate_drawing(selection, drawing, *, safe_region=None) es la operación S-P ratificada semánticamente LP-AT02, mínima para V2: exige descriptor resuelto con ID/familia/proceso coherentes y Drawing admitido. Región ausente -> no evaluación (containment=None; regionScope=absent; unverified; producción false); región inválida, vacía, no poligonal -> GeometryError mediante validate_polygon existente del Guard, sin duplicar lógica; esta función se reutiliza como implementación, no nuevo seam de pruebas. S-G se prueba exclusivamente con import_svg y assess_containment. Entrada SVG no admitida se rechaza por import_svg existente, S-P rechaza texto o polígono en vez de Drawing. Región válida explícita -> NotImplementedError deliberado: V3 aún no iniciado. No llama a assess_containment desde Profile Manager, no evalúa Drawing positivo, no retorna valid/outside/uncertain ni certificados nuevos, no modifica región/dibujo. En V3 se deberá pasar Drawing completo a Guard y conservar el ámbito y la correspondencia; V5 sigue reservando aplicabilidad de evidencia. No convertir un error de entrada en uncertain.

## 2. TDD local y revisión

Un método por criterio, subtests no contados como casos distintos. RED de funcionalidad nueva (no defecto demostrado de 5f); S-G anterior para T20 caracterizado dentro del test, T21 pasa inicialmente y no se inventa RED. Registro real de ejecución local:
| Ciclo | RED observado | GREEN |
|---|---|---|
| T02 | 1 método, 10 errores (layout_pitch_mm no admitido) | 5/5 V1+V2 |
| T03 | 2 métodos V2, 6 errores (sizeU/physical_orientation ausentes) | 6/6 |
| T05 | 3 métodos V2, 20 fallos (topProjectedMm ausente) | 7/7 |
| T20 | 4 métodos V2, 5 errores (NotImplementedError en regiones inválidas) | 8/8 |
| T21 | 5 métodos V2, PASS inicial; caracterización | 9/9 |
| Revisión orientación C03 | 5 métodos V2, 1 fallo + 5 errores (orientación cruda) | 9/9 |
| Revisión identidad S-P | 5 métodos V2, 3 fallos (descriptores incoherentes sin error) | 9/9 |

Local diff 5544b27...88917a8, commits cfe17c4/97a4f41/a99bd0e/a05d1a6/16e254d/c3e38ec/88917a8. T21 preserva configuración completa y bytes mediante oráculo literal e integridad 5f; no modificación de config. Dos revisiones con skills mattpocock-skills/code-review (estándares/especificación), tdd y codebase-design: eje estándares señala C03 procedencia/alcance física, heurísticas no bloqueantes parseo de etiquetas cerradas y condicionales MBK/LPF; eje especificación detecta misma carencia y descriptor incoherente. Correcciones verificadas mediante RED/GREEN adicionales, ambas revisiones posteriores conformes, 9/9 y 79/79. No auditoría externa independiente ni nueva verificación comercial.

## 3. Integración, preservación y frontera

Delta: zks_profiles.py, profile_tests/test_profile_dimensions.py, paso existente de CI Profile Manager actualizado para ejecutar V1+V2 con PYTHONPATH motor (dep. existentes), esta acta. Test V1 sin cambios; ci/run_audit.py y manifest sin cambio. CI debe verificar cuatro entornos/292+13+29+79+9 (9 métodos independientes, 4 anteriores y 5 nuevos). Los tres benchmarks comparan filas no temporales, no declaran latencia. Registrar CI remota posterior en issue #3 y PR #4, sin commit extra.

12 LP-C, 11 LP-R abiertas (0 levantadas), 5 LP-AT, 70 celdas 0 observaciones; nueve rondas Wayfinder, GMK, OAS/KIS v1.3, 39 familias, Unicode, calibraciones y Q24 parcial preservados. No GUI, no producción, no fabricación, no contacto ni importaciones externas. PR #4 abierto borrador, main 5f, issues #1/#3 abiertos. V3 T06/T07/T08/T09/T12/T13/T14/T24 requiere autorización específica; no iniciar.
