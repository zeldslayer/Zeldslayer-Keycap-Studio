# ZKS v2.7 — consolidación de la rama cuadrática

## Dictamen del candidato local
La auditoría programada de 4B.2b.5a–5f ha producido un **candidato acumulativo experimental**, no una liberación de producción. En los escenarios revisados no se ha demostrado un defecto de certificación que exija modificar el motor. La regresión Linux final es 292/292, frente a 160 de base v2.6, y los 13 diagnósticos explícitos pasan aparte. Los 29 casos de tres benchmarks conservan todas las columnas no temporales respecto a v2.6 Linux. Windows validó 214/214 antes de las 78 nuevas caracterizaciones; falta validar el candidato final. La matriz Q01–Q25 está revisada con límites, no universalmente probada. Q24 sigue parcial. Se mantienen abiertos Fase 1, la auditoría externa independiente y la consolidación general 4B.2b.4.

## Método y referencias
Base fija: ZIP de traspaso 5c.2 con 200 hashes de entrada correctos y módulos geométricos conservados. Se consultaron `mattpocock-skills/code-review` y `mattpocock-skills/tdd` en esta sesión. Se adapta la revisión a dos ejes (Standards/Spec) sin subagentes, Git ni tracker: no se atribuye el flujo formal completo ni revisión independiente. Los seams preacordados son `import_svg` (admisión, estado de análisis) y `assess_containment` (Guard del maestro, no correspondencia). Diagnósticos internos se mantienen fuera del descubrimiento ordinario. Las referencias son SVG 2 W3C (semántica de arcos y reglas de relleno) y derivaciones racionales/geométricas independientes, documentadas en los cortes. Decimal con 60/65 cifras se usa solo para fixtures de soporte con márgenes finitos, no como certificador ni oráculo intervalar universal.

## Standards — revisión directa
- **Sin incumplimiento demostrado del contrato de dependencias/alcance.** No se cambia ningún módulo del motor, ningún pin, ninguna prueba previa ni los activos del diseño. Los tres nuevos módulos de test usan biblioteca estándar, pytest y Shapely ya presentes. Se reusan helpers de pruebas existentes; la repetición de literales de soporte ya acordados no justifica refactor de código de producción dentro del corte.
- **Limitación de trazabilidad metodológica:** el ZIP no contiene historial Git ni definición individual de D01–D08. Comparación por hashes y revisión del texto de especificación; no se simula diff de commits ni independencia entre revisores.
- **Riesgo de recursos ya conocido, no defecto nuevo:** `certification.py` `_Q3.__post_init__` aplica el presupuesto tras operaciones, y `svg.py` construye el análisis antes de `certify`. No confundir límite de representación con presupuesto de tiempo/memoria. AC04b y AC10b/c fundamentan la salvedad. Q24 permanece parcial.

## Spec — revisión directa
- 5a: exactitud de Q(sqrt(3)), igualdad estructural, intervalos exteriores y límites; se mantiene rechazo conservador cuando no hay signo seguro. 5b: Q definida positiva, pertenencia exacta y centro único. 5c: soporte estricto de cuerdas y sweep coherente implican orden cíclico; la prueba de signo de centro/large elige una vuelta; winding ±1 implica equivalencia nonzero/evenodd en ese caso. Se prueba que una ruta de tapa/par no certifica prefijos de anillos incompatibles. 5d: soporte afín independiente, reflexión y singularidad, desbordes de 1e-4/1e-7 y tangencia. 5e: matriz y límites. 5f: regresión, tres benchmarks y candidato. Detalles y contraejemplos conservadores en `motor/auditoria-v2.7/`.
- **Cobertura parcial de escenarios:** D09 no aísla diámetro exacto no circular Q3 en anillo de 3+ vértices; D10 no circular no llega al umbral intervalar; Q11 y Q20 no exploran familias arbitrariamente próximas a degeneración genuinamente cuadrática. D01–D08 no tienen definición individual disponible. Q24 no demuestra alcanzabilidad natural del límite algebraico. Se preservan todas estas limitaciones en la matriz, sin reinterpretarlas como ausencia universal de defectos.
- **Sin ampliación de capacidad:** producción sigue bloqueada, GUI no iniciada, maestro original/GEOS/referencia separados, Guard valid/outside no implica topología certificada ni cota de correspondencia. No se cambia la tolerancia digital ni se introduce una tolerancia de desborde. No se introdujo SymPy.

Resumen de revisión: ningún defecto crítico demostrado en el alcance examinado; Standards conserva riesgo de recursos y limitación de trazabilidad, Spec conserva huecos de cobertura y validación cruzada. Son ejes separados; no es un resultado de dos revisores independientes. Un error de autoría (NameError en test nuevo de Q23) quedó registrado y se corrigió en el test, no en el motor. No se fabricaron ciclos RED/GREEN.

## Resultados
| Bloque | Evidencia |
|---|---|
| Entrada | 200 hashes correctos; 214 Linux y Windows usuario |
| 5a.2 | 13 diagnósticos separados Linux, 2,52 s |
| 5c.2 | 62 nuevas, 1,38 s; 32 combinaciones adicionales de cuatro vértices/relleno, diámetros, inversión, rutas |
| 5d | 13 nuevas, 0,72 s |
| 5e | 3 nuevas, 0,42 s |
| 5f | 292/292, 12,29 s, 3 benchmarks, 29 casos idénticos sin tiempos |

Linux: Python 3.13.5, Shapely 2.1.2, GEOS 3.13.1, NumPy 2.3.5, pytest 9.0.2. `pip check` global no limpio por MoviePy 2.2.1/Pillow 12.3.0, ajenos al motor. No se altera el entorno. Windows objetivo según pins existentes: Python 3.15.3, Shapely 2.2.0, GEOS 3.14.1, NumPy 2.5.5, pytest 9.2.0. No se ejecutó en Windows este candidato.

## Puerta de salida
Ejecutar en Windows `VALIDAR-v2.7-WINDOWS.ps1`, conservar salida real de entorno, pip check, 78 casos nuevos, suite de 292, 13 diagnósticos y los tres benchmarks. Comparar estados, conteos y cotas, investigando discrepancias entre entornos. Solo después consolidar documentalmente la validación cruzada y evaluar si procede 4B.2c, sin ampliar alcance ni cerrar automáticamente 4B.2b.4. Q24 no se promueve a completo por el éxito de la regresión. El paquete no contiene una aplicación de producción.
