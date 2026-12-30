# 4B.2b.5e — matriz adversarial y recursos

**Estado:** revisión local Q01–Q25 con evidencia y límites explícitos; 3/3 nuevas caracterizaciones (0,42 s). Q24 continúa parcial. Ver `MATRIZ-ADVERSARIAL-v2.7.md` y `test_audit_limits_v27.py`.

Q11: dos círculos de radio entero r=1000001 con centros (0,0),(2,2000); comparten (r,0). El segundo vértice nuevo (2,r+2000) está en el segundo círculo, no en el primero. Escalado 1e-6 mm: separación ≈0,002 mm frente a radio ≈1 mm. La referencia usa igualdad exacta de cuadrados. Resultado conservador. No cubre centros arbitrariamente próximos ni una elipse genuinamente cuadrática.

Q23: círculo de radio 32045=5·13·17·29. Enumeración entera de puntos x²+y²=r², selección de 64 o 65 vértices distintos; se comprueba orden estricto por productos cruzados enteros y centro interior para todas las cuerdas. Transformación scale(0.0001). Control 64 arcos valid y outside con extremos independientes; 65 sin certificado. Observación pública adicional ejecutada: 65 importado, NoneType/unverified/None/uncertain. Aísla mejor el umbral que un recorrido con vértices repetidos, aunque es círculo y no prueba todas las rutas ni que el límite actúe antes de aplanar GEOS. La primera ejecución de las tres pruebas tenía NameError en el test de 64 (faltaba importar zks_geometry como z); se conserva `5e-test-authoring-error-linux.txt`. Se corrigió solo la importación del test nuevo y se repitió: 3/3. No se interpreta ese error de autoría como RED de comportamiento ni GREEN de motor.

## Recursos y riesgos
- `_Q3.__post_init__` limita cada numerador/denominador a 4096 bits tras construir la operación. AC04b observa 8191 bits en un producto previo al límite. AC10b 100 SVG, pico muestral 2117 bits, 0 excesos; AC10c inyección del guard real (no evidencia natural). Q24 parcial, sin inferir una cota temporal o alcanzabilidad natural.
- Límite léxico de número, límites de tamaño SVG, profundidad, elementos, puntos, y de 64 arcos de referencia son capas distintas. La construcción del análisis se realiza antes de `certify`; un límite de certificado no garantiza coste bajo de importación. Se mantienen los límites existentes sin ampliarlos.
- Convexidad estricta de la región, máximo de 64 vértices de referencia para semiplanos, regiones con huecos/múltiples y presupuestos intervalares pueden producir uncertain; esto no demuestra imposibilidad matemática. No se añade una estrategia para resolverlos.

No se detectó certificación incorrecta reproducible en el conjunto nuevo. Riesgos abiertos: Q24, cobertura Q11/Q18/Q19/Q20 limitada, variantes no enumeradas y tiempo/memoria adversarial no acotados de forma global. No se declara auditoría externa.
