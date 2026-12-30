# ZKS-LP-01.4-CIERRE-F01–F03-IMPL

Fecha 2026-12-30 (Lima). Corrección experimental dirigida de los tres hallazgos materiales del [dictamen de cierre](ZKS-LP-01.4-CIERRE.md). No constituye cierre formal de LP-01.4. Entrada remota 278366d274da55972cc35bbca64604afbed47271, Actions #16 success; main 5f 06aabe3baf60de4aca23f69ba4714d2d60ad1c9a. PR #4 permanece borrador sin fusión.

## Contratos de la corrección

- F01 (C06/C08, T17): `stockMarkingMethod` representa exclusivamente catálogo stock con procedencia F01/F05/F12 (MBK dye-sub), F01/F06 (MBK shine-through laser), F07/F08 (LPF shine-through laser); LPF dye-sub y laser opaco no acreditados por catálogo permanecen null. `markingMethod` es el método del contexto seleccionado, nulo sin declaración identificable, independiente de process y modo óptico. Vocabulario de técnicas de las combinaciones ratificadas: dye-sub y laser; los rótulos ópticos no son técnicas. La coincidencia de método es necesaria para evidencia aplicable; en las combinaciones de técnica fija, método contradictorio no aplica. La evidencia sintética exacta de otra técnica conocida en un contexto transmisivo no acredita viabilidad de fabricación. No se extrapola catálogo a custom. No se migra tácitamente historial antiguo sin método.
- F02 (C08/C11, T17): igualdad exacta no implica identidad completa. Se excluyen marcadores explícitos desconocidos (lista EN/ES normalizada para clasificación, no para igualdad), canal fuera de stock/custom, superficie no top y variante no identificada (incluye thumb-unspecified). Una variante identificada puede tener observación informativa sin elegibilidad de borrador. No autentica identidades libres ni interpreta todos los idiomas o expresiones posibles; el vocabulario de exclusión es finito.
- F03 (C08/C09, T18): escala declarada requiere kind=metric_artifact o editor_dimension, unit=mm, longitud positiva finita y referencia identificada. Sin tipo, con fuente meramente zoom/píxeles/porcentaje/ampliación/escala de pantalla o SVG nominal reconocido, la captura aceptada pasa a relative y measurementMm null; rechazo conserva rechazo sin mm. Historial literal permanece intacto. Referencia ambigua que mezcla una fuente métrica con zoom se rechaza conservadoramente; separar fuente métrica en reference y zoom auxiliar en observation. No es comprobación de autenticidad ni medición física, ni interpretación universal de texto libre. Ninguna evidencia sintética autoriza fabricación, tolerancia, región o exportación.

## TDD por interfaces S-P y S-G

Ciclos realizados en copia local del commit de entrada (los identificadores son commits locales de trazabilidad, no commits remotos individuales). Se conserva el historial y se prueban resultados públicos, sin mocks ni acceso a helpers privados. RED son fallos/errores observados en subcasos, no número de nuevos métodos. Las dos modificaciones en fixtures positivos V5 agregan método y tipo de referencia; no se debilitan expectativas.

| Ciclo | RED observado | GREEN local |
|---|---:|---|
| F01 identidad y catálogo | 6 errores | 9b149a6 |
| F01 técnica fija | 3 fallos | 2259e0a |
| F02 identidad incompleta | 8 fallos | bd500cb |
| F03 referencia métrica | 6 fallos | 5e7a04f |
| Integración dibujo/Guard/offset | PASS inicial, caracterización | 1870dd1 |
| F01 vocabulario técnica vs óptica | 4 fallos | c60e731 |
| F02 marcadores adicionales | 10 fallos | 4b667ae |
| F03 pantalla tipada | 14 fallos | 1f9c195 |
| F02/F03 equivalencias explícitas y nominal SVG | 11 fallos | 7024eac |

8 nuevos métodos, 31→39. Integración: CAL-01 original, región explícita y Drawing completo, original outside, candidato reposicionado +1 mm en X; cambio de método vuelve evidencia unverified aunque contención sea valid. Maestro intacto y producción false. Esto no certifica correspondencia ni calibra fabricante.

## Revisión y regresión

Skills mattpocock code-review, tdd y codebase-design. Dos revisiones internas diferenciadas (spec y standards); detectaron casos residuales de F01–F03, incluidos unknown provider, no consta, por confirmar, magnificación, px, percent/per cent y SVG nominal. Las reproducciones concretas se incorporaron a RED/GREEN; no se afirma cobertura universal de texto libre. No refactor general.

Entrada local sin modificaciones: 31/31 Profile Manager, 292/292 base, 13/13 diagnósticos, 29/29 casos de comparación no temporal (5+7+17), 79/79 hashes, pip check limpio. Entorno reconstruido tras reinicio con dependencias existentes (Python 3.12.16). Salida local: 39/39, 292/292, 13/13, 29/29, 79/79, pip check limpio y diff --check limpio. Aviso anyio anfitrión observado en pytest; no cambio de dependencias del proyecto. Sin certificación de latencias. Comandos: PYTHONPATH=/tmp/zks-cierre-deps:motor PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s profile_tests -v; python ci/check_baseline.py; python ci/run_audit.py (mismo entorno). Actions salida pendiente al crear commit; se registra resultado en issue #3 y PR #4.

Preservación: manifiesto 5914baac0819ed799e8aeb95b85cf0bd667046e9c4995cf32f58f18a6c5d0961, 12 contratos ratificados, 11 reservas abiertas, 5 AT, 70 celdas de matriz sin ejecución externa, 9 Wayfinder, OAS/KIS v1.3, GMK, Unicode, calibraciones, motor 5f y Q24 parcial. Sin nuevas dependencias, GUI, producción ni ampliación geométrica. O01 queda sin modificar por no formar parte de autorización F01–F03.

**Dictamen:** correcciones implementadas y regresión local conforme en alcance probado; revisión de suficiencia final y regresión bilateral requeridas antes del cierre formal. No iniciar LP-01.5 ni 5g.1; no fusionar PR #4. O01 requiere disposición explícita.
