# ZKS-LP-01.3 — Matriz de calibración digital, revisión arquitectónica y criterios de aceptación TDD

Fecha: 2026-12-29 (Lima). Estado: planificación técnica ejecutada; propuesta de interfaz y criterios para aprobación técnica previa a LP-01.4. No es implementación ni calibración efectiva. Se mantienen 12 contratos ratificados y 11 reservas abiertas. No fusionar PR #4 ni iniciar 5g.1.

## 1. Preflight y alcance

- Base 5f `06aabe3baf60de4aca23f69ba4714d2d60ad1c9a`; main idéntico; PR #4 borrador, no fusionado; cierre LP-01.2 en `4d9b3e350a991871c706b9f55b77aaccaec4bf0b`, dos documentos añadidos y ningún archivo anterior cambiado. [Actions #8](https://github.com/zeldslayer/Zeldslayer-Keycap-Studio/actions/runs/52653749421) cuatro trabajos success (ejecución anterior).
- Fuentes: [LP-01.1](ZKS-LP-01.1-AUDITORIA.md) blob 340773392b9a54012523f196e2068d7c66d605c9, [LP-01.2-CIERRE](ZKS-LP-01.2-CIERRE.md) blob 991e1dcbc89e5cd908fa9e6cedb76725ab8a463d; 12/12 filas Sí y 11/11 abiertas, IDs contiguos. Issue #3 y AGENTS vigentes.
- Lectura de copia local 5f, `python public/ci/check_baseline.py`: 79 hashes OK; manifiesto local idéntico al remoto `ci/baseline.sha256` (SHA256 5914baac0819ed799e8aeb95b85cf0bd667046e9c4995cf32f58f18a6c5d0961). El manifiesto incluye los 14 SVG, configuración, especificación y motor examinados. Se revisó el código fuente, no se ejecutaron nuevas pruebas ni se modificó la copia local.
- [ESPECIFICACION](../../ESPECIFICACION.md), [configuración](../../config-inicial.json), [calibración original](../../calibracion/LEEME.md), [motor](../../motor/zks_geometry/), [AGENTS](../../AGENTS.md). Se consultaron mattpocock-skills/tdd y codebase-design; code-review como referencia de alcance, no una auditoría de diff de implementación ni una auditoría externa independiente.
- Solo las cinco combinaciones LP-01…LP-05, 1u superior estándar como prioridad. Variantes documentadas informativas, no nuevas geometrías. Esta etapa es matriz y revisión, no importaciones en editor, contacto, muestras, nueva investigación de disponibilidad ni mediciones.

## 2. Matriz de calibración

### 2.1. Combinaciones y condiciones de entrada

| ID | Perfil/proceso | Evidencia de LP-01.1 | Condición para calibración externa |
|---|---|---|---|
| LP-01 | MBK dye-sub | PBT stock documentado; custom no acreditado | B: confirmar canal dye-sub personalizado y variante |
| LP-02 | MBK shine-through | ABS PU/láser, perfil custom listado | P: verificar acceso, selección exacta 1u estándar, parámetros editor y permiso de prueba sin pedido |
| LP-03 | LPF dye-sub | No confirmado, material/canal desconocido; no PFF | B: confirmar servicio LPF, material y molde |
| LP-04 | LPF láser opaco | No confirmado como independiente de Glow | B: confirmar servicio opaco sin retroiluminación |
| LP-05 | LPF shine-through | ABS PU/láser, perfil custom listado | P: verificar acceso, selección exacta 1u estándar, parámetros editor y permiso de prueba sin pedido |

P = candidato planificado, condicionado a disponibilidad del contexto exacto; no se afirma acceso ni ejecución. B = bloqueada la observación externa por falta de confirmación del canal solicitado; no equivale a rechazo ni a imposibilidad. Ambos estados son pendientes de observación, no resultados de validación. Datos de catálogo históricos según LP-01.1, no nueva consulta comercial. Para CAL-09 P implica sonda negativa/observacional de máscara; nunca autoriza conversión.

### 2.2. Inventario y oráculos independientes

Valores calculados por lectura de coordenadas, áreas rectangulares y conversión dimensional, **no** por salida GEOS, no son medidas del configurador. Coordenadas en mm salvo unidad inicial indicada. Bbox formato [xmin,ymin]–[xmax,ymax]. CAL-01/07b son idénticos en bytes según manifiesto; 14 archivos, no 14 capacidades independientes. Las reservas se abrevian Rxx (LP-Rxx).

| Archivo | Lienzo | Referencia anterior al editor | Qué observar / comparación | Reservas |
|---|---|---|---|---|
| CAL-01 | 6×6 | [1,1]–[5,5]; área 16 mm² | Base: medir bbox, posición y transformación inicial; referencia métrica o solo relativa | R05,R07 |
| CAL-02 | 12×12 | [4,4]–[8,8]; área 16 | Comparar 01: misma arte 4×4, cambio de lienzo; detectar autoescala/recorte/recentrado | R05,R07 |
| CAL-03 | 6×6 | [0,0]–[6,6]; área 36 | Toca los cuatro bordes del lienzo, no de la tecla. Comparar 01: anchura 1,5 veces y área 2,25 veces antes de editor | R05,R07 |
| CAL-04 | 12×12 | [7,4]–[11,8]; área 16; Δx=+3 frente a 02 | Comparar 02: desplazamiento, recorte, autocentrado; verificar que no cambia ancho | R05,R07 |
| CAL-05 | 6×6 | 5 barras 4 mm; anchos transversales 0,2/0,3/0,4/0,5/0,6; huecos verticales 0,75/0,65/0,55/0,45; área total 8 | Observar desaparición/fusión/escala. No fija mínimo digital global ni físico; no es prueba de trazo stroke | R06,R07 |
| CAL-06a | 6×6 | Anillo [1,1]–[5,5]; hueco [2,2]–[4,4]; área 12; evenodd | Conservar 1 hueco; comparar 06b y distinguir rechazo/regla interpretada | R06,R07 |
| CAL-06b | 6×6 | Mismo anillo, orientación interior opuesta, nonzero; área 12 | Equivalencia de región con 06a; no generaliza todos los fill-rule/arcos | R06,R07 |
| CAL-07a | 6×6 | Cuadrado 2×2, scale(2), translate(1,1) → [1,1]–[5,5]; área 16 | Comparar 07b: transformación afín declarada vs aplanado; registrar diferencias | R07 |
| CAL-07b | 6×6 | [1,1]–[5,5]; área 16; bytes idénticos a 01 | Control aplanado; no contar como nueva capacidad independiente | R07 |
| CAL-08 | 22,6771653543 px | A 96 CSS px/in → 5,999999999991875 mm de lienzo; ancho arte ≈4 mm | Comparar 01; registrar conversión y escala. Diferencia nominal −8,125×10⁻¹² mm en lienzo, no igualdad binaria | R07 |
| CAL-09 | 6×6 | 2 barras 1,5×4, negro #000000 y rojo #c03238; hueco 1; área conjunta 12 | Solo sonda externa de color; dye-sub: observar aceptación/pérdida; máscara: observar rechazo o conversión/polaridad, nunca tomarla como autorización de convertir | R01,R02,R07,R08,R09 |
| CAL-10a | 12×12 | Dos cuadrados [2,2]–[5,5] y [7,7]–[10,10]; área 18, Δorigen=(5,5) | Composición única de dos regiones separadas; comparar 10b+c | R05,R07 |
| CAL-10b | 12×12 | [2,2]–[5,5]; área 9 | Importar por separado; observar transformación relativa al lienzo y orden si editor permite composición | R05,R07 |
| CAL-10c | 12×12 | [7,7]–[10,10]; área 9 | Comparar combinación de 10b+c con 10a: posiciones, solapamiento, autoajuste; ausencia de composición se registra no soportada/no concluyente | R05,R07 |

### 2.3. Matriz completa de aplicabilidad (14 × 5)

| Archivo | LP-01 MBK dye-sub | LP-02 MBK shine-through | LP-03 LPF dye-sub | LP-04 LPF láser opaco | LP-05 LPF shine-through |
|---|---|---|---|---|---|
| CAL-01 | B | P | B | B | P |
| CAL-02 | B | P | B | B | P |
| CAL-03 | B | P | B | B | P |
| CAL-04 | B | P | B | B | P |
| CAL-05 | B | P | B | B | P |
| CAL-06a | B | P | B | B | P |
| CAL-06b | B | P | B | B | P |
| CAL-07a | B | P | B | B | P |
| CAL-07b | B | P | B | B | P |
| CAL-08 | B | P | B | B | P |
| CAL-09 | B | P (máscara) | B | B | P (máscara) |
| CAL-10a | B | P | B | B | P |
| CAL-10b | B | P | B | B | P |
| CAL-10c | B | P | B | B | P |

Total: 70 celdas planificadas; 28 P (26 monocromas, 2 sonda color/máscara), 42 B, 0 ejecutadas en editor. Si se confirma canal antes de LP-01.4, actualizar aplicabilidad con evidencia y autorización de ejecución; no cambiar retrospectivamente estados. Los 42 bloqueos no impiden futuros criterios de selección experimental en el software. No realizar pedidos.

### 2.4. Protocolo de observación futura (propuesto)

1. Fijar contexto: ID LP, proveedor y canal stock/custom, familia, stem/modelo si conocido, molde/revisión, variante, orientación, pitch del layout si conocido, material/proceso/óptica, editor versión identificable o URL/fecha si no se publica, configuración y LED/polaridad si conocida. Si falta identidad, registrar null; no heredar evidencia de otra selección.
2. Importar originales aislados en el mismo contexto y configuración; hash del SVG (del manifiesto 5f), registrar orden y si hay autoescala/recentrado/recorte, posibilidad de restablecer valores. 10a/b/c: conservar posición/orden de composición si el editor permite múltiples objetos; si no, declarar limitación sin forzar.
3. Registrar referencia de medida, resolución/precisión declarada del editor, dimensiones/posición reportadas, bbox, contornos/huecos, número/posición de objetos, color/máscara, mensajes de error, captura si su uso es autorizado y no contiene datos personales/recursos terceros. Sin escala métrica explícita, solo comparar diferencias relativas (ratios, presencia, topología visual); no medir milímetros de una captura. Distinguir referencia SVG nominal de magnitudes mostradas.
4. Resultado por celda: pendiente / no disponible / rechazo observado / importado con observación / no concluyente; documentar diferencia exacta, referencia y causa si conocida. No inferir método de fabricación ni éxito físico. Comparar condiciones idénticas, repetir si la observación es ambigua; no extrapolar a otra variante/proceso. Sin umbral de fabricación publicado, no inventar PASS fabril: 0,001 mm es objetivo de cálculo digital de ZKS, no tolerancia del editor ni de molde. No convertir multicolor o invertir máscara sin aprobación.
5. Registro mínimo propuesto (no esquema implementado): identidad de combinación + contexto anterior + hash de archivo + clave de comparación + fecha + observación literal + magnitud/unidad o null + evidencia/referencia + limitación + estado + procedencia. Mantener historial, no sobreescribir evidencia al cambiar contexto. Cuando un dato no está disponible, null y causa; no usar cero o falso como sustituto del desconocimiento.
6. Separar recepción/render digital, correspondencia geométrica y disponibilidad/validación física. Los SVG originales son sondas, no pedidos ni plantillas de producción. No invocar GUI de ZKS ni importar en configuradores en LP-01.3.

### 2.5. Brechas demostradas por inspección (no nuevas sondas)

| Brecha | Prueba de que no está cubierta | Disposición |
|---|---|---|
| B01 — área física, curvatura, homing y margen | CAL-03 toca lienzo 6×6, no superficie real; ninguna sonda tiene plano de molde | R03/R04/R05/R11: documentación técnica o evidencia voluntaria; no crear SVG como sustituto |
| B02 — mínimos trazo/hueco, registro y repetibilidad | CAL-05 usa bandas rellenas, huecos 0,75..0,45 mm, no un barrido independiente de hueco ni stroke real; CAL-06 hueco 2 mm | R06: conservar mínimos null; evaluar nueva sonda digital de huecos/trazos solo si se demuestra que el editor necesita esa comprobación; nunca equivaler a límite de fabricación |
| B03 — rotación, otros afines/polaridad y canales | CAL-07a prueba translate+scale, no rotación/shear; CAL-09 2 colores no prueba todas las polaridades | R07/R09: observar primera matriz, solicitar/planificar sonda adicional solo tras necesidad y alcance revisado |
| B04 — LED y mecánica | Ningún SVG mide sombras, stem, holguras, estabilizadores o fondo de recorrido | R09/R10: metadatos y evidencia fabricante/voluntaria; no fotometría ni espaciadores automáticos |
| B05 — disponibilidad comercial, material y canal | Sonda importada no prueba stock ni técnica custom | R01/R02/R08: confirmación específica por documentación; no contacto en esta etapa |
| B06 — composición, unidades y recorte | CAL-10 prueba dos objetos, CAL-08 solo px, CAL-01–04 escenarios simples | R07: no generalizar toda sintaxis/formatos; faltas se registran, no extender motor |

Las 11 reservas de LP-01.2 quedan exactamente abiertas; ninguna se transforma en hallazgo resuelto por formular criterio. No se añaden reservas canónicas nuevas; B01–B06 son agrupaciones de cobertura para LP-01.3.

## 3. Revisión arquitectónica: Profile Manager y seams

### 3.1. Hechos del repositorio 5f (revisión de lectura)

| Evidencia de código/configuración | Resultado / restricción de diseño |
|---|---|
| [config-inicial.json](../../config-inicial.json), schemaVersion 1 y profiles | Cinco perfiles históricos con drawingAreaMm, minStrokeMm, minGapMm null y calibrationStatus unverified. No hay implementación de Profile Manager ni cinco registros LP activos en árbol base; no modificar schema/catálogo ahora. |
| [svg.py](../../motor/zks_geometry/svg.py) 33–51, 183–211, 263–266, 309–339 | Drawing conserva original_svg, canvas_mm, geometry, analysis_error, topology_status, diagnostics, boundary_certificate. import_svg devuelve Drawing o GeometryError; subconjunto negro/none. No procesar CAL-09 en el motor como multicolor ni convertirlo silenciosamente. |
| [guard.py](../../motor/zks_geometry/guard.py) 10–29 | assess_containment exige Polygon/MultiPolygon válido positivo, acepta Drawing y devuelve valid/outside/uncertain. No pasar null y no descartar Drawing por geometry cuando hay incertidumbre; no equiparar certificado de contención a correspondencia. |
| guard.py 32–70, 72–88 | collides conservador; reposition_rectangle solo rectángulo, no resuelve toda colisión/área irregular; place_from_master opera sobre polígonos y offsets absolutos. No aplicar a Drawing incierto degradándolo, no proponer algoritmo nuevo ni rotar/escalar. |
| [export.py](../../motor/zks_geometry/export.py) 16–19, 23–34, 48–56 | Producción bloqueada incondicionalmente en export_svg y export_master_svg. Exportación experimental existente es monocroma; no sustituir maestro ni emitir producción desde un futuro resultado de perfil. |
| [test_guard.py](../../motor/tests/test_guard.py), [test_arc_guard.py](../../motor/tests/test_arc_guard.py), [test_export.py](../../motor/tests/test_export.py) | Ya existen pruebas de contención, agujero, borde, colisión, offsets y bloqueo de export. Reusar regresión; no duplicar tests sin hueco de comportamiento nuevo. |

Revisión de estándares: una ampliación del motor, cambio de archivos protegidos, introducción de dependencias o bypass de estado sería contrario a AGENTS y C10/C11. Revisión de especificación: Profile Manager aún es requisito; satisfacer C01–C12 requiere selección y evidencia, no prometer que el motor ya tiene funcionalidad óptica o mecánica. Estos son límites de base, no defectos RED demostrados; no se ejecutó la revisión de código sobre un diff de implementación inexistente.

### 3.2. Alternativas y recomendación (candidata, no implementación)

| Alternativa | Evaluación |
|---|---|
| A — Solo ampliar config y dejar que cada caller deduzca estados | Poco coste inicial; dispersa interpretación de null, evidencia, selección y seguridad; riesgo de fallback histórico. No recomendada como interfaz. |
| B — Profile Manager pequeño, resolución de contexto y evaluación por región explícita | Recomendada: concentra reglas de identidad, aplicabilidad y estados, reutiliza import_svg/assess_containment, sin lógica geométrica repetida. Mantiene datos y evaluación separados del proveedor. |
| C — Motor especial por perfil/proceso o framework de adaptadores | No recomendado: no hay necesidad demostrada ni dos adaptadores nuevos ejecutables; duplicaría geometría y riesgo de deriva. Diferencias ópticas son intención/metadata de esta fase. No crear abstracciones para proveedor sin prueba real. |

### 3.3. Interfaz propuesta para ratificación técnica

**S-P (nuevo seam candidato)**: módulo Profile Manager con dos operaciones conceptuales, nombres/forma finales por confirmar, sin firma de código ni clase nueva en este corte.

- Resolver selección: recibe identidad LP + variante/contexto y evidencia seleccionada, devuelve descripción y procedencias, disponibilidad/estado de evidencia, región autorizada y margen solo si conocidos, información dimensional oficial/referencial separada, elegibilidad experimental y motivos. Mantener registros históricos del catálogo; desconocido no equivale a false. No red ni contacto; obtener evidencias de entrada explícita (sin base de datos/arquitectura nueva impuesta).
- Evaluar dibujo para la selección: recibe Drawing admitido, descripción resuelta y región segura explícita cuando exista (documentada o experimental, distinguibles); devuelve evaluación geométrica o ausencia de evaluación, correspondencia con referencia en Drawing, ámbito de región y bloqueo de producción. Si región nula o identidad no aplicable, no inferir caja; si región inválida, error explícito; si operación válida, llamar assess_containment con Drawing completo. No construir región de top/margen desconocidos. Si el editor admite arte multicolor, mantener intención/source como metadatos fuera del motor; evaluación monocroma solo cuando corresponda sin pérdida de original ni conversión implícita. No implementar nuevo render/color engine.

**S-G (seam público ya acordado)**: import_svg y assess_containment, para geometría sintética explícita sin modificar interfaces. Verifica relación dibujo/región, no catálogo, óptica ni fabricación. Cualquier prueba nueva de integración S-P requiere aprobación de ese seam; S-G soporta caracterizaciones existentes. Otros helpers públicos (reposition_rectangle, place_from_master, export_svg/export_master_svg) solo se citan por límites y regresión preexistente; tests nuevos directos en esos seams requerirían confirmación adicional y hueco demostrado.

**S-D (control documental/CI)**: verificación de manifiesto/diff y ejecución de suite fija; no seam de nuevo comportamiento. No introducir un seam adaptador de proveedor, UI, red ni formato de persistencia hasta evidencia y aprobación. No prometer latencia nueva sin benchmark real.

Datos conceptuales: identidad de perfil y variante distinta de fabricante/proceso/óptica; pitch y envolvente distintos de región autorizada; exactitud nominal, fuente y alcance por dato; identidad de contexto de evidencia (proveedor/canal, material/proceso, molde/revisión, variante/orientación y editor/versión/configuración, con LED/polaridad cuando aplique); nunca convertir los nulos de mínimos/margen a cero; no trasladar tamaños al cambiar perfil. La geometría y referencia independiente siguen en motor; no volver a calcular en Profile Manager. Las operaciones devuelven estado y diagnóstico, no efectos externos.

Estados de salida (semántica, etiquetas definitivas pendientes): disponibilidad comercial documentada/no confirmada; calibración digital aplicable/no verificada; evidencia física separada; región ausente/experimental/documentada; contención no evaluada o resultado exacto de Guard valid/outside/uncertain; correspondencia del Drawing y cota si existe; producción bloqueada. Ningún agregado debe convertir desconocido en valid, ni valid de Guard en certificación de correspondencia. Selección inconsistente o datos inválidos: respuesta/error explícitos, sin fallback silencioso. La región experimental es aportada explícitamente y se etiqueta; no emplear 12×12 histórico automáticamente.

Diagrama conceptual: selección + evidencia → Profile Manager (resuelve ámbito y estado) → Drawing y región explícita → Geometry Guard → evaluación del ámbito + diagnósticos, con producción siempre bloqueada. Adaptadores de fabricante permanecen fuera de la primera vertical: formato y comportamiento todavía no acreditados.

## 4. Criterios candidatos TDD (24 criterios; no tests escritos)

Los casos se derivan de los contratos ratificados; no son 24 pruebas ejecutadas, ni 24 archivos de test, ni 24 RED. S-P pendiente de ratificación técnica; S-G acordado; S-D controles existentes. Los literales sintéticos no son medidas MBK/LPF. Los IDs C/R se abrevian LP-C/LP-R. Se requiere confirmación de seam antes de escribir cada test. Mantener independencia de referencias, sin recomputar expectativa mediante implementación.

| ID | Seam/control | Contratos | Reservas | Entrada/escenario | Comportamiento observable esperado | Oráculo / fuente |
|---|---|---|---|---|---|---|
| T01 | S-P | C01,C02 | R01,R02,R08 | Consultar catálogo solicitado | Exactamente LP-01…LP-05 como ampliación, 1u superior estándar elegible para borrador; conservar perfiles históricos y no añadir PFF/MBK láser; variantes informativas no prometen edición | Contrato C01/C02 y config original |
| T02 | S-P | C03,C07 | R03,R04,R10,R11 | Consultar MBK y LPF 1u; cambiar pitch del teclado | MBK nominal 17,5×16,5; altura 4; LPF altura 4,6, X/Y oficial null, 18,3×18,3 solo referencial; pitch no modifica envolvente/área ni certifica montaje | F01–F03,C02/C03 de LP-01.1 |
| T03 | S-P | C02,C03,C08 | R04,R05,R10,R11 | Selección homing, 2u vertical o variante no confirmada | Informativa/pendiente; no hereda región, referencia ni calibración 1u; orientación física no deducida de rotación SVG | Contrato y fichas F04/F07 |
| T04 | S-P | C01,C06,C08 | R01,R02,R08 | Consultar LP-01/02/03/04/05 | Separar stock comercial conocido de custom: LP-01 stock sí, custom no confirmado; LP-02/05 oferta shine-through documentada, editor no verificado; LP-03/04 no confirmados y no descartados | Matriz LP-01.1 |
| T05 | S-P | C03,C05,C11 | R03,R05,R06,R11 | Perfil con región de dibujo y margen nulos, sin región experimental explícita | Sin resultado de Guard para el perfil, estado no verificado; no cae a 12×12, margen 0,50 ni caja externa; minStroke/minGap null; producción no habilitada | Contrato y config original |
| T06 | S-P + S-G | C04,C05,C10,C11 | R05,R06 | CAL-01 en región experimental explícita box(0,0,6,6) | valid únicamente en región aportada; bbox [1,1,5,5] y área 16; estado industrial/calibración no cambia, no producción | Literal geométrico independiente |
| T07 | S-P + S-G | C05,C10,C11 | R05,R06 | CAL-01 con región rectangular [2,2]–[5,5] | outside sin cortar/escalar; si se ofrece ajuste, sin encaje a escala original (4>3); conservar maestro y estado experimental | Desigualdad 4>3 |
| T08 | S-P + S-G | C05,C10,C11 | R05,R11 | CAL-01 en región 6×6 con exclusión interior cuadrada [2,2]–[3,3] | outside por región excluida; no sustituir por bbox; región hipotética no representa homing real | Punto (2,5;2,5) interior en arte y exclusión |
| T09 | S-G | C05,C10,C11 | R05,R06 | CAL-03 en [0,0]–[6,6] y en [0,001;0]–[6,6] | valid por borde permitido en primera; outside en segunda; tolerancia numérica no concede salida; solo región sintética | Caja exacta, punto (0,0) |
| T10 | S-P | C04,C11 | R05,R06 | Mismo maestro CAL-01, mismos offsets, MBK→LPF→MBK sin ajuste autorizado | Dimensión del maestro, área, pesos/offsets y bytes SVG intactos; si no hay región conocida no reposicionar; no acumulación ni cambio de rotación | Maestro y valores literales, C04 |
| T11 | S-P + S-G | C04,C05,C10 | R05,R06,R11 | Arte 4×4 inicialmente [1,1]–[5,5], región sintética rectangular [2,1]–[6,5] | Si se ofrece ajuste geométrico autorizado por C04, traslación mínima (+1,0) sin alterar área/escala; irregular, curvas inciertas o colisión no resuelta no ofrecen falsa solución; no implementar algoritmo nuevo. Revisar seam auxiliar antes de probar ajuste | Intervalo de desplazamiento y guard.py:51–70 |
| T12 | S-G + S-P | C05,C10,C11 | R05,R07 | SVG del fixture existente test_unsupported_or_degenerate_arc_paths_remain_unverified: lienzo 12×9, path M1 3 A2 1 0 0 1 5 3 L5 5 L1 5 Z, región [-10,-10]–[10,10] | Mantener uncertain incluso si GEOS aproximado cabe; no degradar Drawing a geometry al consultar Guard; caracterización previa, no nuevo RED | test_arc_guard.py:99–103, literal del fixture, contrato Guard |
| T13 | S-G | C05,C10,C11 | R06,R07 | CAL-06a y 06b con región de prueba 6×6 | Ambos conservan hueco, área 12 y bbox 4×4; valid limitado a región explícita, sin afirmar equivalencia universal de reglas | 16−4; centro (3,3) fuera del relleno |
| T14 | S-G | C04,C05,C10 | R07 | CAL-07a vs 07b y CAL-08 vs 01 | Geometría nominal y posición 07 equivalentes; CAL-08 diferencia decimal documentada, no exigir igualdad exacta de floats. Comparación numérica digital 0,001 mm, no tolerancia fabril | Transformación literal y conversión 25,4/96 |
| T15 | S-P | C06,C08,C11 | R01,R02,R07,R08,R09 | Intención diseño CAL-09 multicolor y selección dye-sub vs máscara | Conservar original e intención; dye-sub no certificado; máscara exige decisión/confirmación explícita sin conversión silenciosa. No enviar SVG rojo a motor monocromo ni prometer render multicolor local | Contrato óptico + limitación importador |
| T16 | S-P | C06,C07,C08 | R07,R09,R10 | Cambiar LED norte/sur/neutro/manual o polaridad desconocida | Metadato y ámbito; no fingir distribución de luz, no invertir máscara ni declarar compatibilidad mecánica; ausencia de polaridad impide declararla confirmada | C06/C07 |
| T17 | S-P | C08,C09,C11 | R01–R11 | Evidencia digital sintética ligada a una selección exacta; cambiar proveedor, canal, variante, orientación, proceso, material, molde o editor/configuración | No heredar aplicabilidad; historial intacto; identidad incompleta o desconocida no valida; evidencia de editor no altera estado físico | Contrato de evidencia, identidad de prueba literal |
| T18 | S-P | C08,C09,C11 | R05,R06,R07,R09 | Registro digital con solo screenshot sin escala o rechazo | Observación relativa/no concluyente/rechazo documentado en su contexto; no inventar mm, mínimos físicos ni universalidad de rechazo; ausente no se vuelve negativo | LEEME calibración y C08/C09 |
| T19 | S-P | C05,C06,C08,C11 | R01–R11 | Combinación hipotética con región conocida, valid digital y Guard valid | Producción permanece bloqueada; resultados independientes, no estado global certificado; disponibilidad comercial separada | C11; export.py:16–19,51–56 |
| T20 | S-P + S-G | C04,C05,C10,C11 | R05,R07 | Región explícita inválida/vacía/no poligonal; entrada SVG no admitida | Rechazo explícito de entrada, sin geometría parcial ni fallback a caja; distinguir error de uncertain de maestro válido | guard.py:10–25, svg.py:183–201 |
| T21 | S-P | C03,C04,C05,C08 | R03,R04,R05,R11 | Cambio de perfil conservando valores provisionales globales existentes | Valores 12×12 / 0,50 / 0,001 continúan etiquetados experimentales; no copiar a perfiles autorizados; valores 6×6, 24×24, nominal art box 20×20, S/M/L y pesos conservados | config-inicial.json |
| T22 | S-D | C09,C12 | R01–R11 | Plan de calibración de cinco combinaciones y 14 archivos originales | 70 celdas: 28 candidatas de observación si existe canal exacto; 42 bloqueadas por canal no confirmado. 0 imports externos ejecutados; CAL-09 externo; ninguna reserva levantada | Matriz y hashes 5f |
| T23 | S-D | C10,C11,C12 | R01–R11 | Regresión CI en cuatro configuraciones, conjunto y manifiesto preexistentes | 292 regresión, 13 diagnósticos, 29 casos no temporales (5+7+17), 79 hashes por configuración; conservar Q24 parcial, no GUI/producción, no main/merge, sin nuevas dependencias | Actions #8 y baseline 5f |
| T24 | S-P + S-G | C05,C10,C11 | R05,R06,R11 | Semielipse superior del fixture existente: path M1 3 A2 1 0 0 1 5 3 Z, lienzo 12×9, región [1,2]–[5,3] | Guard valid del maestro, topology_status unverified y total_bound_mm null; conservar ambas informaciones, no elevar certificación de correspondencia ni producción | test_arc_guard.py:11–17; semielipse centro (3,3), radios (2,1) |

Cobertura de contratos (inversa verificable):

| Contrato | Criterios |
|---|---|
| LP-C01 | T01, T04 |
| LP-C02 | T01, T03 |
| LP-C03 | T02, T03, T05, T21 |
| LP-C04 | T06, T10, T11, T14, T20, T21 |
| LP-C05 | T05, T06, T07, T08, T09, T11, T12, T13, T14, T19, T20, T21, T24 |
| LP-C06 | T04, T15, T16, T19 |
| LP-C07 | T02, T16 |
| LP-C08 | T03, T04, T15, T16, T17, T18, T19, T21 |
| LP-C09 | T17, T18, T22 |
| LP-C10 | T06, T07, T08, T09, T11, T12, T13, T14, T20, T23, T24 |
| LP-C11 | T05, T06, T07, T08, T09, T10, T12, T13, T15, T17, T18, T19, T20, T23, T24 |
| LP-C12 | T22, T23 |

Conciliación de seguimiento de reservas (criterios y sondas directas; R01–R11 incluyen controles transversales T17/T19/T22/T23; **todas abiertas sin modificación**):

| Reserva | Criterios | Sondas directas (no equivalen a evidencia física) |
|---|---|---|
| LP-R01 | T01, T04, T15, T17, T19, T22, T23 | CAL-09 |
| LP-R02 | T01, T04, T15, T17, T19, T22, T23 | CAL-09 |
| LP-R03 | T02, T05, T17, T19, T21, T22, T23 | Ninguna directa: evidencia documental/mecánica requerida |
| LP-R04 | T02, T03, T17, T19, T21, T22, T23 | Ninguna directa: evidencia documental/mecánica requerida |
| LP-R05 | T03, T05, T06, T07, T08, T09, T10, T11, T12, T17, T18, T19, T20, T21, T22, T23, T24 | CAL-01, CAL-02, CAL-03, CAL-04, CAL-10a, CAL-10b, CAL-10c |
| LP-R06 | T05, T06, T07, T09, T10, T11, T13, T17, T18, T19, T22, T23, T24 | CAL-05, CAL-06a, CAL-06b |
| LP-R07 | T12, T13, T14, T15, T16, T17, T18, T19, T20, T22, T23 | CAL-01, CAL-02, CAL-03, CAL-04, CAL-05, CAL-06a, CAL-06b, CAL-07a, CAL-07b, CAL-08, CAL-09, CAL-10a, CAL-10b, CAL-10c |
| LP-R08 | T01, T04, T15, T17, T19, T22, T23 | CAL-09 |
| LP-R09 | T15, T16, T17, T18, T19, T22, T23 | CAL-09 |
| LP-R10 | T02, T03, T16, T17, T19, T22, T23 | Ninguna directa: evidencia documental/mecánica requerida |
| LP-R11 | T02, T03, T05, T08, T11, T17, T19, T21, T22, T23, T24 | Ninguna directa: evidencia documental/mecánica requerida |

### 4.1. Orden futuro de verticales (LP-01.4 solo con autorización)

- V1 — T01/T04: selección mínima 1u y evidencia de las cinco combinaciones, un caso público y su implementación mínima cada vez.
- V2 — T02/T03/T05/T20/T21: identidad, nulos y rechazo de región inválida, sin acción geométrica implícita.
- V3 — T06/T07/T08/T09/T12/T13/T14/T24: conectar Drawing completo y región explícita; reutilizar regresión/caracterización ya cubierta antes de escribir un nuevo test, no reabrir rama cuadrática.
- V4 — T10/T11: preservación de maestro y offsets, reposicionamiento solo en capacidad disponible; aprobación específica si surge seam auxiliar nuevo o brecha, no ampliar motor.
- V5 — T15–T19: diseño óptico, aplicabilidad de evidencia y bloqueo; no desarrollar adaptador ni editor multicolor sin necesidad demostrada. T22/T23 son guardas transversales y de salida, no RED.
- Una vertical de comportamiento por ciclo: elegir test observable, ejecutar para demostrar RED real de funcionalidad faltante, corrección mínima GREEN, rerun y revisión separada. Si pasa inicialmente, registrar caracterización o cobertura existente; no inventar defectos. Si se descubre necesidad de ampliar geometría, detener y devolver a decisión técnica. Nunca tests privados, mocks de GEOS interno ni expectativas obtenidas del resultado a probar. Seams nuevos, forma de interfaz, orden y casos propuestos deben ser ratificados antes de escribir código.

## 5. Control de salida y puerta

| Control | Estado en este documento |
|---|---|
| P03-01 | PASS entrada: main 5f, PR #4 borrador, dos documentos previos, manifiesto 79/79 local e idéntico remoto |
| P03-02 | PASS documental: 12 contratos ratificados y 11 reservas abiertas leídos de cierre, sin cambios |
| P03-03 | PASS inventario: 14 SVG existentes íntegros, matriz 70 celdas (28 P/42 B), 0 importaciones externas; no sondas nuevas |
| P03-04 | PASS planificación: 6 grupos de brechas, limitación digital y ausencia de evidencia física explícitas |
| P03-05 | PASS revisión de lectura: interfaz propuesta, seams existentes vs nuevos identificados; no implementación |
| P03-06 | PASS trazabilidad documental: 24 criterios candidatos, cobertura 12/12 y 11/11; 0 nuevos tests ni RED/GREEN |
| P03-07 | Pendiente a momento del commit: cotejo remoto de diff y nueva CI, evidencia posterior en PR #4 e issue #3 |
| P03-08 | Puerta de aprobación técnica: no ratificada por la mera autorización de plan; LP-01.4 no iniciada |

Preservar íntegramente las nueve rondas Wayfinder, GMK, OAS/KIS v1.3, Unicode, 39 familias, Q24 parcial, calibraciones, base 5f y separación maestro/GEOS/referencia matemática. Sin GUI, producción, nuevas dependencias, nuevos assets, contactos, mediciones, publicación adicional, tag/release o fusión del PR #4. No cerrar issue #1 ni #3. No declarar auditoría externa independiente.

**Siguiente puerta**: ratificar la alternativa B y S-P, alcances y criterios anteriores (incluida restricción rectangular y tratamiento CAL-09; sin expansión del motor). Solo autorización explícita posterior permite LP-01.4 implementación mínima TDD y ejecución digital según disponibilidad y autorización. No iniciar 5g.1.
