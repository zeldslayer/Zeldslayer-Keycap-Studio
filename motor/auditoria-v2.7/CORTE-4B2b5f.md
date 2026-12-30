# 4B.2b.5f — regresión y candidato acumulativo

**Estado:** candidato experimental Linux preparado; validación cruzada Windows pendiente. No se cierra Fase 1 ni 4B.2b.4 general.

| Evidencia | Resultado observado |
|---|---|
| Manifiesto de entrada | 200/200 OK |
| Baseline Linux | 214/214, 21,98 s |
| Diagnósticos separados Linux | 13/13, 2,52 s |
| 5c.2 nuevas | 62/62, 1,38 s |
| 5d nuevas | 13/13, 0,72 s |
| 5e nuevas | 3/3, 0,42 s |
| Regresión final Linux | 292/292, 12,29 s |
| Benchmarks base / rotación / arc Guard | 5 / 7 / 17 casos; 29 en total, todas las columnas no temporales idénticas a v2.6 Linux |
| Windows de entrada, comunicado por usuario | 214/214, 3,71 s; pip check limpio; 16 nuevas previas 0,25 s |
| Windows candidato | Pendiente: 292 pruebas, 13 diagnósticos separados, 3 benchmarks |

Archivos de salida reales: `5f-regresion-linux.txt`, `5f-pip-check-linux.txt`, `5f-comparacion-benchmarks.txt`, `../ENTORNO-v2.7-LINUX.txt`, `../BENCHMARK-v2.7-BASE-LINUX.txt`, `../BENCHMARK-v2.7-ROT-LINUX.txt`, `../BENCHMARK-ARC-GUARD-v2.7-LINUX.txt`. Los tiempos son descriptivos, sin control de carga ni umbral. El pip check Linux devuelve código 1 por MoviePy/Pillow global, ajeno a los pins del motor; no se afirma entorno limpio ni se reinstala nada.

Conservación: se verifica contra el manifiesto y ZIP de entrada la identidad de archivos previos fuera de los documentos actualizados explícitamente; véase `5f-integridad-cambios.txt`. Todos los módulos geométricos, las pruebas existentes, pins, nueve rondas Wayfinder, OAS/KIS v1.3, calibraciones, tipografía, repertorio Unicode y referencias GMK se conservan. Se mantiene exportación de producción bloqueada y GUI no iniciada. El paquete no incluye venv ni cachés generadas.

Revisión `code-review` y TDD: ambas skills consultadas de forma explícita. Se adaptan Standards/Spec a revisión directa contra ZIP verificado y documentos locales porque no hay historial Git, tracker configurado ni subagentes independientes disponibles. No se ejecutó el flujo formal de comparación Git/parallel subagents. Las tres suites nuevas son caracterizaciones del comportamiento actual; no hubo defecto demostrado ni ciclo RED/GREEN del motor. Un error de importación en el test nuevo fue corregido y registrado. Se mantienen los seams ya acordados `import_svg` y `assess_containment`; no se incrementa la regresión con diagnósticos internos.

Para validar en Windows, extraer en carpeta nueva, verificar manifiesto y ejecutar `VALIDAR-v2.7-WINDOWS.ps1` (script no ejecutado aquí). No cambiar el entorno virtual si coincide con pins. Los estados/cotas deben revisarse, pero discrepancias interplataforma de correspondencia numérica no se interpretan sin análisis. No se afirma auditoría independiente externa. Después de validar, revisar riesgos residuales y decidir si procede 4B.2c; no iniciarlo automáticamente.
