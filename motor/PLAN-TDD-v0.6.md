# Plan TDD propuesto v0.6 — intervalos, transformaciones y Geometry Guard

Estado: pendiente de implementación. Base congelada v0.5, 97/97 en Windows y Linux. El objetivo es ampliar certificación sin sacrificar corrección; la aceptación de la fase no depende de forzar todos los cortes en una sesión. Requisitos superiores en `../ESPECIFICACION.md` y `../FASE-1.md`. Límites y métodos actuales en `RESULTADOS-v0.5.md`.

## Seams públicos
Reutilizar `import_svg` / `Drawing` (certificado, cota y topología del maestro importado); `assess_containment` (contención efectiva, no fabricación); `export_svg` / `export_master_svg` (exportación experimental y relectura, no producción). La API de colocación `reposition_rectangle`, `place_from_master`, `Offsets`, y `collides` ya existe, pero actualmente rechaza o declara incierto un Drawing no poligonal. Mantener contrato existente; cualquier extensión pública se debe documentar antes del test y distinguir de decisiones funcionales aprobadas. La aritmética interna se comprueba preferentemente por comportamiento observable de estas interfaces. No usar `.geometry` para esquivar la incertidumbre.

## Cortes incrementales (orden recomendado)
| Corte | Conducta verificable | Límite / contraejemplo |
|---|---|---|
| 1 | Rotación no cuadrantal de un maestro simple: Guard demuestra contención con margen real mediante intervalos rigurosos de seno/coseno. | Caso analítico 30°, comparar con valores algebraicos independientes; aún no implica cota total ni topología. |
| 2 | Guard demuestra desborde de maestro rotado cuando una frontera efectiva está fuera. | Cercanía al límite no resuelta => uncertain, no perdonar por tolerancia. |
| 3 | Cota de error en controles transformados y acumulación con aplanado y correspondencia. | Transformación anidada con centro decimal, anisotropía/cizalla; preservar winding y huecos, no declarar certificado si no hay prueba topológica. |
| 4 | Arcos elípticos SVG generales: testigo o envolvente rigurosa de un caso sencillo, después radios corregidos, rotación y flags. | No confundir el arco con la elipse completa; rechazar ruta de certificación si un caso degenerado no tiene prueba. |
| 5 | Traslación de maestro certificado y revalidación sin perder fuente ni duplicar offsets. | Error de redondeo acumulado y posición final comprobada; sin mutación del original. |
| 6 | Reposicionamiento rectangular de maestro certificado sin escalar ni rotar. | Demostrar contención y separación final; no_fit solo con evidencia, uncertain si no se prueba. |
| 7 | Representación racional explícita de región segura, si se decide un contrato compatible. | Diferenciar 3/10 exacto de binary64 0.3; mantener semántica actual de Shapely. |
| 8 | Colisiones entre maestros certificados: separación demostrada o testigo de intersección. | Nunca concluir no colisión por dos aproximaciones sin cota; contacto entre leyendas independientes no autorizado. |
| 9 | Expansión certificada de trazo curvo cuando se pueda demostrar contorno final. | Cap/join/miter, cierre de huecos y autointersecciones, topología y presupuesto. |
| 10 | Ampliar correspondencia no anidada si hace falta; regresión y benchmark representativo. | No sustituir demostración por distancia de GEOS o muestreo; límites computacionales documentados. |

## Guía técnica provisional para cortes 1–3 (no es código ni decisión Wayfinder)
Usar intervalos de extremos `Fraction` o equivalente con redondeo hacia fuera demostrable. Para π, reducción angular y seno/coseno, elegir cotas con demostración (p. ej. identidad de Machin y resto alternante, Taylor tras reducir argumento); no usar un valor de `math.pi` ni `math.sin/cos` como oráculo de certificación. Cuadrantes exactos conservan ruta racional actual. Presupuestar coste de intervalos y bit-length; limitar subdivisión y número de operaciones. Acreditar que la transformación de cada control y la propagación de intervalos en composición contienen los valores ideales. Separar incertidumbre de transformación, error de aplanado y error de correspondencia. Guard puede probar contención con envolventes y semiplanos si son suficientes; un testigo de desbordamiento debe pertenecer a la geometría efectiva. La cota de frontera no acredita por sí sola topología del relleno. Una prueba válida para polígonos convexos no se extiende automáticamente a regiones con huecos. Preservar las rutas racionales existentes y el objetivo de 1/1000 mm sin usarlo como permiso de desbordamiento.

## Loop y aceptación
- Reproducir las 97 pruebas; después una prueba nueva de comportamiento público → RED por causa esperada → implementación mínima → GREEN. No escribir toda la batería antes de implementar. Añadir caracterizaciones negativas por separado; no presentarlas como RED/GREEN.
- Si una prueba histórica expresa una limitación que se resuelve, registrar su versión anterior, motivo y nueva expectativa fuerte; no eliminar casos adversos. La suite debe conservar todas las garantías previas, no solo su recuento.
- No introducir dependencias nuevas sin justificación; no modificar pins en silencio. Verificar fuente original, geometría GEOS y referencia independiente. Documentar matemática, supuestos, propagación, agotamiento de recursos, casos no resueltos y discrepancias entre plataformas.
- Repetir suite y benchmark v0.5; agregar casos nuevos medidos por separado. Windows: evidencia del usuario, Linux: ejecución real; no inventar resultados. Comparar tiempos sin atribuir causalidad al SO. Auditoría independiente sigue pendiente.
- Mantener producción bloqueada y conservar edición de borradores inválidos. El cierre de Fase 1 exige además el conjunto de requisitos de `../FASE-1.md` (modelo editable, tipografía, composición, spike/calibración). No iniciar UI para compensar estas carencias.
- Entrega siguiente: código y pruebas, `RESULTADOS-v0.6.md`, registro TDD acumulado, validación de entornos, API y benchmark, handoff y ZIP v2.0 con SHA256. Si solo hay un corte parcial, etiquetarlo explícitamente.

## Ejecución v2.0 (v0.6 parcial)
Cortes 1–3 completados para el subconjunto documentado en RESULTADOS-v0.6.md (3 ciclos RED/GREEN, 120 pruebas verdes en Linux). Windows pendiente. Continuar corte 4 después de la validación; cortes 4–10 mantienen sus requisitos y fronteras. No se modifica el contrato Wayfinder. La ruta intervalar no certifica todavía primitivas, arcos, stroke ni regiones no convexas. No desbloquear producción.

## Ejecución v2.1 (corte 4 parcial)
Windows v2.0 confirmado por usuario, 120/120 y benchmarks coincidentes; no repetirlo. Se implementa primera parte del corte 4 en siete ciclos RED/GREEN y 15 caracterizaciones (142/142 Linux). `ArcCapCertificate` permite Guard convexo con prueba de segmento elíptico cerrado por cuerda, radios corregidos, rotación interna/afín y flags; NO acredita análisis GEOS. Ver RESULTADOS-v0.6-CORTE4.md. Pendiente ampliar arcos combinados, topología y correspondencia/cota total. Cortes 5–10 pendientes. Windows v2.1 pendiente. Producción bloqueada y UI no iniciada.
