# Motor v0.6 — candidato ZKS v2.7 / 4B.2b.5

Referencia consolidada: `../AUDITORIA-RAMA-CUADRATICA-v2.7.md` y `../MATRIZ-ADVERSARIAL-v2.7.md`. El motor sigue siendo el de v2.6; esta versión de paquete añade pruebas y documentación de auditoría.

Base v2.6 160; checkpoint 5c.2 214; nuevas 78 (62 selección/relleno, 13 afines, 3 límites); total Linux 292/292 en 12,29 s. Diagnósticos explícitos 13/13 en 2,52 s, fuera de la regresión. 29 casos de tres benchmarks mantienen columnas no temporales respecto de v2.6 Linux. Se ejecutó pip check Linux: conflicto global MoviePy/Pillow, no del motor. Windows 214/214 previo comunicado por usuario; candidato 292 pendiente de ejecución Windows.

Los positivos de arcos mantienen unverified y None, incluso con Guard valid/outside. No se amplía repertorio geométrico ni se modifica producción. Q24 parcial; cobertura residual de D09/D10, Q11/Q18/Q19/Q20 y D01–D08 no definidas individualmente. No se afirma auditoría externa, ni cierre general 4B.2b.4, ni Fase 1. Véanse registros de corte para detalles y evidencias.
