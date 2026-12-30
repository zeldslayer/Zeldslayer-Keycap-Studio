# Plan de consolidación v2.7 — pendiente de ejecución
Objetivo: buscar contraejemplos de certificación incorrecta, no ampliar capacidades. Base 160 pruebas. Leer las skills mattpocock-skills/code-review y tdd antes de ejecutar; si no están accesibles, declarar limitación. Revisar GLOSSARY/ADR si existen.

| Bloque | Revisión |
|---|---|
| 4B.2b.5a | _Q3: exactitud, igualdad, signos, conversión intervalar, límites de coeficientes |
| 4B.2b.5b | Q positiva definida, adjunta/determinante, sistema de centro único, pertenencia exacta, ausencia de corrección SVG |
| 4B.2b.5c | Selección large/sweep, orden cíclico, cobertura una vez, relleno, multiplicidad y diámetros |
| 4B.2b.5d | Transformaciones afines, singularidad, reflexión, soporte y redondeo exterior |
| 4B.2b.5e | Matriz Q01–Q25, límites de recursos y fallos conservadores |
| 4B.2b.5f | Regresión, benchmarks, documentación, validación cruzada |

Revisar certification.py (_Q3, _arc_ring_quadratic, rutas alternativas), intervals.py, svg.py, guard.py y pruebas de arcos. Comprobar que cada arco pertenece a la elipse demostrada, no solo sus extremos. Derivar resultados esperados de geometría independiente, no de GEOS ni de la implementación auditada. Verificar que las ramas alternativas no eludan restricciones. Examinar si los límites se aplican antes de operaciones costosas; no confundir límite de coeficientes con garantía temporal.

Procedimiento: verificar SHA256SUMS; ejecutar baseline y guardar entorno; revisar demostraciones y código; registrar hallazgos con severidad, ubicación, contraejemplo y efecto; ejecutar matriz mediante seams públicos acordados; si falla un comportamiento exigido, conservar RED real, corregir mínimamente y ejecutar GREEN y regresión. Si pasa inicialmente, caracterización, no RED artificial. No modificar pruebas previas para ocultar regresiones. Refactor separado. Distinguir rechazo del importador de Guard uncertain. Documentar casos no cubiertos.

Cierre: ningún defecto crítico conocido sin resolver; si no se puede resolver, bloquear cierre y explicar. Preservar 160 pruebas, pins, estados y cotas anteriores salvo corrección justificada. Ejecutar tres benchmarks y comparar columnas no temporales. Entregar AUDITORIA-RAMA-CUADRATICA-v2.7.md, matriz actualizada con evidencia, RESULTADOS-v0.6-CORTE4B2-v2.7.md, TDD-LOG, benchmarks, entorno, VALIDACION-ENTORNOS, HANDOFF, ZIP y SHA256. Validación Windows del candidato posterior a entrega. No declarar auditoría externa ni cierre general 4B.2b.4. Después de consolidación, evaluar 4B.2c.

## Actualización vigente: candidato local 5f
El plan programado se ha ejecutado en Linux con alcance documentado: 292/292, 13 diagnósticos separados, tres benchmarks comparados. Sin cambios de motor. La matriz final conserva parciales y casos no aislados; Q24 permanece parcial. D01–D08 no tenían definiciones individuales en el traspaso. Candidato experimental listo para validación Windows, no liberación ni auditoría externa. Ver `AUDITORIA-RAMA-CUADRATICA-v2.7.md`, `motor/RESULTADOS-v0.6-CORTE4B2-v2.7.md` y cortes 5c.2 final–5f. No iniciar 4B.2c hasta revisar esa validación y los riesgos residuales.
