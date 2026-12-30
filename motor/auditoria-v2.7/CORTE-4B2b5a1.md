# Corte 4B.2b.5a.1 — Exactitud algebraica
Estado: revisión algebraica y caracterización pública ejecutadas; sin defectos demostrados. No cierra 5a.2 ni la auditoría integral.

## Standards
_Q3 en certification.py: representación por dos Fraction en la ruta auditada. Suma componente a componente; negación y resta exactas; producto (ac+3bd, ad+bc); división por racional no nulo componente a componente. La igualdad estructural es igualdad algebraica porque sqrt(3) es irracional: si a+b sqrt(3)=0 con b distinto de cero, sqrt(3) sería racional. No se necesita tolerancia de igualdad. No se observó incumplimiento demostrado en estas operaciones. El límite posterior a la operación sigue siendo un riesgo de recursos para 5a.2; no equivale a presupuesto temporal. No se probaron directamente métodos privados ni todos los posibles operandos. Revisión directa, sin subagentes ni historial git en el ZIP.

## Spec
Seams acordados: import_svg y assess_containment. Diez caracterizaciones nuevas, todas verdes desde su primera ejecución; ningún RED/GREEN ni cambio de motor. Se comprueba equivalencia de ángulos negativos y superiores a 360, intercambio de ejes, cancelación de desplazamientos relativos, desigualdad por signo de término irracional, perturbación de radio y vértice de 1e-10, y cinco regiones de soporte. No se afirma cobertura exhaustiva de Q01–Q25; evidencia parcial Q10/Q12 y pertenencia. Los estados unverified y None se preservan.

## Referencia independiente
Para el fixture de tres arcos, el primero tiene cuerda horizontal de semilongitud h=1.5125 y punto medio (6,2). Con r=2.8721, s=1.3055, A=(3r²+s²)/4, C=(r²+3s²)/4, B=(r²-s²)sqrt(3)/4, el centro seleccionado por sweep positivo y arco menor es (6+kB,2+kC), k=sqrt((1-C h²/(r²s²))/C). Los extremos del soporte son centro ± (sqrt(A),sqrt(C)) por coordenada. Evaluación Decimal de 60 cifras, independiente de GEOS y del motor: centro (7.047544328417656987...,3.2348); extremos x 4.476007556368694044... y 9.619081100466619929..., y 1.4071 y 5.0625. Las cajas de prueba se separan de estos extremos por márgenes del orden de 1e-7; no se pretende certificar tangencia ni redondeo intervalar con Decimal. La perturbación del vértice se exige conservadora, no se declara SVG inválido.

## Evidencia
Baseline 160 passed in 3.57s; 10 nuevas passed in 0.12s; regresión 170 passed in 3.61s. Manifiesto original verificado antes de agregar pruebas. No se cambian pins, código fuente, Wayfinder, repertorio ni exportación. Pendientes: conversión intervalar y límites (5a.2), resto de bloques, benchmarks finales y Windows candidato. El paquete es un checkpoint, no candidato final.
