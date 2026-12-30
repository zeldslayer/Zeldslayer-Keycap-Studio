# Corte 4B.2b.5a.2 — Recursos y conversión intervalar
Cierre documental del alcance experimental; Q24 parcial. Sin cambios de motor.

## Evidencia
Manifiesto de entrada: 189 archivos, cero errores en Windows (consola del usuario); comprobado también en Linux. Baseline Linux reproducida: 170 passed in 3.65s. Windows: 170 passed in 3.46s, pip check limpio. Python Windows 3.15.3, pytest 9.2.0, GEOS 3.14.1 (entorno previamente comunicado). Linux Python 3.13.5.
Diagnósticos explícitos AC01–AC10 y AC04b/AC10b/AC10c: 13 passed in 0.42s en Linux. Windows complementarios: 3 passed in 0.50s; no se atribuye ejecución Windows de los diez primeros sin registro aquí.
AC04b: producto Fraction observado de 8191 bits antes del rechazo. AC10b: 100 SVG, pico 2117 bits, cero excesos. AC10c: inyección activa el constructor real y Guard devuelve uncertain, cota None. No prueba alcanzabilidad natural. AC10 comprueba límite léxico, no algebraico.

## Standards y Spec
Interval usa retícula 10^-36 y límite absoluto 10^60. Floor inferior y ceil superior son exteriores incluso para negativos; producto toma los cuatro extremos; raíz usa isqrt y ajuste superior. Por composición, si no hay rechazo, L <= a+b sqrt(3) <= U. Cancelación puede ensanchar el intervalo, no justificar signo falso. Oráculo diagnóstico compara signos mediante cuadrados racionales, sin GEOS. El límite de 4096 bits es posterior a la operación, no una garantía temporal ni cota de todos los intermedios. El máximo muestral 2117 no es cota global. Severidad: limitación de recursos, sin certificación incorrecta demostrada. No se justifica RED/GREEN. Diagnósticos privados separados del descubrimiento pytest habitual; revisión directa, no auditoría externa ni subagentes independientes. Q24 permanece parcial hasta consolidación.
