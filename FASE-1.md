# Fase 1 — motor geométrico y preparación de TDD

Objetivo: una ruta vertical desde trayecto SVG editable hasta contorno final medible y validado, sin fuentes ni UI compleja como requisitos. No es aún implementación.

## Contrato propuesto
Entrada: geometría SVG admitida, unidad, lienzo, transformación, grosor y estilo de unión, región segura y anclaje. Salida: geometría rellena en mm, bounding box real, estado de contención, colisiones, offset aplicado, diagnósticos, SVG. Conservar original. Tolerancia digital provisional 0,001 mm. Toda operación se valida en la representación final. API local solo loopback. No permitir referencias externas en SVG.

## Secuencia de trabajo y pruebas de aceptación
1. Unidades y coordenadas: 6 mm = 22,6771653543 px = 17,0078740157 pt; comparar CAL-01/CAL-08. Probar viewBox con origen desplazado, escalas anisotrópicas explícitas y rechazo de dimensiones ambiguas. No inferir el tamaño de SVG sin unidades sin documentar la convención.
2. Geometría SVG: resolver transformaciones, paths, reglas nonzero/evenodd, curvas y primitivas. CAL-06a/b y CAL-07a/b equivalentes visualmente. Rechazar características no soportadas en vez de perderlas. Verificar miter, round, butt, stroke expandido y escalado.
3. Contención: rectángulo de 12 mm con margen 0,5 mm; área segura [0,5;11,5] en ambos ejes. Casos: dentro, tangente, fuera, giro que desborda, esquinas redondeadas y huecos de región. Comprobar que el contorno no sale incluso cuando el anclaje está dentro. Control de error de aproximación; si incierto, bloquear producción.
4. Reposicionamiento: mover un cuadrado visible de 4 mm con bbox [8,5;4;12,5;8] a x-1 mm como corrección mínima para región rectangular. Para un objeto más grande que la región, devolver 'no cabe'; nunca escalar sin autorización. Respetar anclajes semánticos y colisiones; si no hay solución, ofrecer variante.
5. Tipografía vertical: extraer Inter H real y normalizar a 3,5 mm, conservar escala de N/Ñ, O/Q; comparar línea base y caja de signos ¡ ! ¿ ?. No usar el mismo alto de caja para todos. Guardar offsets; aplicar y revalidar. Los SVG de la carpeta tipografia son fixtures, no un motor automático.
6. Exportación: contornos rellenos sin texto ni trazos dependientes, conservar huecos, mm y viewBox explícitos, validar relectura, exportación individual y compuesta. Los casos de calibración deliberadamente pueden tocar bordes o usar construcciones de diagnóstico; no son exportaciones de producción.
7. Spike de Inkscape Windows: localizar ejecutable, detectar versión y acciones con inkscape --actions-list; ensayar conversión a trayectos y consulta de dimensiones sobre copia temporal, comprobar salida y errores, sin sobrescribir original. Elegir biblioteca de geometría tras verificar equivalencia con fixtures. Fijar dependencias y pruebas offline. No probado en Windows aún.

## Definition of done de fase 1
Pruebas automatizadas reproducibles para unidades, transformaciones, huecos, expansión, contención irregular, reposicionamiento, errores y exportación; fixture real de glifos; separación de geometría válida y perfil verificado. Sin necesidad de implementar los 24 layouts o 39 fuentes todavía.

## Dependencias siguientes
OAS y laboratorio tipográfico → KIS y KLS → adaptadores de fabricante → interfaz y proyectos → editor completo. La calibración de importación puede hacerse en paralelo y no bloquea el motor experimental.

## Ampliación OAS v1.1
Incorporar los casos OAS-P01 a P11 de [OAS v1.1](OAS-v1.1.md) a los criterios de la fase tipográfica. En fase 1 preparar soporte de anclajes de componentes, bandas locales y transformaciones de grupo con validación. Los casos específicos de fuente se completan en fase 2.

## Ampliación v1.2
La [matriz OAS/KIS](MATRIZ-OAS-KIS-v1.2.md) amplía el repertorio de regresión; las pruebas ópticas específicas pertenecen principalmente a fases 2–3. En fase 1 basta preparar soporte de anclajes y grupos y la contención del contorno final. No iniciar una reconstrucción GMK antes de revisar la matriz con el usuario.

## Ampliación v1.3 — después de aprobación
Ticket GMK cerrado como decisión. El alcance de fase 1 no aumenta con los símbolos Unicode. Preparar pruebas de no acumulación de offsets (anclaje, óptico, manual y geométrico), preservación de grupos y contornos con huecos; medir y validar geometría final. No exigir resolver catálogo, cobertura, redibujo, pesos ópticos ni perfiles físicos para completar la primera ruta vertical. Ver [matriz v1.3](MATRIZ-OAS-KIS-v1.3.md) y [repertorio](REPERTORIO-UNICODE-KIS.md).

## Estado de ejecución v1.4 (corte 0.1)
11 ciclos RED/GREEN y 28 pruebas finales exitosas (Linux, Python 3.13.5). Implementados: unidades explícitas; SVG poligonal negro con grupos/transformaciones y relleno evenodd/nonzero; contención de polígonos y regiones con huecos; reposicionamiento mínimo rectangular sin deformación; detección básica de colisión; cuatro offsets desde el maestro, modo manual de sustitución explícito; exportación experimental individual con relectura. Se rechazan las características SVG aún no admitidas. Shapely/GEOS es candidato provisional. Pendientes curvas/arcos con error acotado, expansión de trazos, primitivas, grupos semánticos, resolución de colisiones y anclajes, fixture Inter procesado por motor, exportación compuesta/multicolor, Windows/Inkscape y robustez. Ver motor/LEEME.md y TDD-LOG.txt. Fase 1 sigue abierta; producción bloqueada.

## Traspaso v1.5 — validación multiplataforma y siguiente corte
El motor v0.1 y las 28 pruebas no cambian. La validación Windows comunicada por el usuario (Python 3.15.3, Shapely 2.2.0, GEOS 3.14.1) es 28/28; Linux repite 28/28 con las dependencias originales. Ver [entornos](motor/VALIDACION-ENTORNOS.md). Esto resuelve instalación y pruebas básicas Windows, no el spike Inkscape Windows del paso 7. La frase inicial «No es aún implementación» describe el plan histórico; el estado actual es implementación parcial. Siguiente corte: [plan TDD v0.2](motor/PLAN-TDD-v0.2.md) con maestro curvo preservado y análisis de error físico controlado. Tolerancia 0,001 mm provisional, no garantizada. Requisitos funcionales, prioridades y definición de terminado intactos. Producción bloqueada.

## Traspaso v1.6 — corte v0.2 experimental
16 ciclos RED/GREEN adicionales, 61 pruebas finales Linux; Windows v0.2 pendiente. Se añadieron curvas, arcos, primitivas, stroke, aproximación adaptativa, diagnósticos y exportación dual experimental. Se conserva el SVG original; la geometría de análisis no lo reemplaza. Aplanado ideal con cota asignada de 0.00025 mm, sin acreditar error total de 0.001 mm. Topología y expansión de curvas no certificadas; Guard conservador bloquea decisiones sobre Drawing incierto. Ver motor/RESULTADOS-v0.2.md. Fase 1 continúa abierta, sin producción ni cambios funcionales OAS/KIS.

## Traspaso v1.7 — primer corte v0.3
Windows v0.2 confirmado por usuario (61/61, 0,37 s). Motor v0.3 parcial: 12 RED/GREEN y 6 caracterizaciones, 79/79 Linux. Referencia racional por segmento, envolventes y semiplanos, testigos de relleno, topología y cota Hausdorff para casos de correspondencia exacta, soporte de elipses y stroke recto acotado, exportación experimental con decimal exacto. No se generaliza a todos los SVG; producción permanece bloqueada. Ver motor/RESULTADOS-v0.3.md y motor/PLAN-TDD-v0.3.md. Fase 1 abierta; no modifica requisitos funcionales, prioridades ni decisiones OAS/KIS.

## Traspaso v1.8 — v0.4 parcial
Windows v0.3 confirmado 79/79, 0,80 s. Linux v0.4 90/90; 5 RED/GREEN y 6 caracterizaciones. Correspondencia decimal de análisis y referencia mediante perturbación acotada y topología, segunda referencia euclídea, sintaxis relativa/suave, rotación por cuadrantes y Guard para regiones no convexas separadas con huecos. Ver motor/RESULTADOS-v0.4.md. No altera el contrato funcional; no certifica todos los SVG ni precisión física. Windows v0.4 pendiente. Fase 1 abierta, producción bloqueada.

## Traspaso v1.9 — v0.5 parcial
Windows v0.4 confirmado 90/90, 2,20 s. Linux v0.5 97/97; cuatro RED/GREEN, cuatro caracterizaciones y siete pruebas nuevas. Una expectativa histórica actualizada. Refinamiento común de cuerdas, separación convexa, extremos racionales/algebraicos para Guard convexo con topología de referencia certificada. No generaliza a todas las subdivisiones, rotaciones o arcos. No acredita colocación/colisión, ni producción, ni precisión física. Ver motor/RESULTADOS-v0.5.md. Windows v0.5 pendiente. Fase 1 abierta.


## Punto de control documental v1.9.1
Motor v0.5 sin cambios: Windows 97/97 (2,61 s, evidencia del usuario); Linux 97/97 repetido (3,21 s). Benchmark Windows con cinco casos certified/valid. El siguiente corte técnico es v0.6, según [plan](motor/PLAN-TDD-v0.6.md). No se completó todavía la Fase 1 ni se desbloqueó producción. No cambian las decisiones funcionales ni la definición de terminado.

## Traspaso v2.0 — motor v0.6 parcial
Linux 120/120, Windows v0.6 pendiente. Tres ciclos RED/GREEN: intervalos racionales y seno/coseno con cota demostrable, Guard convexo de path rotado y suma de cotas con homotopía afín invertible y correspondencia nominal. Ver [resultados](motor/RESULTADOS-v0.6.md). Los cortes 4–10 permanecen abiertos. No se modifican criterios de aceptación de Fase 1, OAS/KIS ni decisiones Wayfinder. Producción bloqueada; UI no iniciada.

## Traspaso v2.1 — corte 4 parcial
Windows v2.0 confirmado 120/120 (3,38 s), sin conflictos y con ambos benchmarks reproducidos. Linux v2.1 142/142; siete ciclos RED/GREEN y 15 caracterizaciones. Se prueba contención de segmentos elípticos cerrados por su cuerda en regiones convexas, sin acreditar error total de análisis. Ver motor/RESULTADOS-v0.6-CORTE4.md. No se completó corte 4 ni Fase 1. Windows v2.1 pendiente, producción bloqueada, UI no iniciada; decisiones funcionales y criterios de aceptación intactos.
