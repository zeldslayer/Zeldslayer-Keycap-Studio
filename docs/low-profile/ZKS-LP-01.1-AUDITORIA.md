# ZKS-LP-01.1 — Auditoría técnica, dimensional y de fabricación de MBK y LPF

Fecha de consulta: 2026-12-29 (Lima). Investigación primaria con skill mattpocock-skills/research, consolidada y contrastada en una sola nota. Alcance documental exclusivamente; cinco combinaciones autorizadas en issue #3. Se consultan páginas públicas de fabricantes/proveedores y sus fichas actuales; no se reproducen imágenes, modelos CAD ni vectores de terceros. La disponibilidad es un snapshot; ausencia en catálogo no equivale a imposibilidad. Se distingue evidencia primaria del fabricante de keycaps (FKcaps), del fabricante de interruptores (Kailh), de otros fabricantes de teclados/canales comerciales y de inferencias. No hay mediciones propias.

## 1. Fuentes y matriz dimensional

| ID | Fuente exacta y alcance |
|---|---|
| F01 | [FKcaps MBK](https://custom.fkcaps.com/keycaps/mbk), Specs y Material: 17,5 × 16,5 mm, PBT dye-sub y ABS shine-through, diseñador Max Burger. |
| F02 | [FKcaps Compare keycap profiles](https://fkcaps.com/pages/keycap-profiles), tabla y compatibilidad: MBK 4 mm, esférica uniforme, LPF 4,6 mm, cilíndrica uniforme, MX low-profile (incluye Choc V2), PFF 5 mm sin stem, PBT dye-sub. |
| F03 | [FKcaps Choc vs MX vs Topre](https://fkcaps.com/pages/choc-vs-mx-vs-topre), clasificación por vástago y holgura; espaciados habituales Choc 18 × 17 mm y MX 19,05 × 19,05 mm (no universales). |
| F04 | [FKcaps MBK blanks](https://fkcaps.com/products/mbk-blanks), materiales y selector de tamaños. |
| F05 | [MBK Legend 40s Blue](https://fkcaps.com/products/mbk-legend-40s-blue), PBT dye-sub, conjunto comercial. |
| F06 | [MBK Glow R2 black](https://fkcaps.com/products/mbk-legend-glow-r2-black), ABS con pintura PU y grabado láser, conjunto comercial. [MBK Legend Glow](https://custom.fkcaps.com/keycaps/mbk/legend-glow) documenta base translúcida y recubrimiento opaco. |
| F07 | [LPF Legend Glow white](https://fkcaps.com/products/lpf-legend-glow-white), Choc V2 explícito, ABS PU y láser, homing y 2u vertical. |
| F08 | [FKcaps colección LPF](https://fkcaps.com/collections/lpf), cinco sets Glow en la consulta; [actualización Glow 2026](https://fkcaps.com/blogs/updates/four-new-shine-through-sets-land-in-the-glow-lineup), familias y espaciado. |
| F09 | [FK Custom catálogo MBK PBT](https://custom.fkcaps.com/custom/create/keycaps?option=mbk-pbt) y [MBK PU](https://custom.fkcaps.com/custom/create/keycaps?option=mbk-pbt-pu), selector de perfiles/materiales; MBK PBT opaco grabado, MBK PU opaco, LPF solo shine-through. |
| F10 | [Kailh Choc V2](https://www.kailh.net/products/kailh-choc-v2-low-profile-switch-set), familia de interruptores y SMD LED; [Kailh PG1353](https://kailhswitch.wordpress.com/2020/04/21/kailh-choc-v2/), vástago en cruz. No describe cotas superiores de keycaps ni PCB completa. |
| F11 | [FKcaps What are Choc spacers](https://fkcaps.com/pages/what-are-choc-spacers), colisión en fondo de carrera en combinaciones específicas (en particular Ambient), PET de aprox. 0,5 mm, no solución universal. |
| F12 | [FKcaps MBK Nova](https://fkcaps.com/blogs/updates/mbk-nova-60s-fusion-blue), desarrollo y revisión de muestras físicas de color/grosor, Choc V1. |
| F13 | [Yuzu guía de perfiles](https://yuzukeycaps.com/guides/keycap-profiles), cita pitch típico Choc 18 × 17 mm y MX 19,05 mm, KLP Lamé Choc V1 y PFF Choc V2; proveedor de perfiles distintos, no especificación de MBK/LPF de FKcaps. |
| F14 | [FK Custom soporte](https://custom.fkcaps.com/custom/support), enlaces a imágenes/templates; los [detalles de imágenes](https://fkcaps.notion.site/How-to-include-images-a4d3d220753945ceb865868d4ded706f), [templates](https://fkcaps.notion.site/Key-templates-289dadd0b4d1431b8429614f34563c5b) y [compatibilidad](https://fkcaps.notion.site/Switches-Keycaps-compatibility-26230c6999aa8058adbde7818d73f0c5?source=copy_link) no accesibles con la herramienta de consulta. [Ayuda antigua de imágenes con nombre Yuzu](https://fkcaps.notion.site/Custom-image-upload-e5e214dc80c047ada20d97d3418eb2de): SVG vectorial y conversión a contornos, no garantía de FK Custom actual. |
| F15 | [FKcaps contacto](https://fkcaps.com/pages/contact), canal oficialmente indicado para consultas custom. No contactar sin autorización. |
| C01 | [Controller Works MBK Glow](https://controller.works/products/mbk-glow-keycaps), ficha comercial de fabricante de teclados/distribuidor, no plano de FKcaps: pitch 18 × 17 mm, cotas de variantes. |
| C02 | [Dygma guía low-profile](https://dygma.com/blogs/product-development/low-profile-keycaps-the-ultimate-guide), fabricante de teclados ajeno al molde FKcaps: medidas LPF aproximadas, no autoridad dimensional de fabricación de LPF. |
| C03 | [Keebio LPF Glow Numpad](https://keeb.io/products/lpf-glow-numpad-keycaps), ficha de otro fabricante/comercializador de teclados: 1u 18,3 × 18,3 mm nominal, homing, 2u horizontal/vertical, describe top sin dish. |
| C04 | [Keebio LPF Shine 110-Key](https://keeb.io/products/lpf-shine-110-key-keycap-set), enumera tamaños 1u, 1.25u, 1.5u, 1.75u, 2u, 2.25u y 2.75u de su kit; no prueba custom ni cotas de los tamaños mayores. |

| Dato | MBK | LPF | Uso normativo |
|---|---|---|---|
| Stem / familia | Choc V1 de doble enganche (F01,F03,F12) | MX en cruz, Choc V2 y otros MX low-profile citados (F02,F03,F07,F10) | Clasificación documental; comprobar modelo/placa/montaje |
| Uniformidad / top | Uniforme, esférica (F02) | Uniforme, cilíndrica (F02) | Metadato cualitativo, no superficie medida |
| Altura total según FKcaps | 4 mm (F02) | 4,6 mm (F02) | Nominal publicada; tolerancia/datum detallado no dado |
| Envolvente nominal X × Y (1u) | 17,5 × 16,5 mm (F01) | No hallada en fuente FKcaps; 18,3 × 18,3 mm aprox. en C02 y nominal de kit C03 | MBK nominal solamente; LPF conservar oficial null |
| Pitch típico objetivo | Choc 18 × 17 mm (F03,C01,F13) | MX 19,05 × 19,05 mm (F03,F13 como convención; C02 atribuye MX spacing a LPF) | Referencia de layout, no derivada del interruptor ni de la tapa; validar placa |
| Región superior proyectada / radios / margen / área de arte / tolerancia | No documentada cuantitativamente en fuentes consultadas | No documentada cuantitativamente en fuentes consultadas | null, sin producción |

La envolvente nominal MBK tiene rectángulo de caja 288,75 mm²; la celda típica 306 mm². La celda MX 362,9025 mm²; diferencia de celdas 15,68%. Es aritmética sobre rectángulos de referencia, **no** superficie curva ni imprimible. Para LPF, 18,3 mm aproximados no es plano del fabricante. Ejemplo meramente condicional: en grilla 18 × 17 mm una LPF de 18,3 × 18,3 mm excedería el pitch en ambos ejes; no inferir compatibilidad del teclado por decir Choc V2. No deducir contención real ni radio por fotografía.

### Tamaños

MBK blanks F04 anuncia 1u, 1u homing, 1u convexa, 1.5u convexa, 2u convexa, 1.25u, 1.75u, 2.25u en selector; las tres últimas no se describen con cota o forma en cuerpo de ficha. C01 declara 1u / homing 17,5 × 16,5; 1.5u cóncava y convexa 26,5 × 16,5; 2u convexa 35,5 × 16,5 en su set Glow. No extrapolar a todos los moldes/materiales ni tratar tamaños de blanks como disponibilidad custom. F05/F06 describen homing y thumb en kits. LPF F07 confirma homing, selección de thumb y 2u vertical en set de 89 piezas; F08 muestra sets, no catálogo dimensional de todas las variantes. C03 y C04 corroboran otros tamaños en sus sets (C03 1u/homing, 2u horizontal y vertical; C04 1u a 2.75u). Cotas por tamaño y orientación pendientes. Separar rotación de geometría 2D de compatibilidad de montaje/stabilizador/collision física.

## 2. Matriz de fabricación por alcance autorizado

| Combinación ID issue #3 | Material/proceso de evidencia | Set stock | Custom | Estado |
|---|---|---|---|---|
| LP-01 MBK dye-sub | PBT con sublimación (F01,F05,F12) | Confirmado | Servicio custom MBK dye-sub no confirmado; selector opaco PBT dice grabado (F09) | Evidencia industrial de set, área de impresión y adaptador pendientes |
| LP-02 MBK shine-through | ABS translúcido y recubrimiento PU grabado por láser (F01,F06) | Confirmado | Perfil presente como shine-through (F09), parámetros/editor no verificados | No certificación propia |
| LP-03 LPF dye-sub | Material específico no confirmado; no asumir PBT de PFF | No confirmado (F02,F08) | No listado en opciones opacas de F09 | Requisito conservado, reserva de fabricación |
| LP-04 LPF grabado láser opaco | Material y mecanismo de contraste no confirmados | No confirmado como no retroiluminado (F07,F08) | No listado en opciones opacas F09 | Requisito separado de Glow, reserva de fabricación |
| LP-05 LPF shine-through | ABS con PU y marcado láser (F07,F08) | Confirmado | Perfil presente como shine-through (F09), parámetros/editor no verificados | No certificación propia |

No se añade una sexta combinación MBK grabado opaco aunque F09 lo documenta: fuera del alcance autorizado. PFF no es LPF; F02/F13 verifican PFF dye-sub (perfil distinto); no sustituir LPF dye-sub silenciosamente.

### Contradicciones y límites

- C03/C04 describen LPF como top sin dish mientras F02 indica top cilíndrico. Es discrepancia descriptiva, no prueba de plano ni de radio: priorizar fabricante y reservar geometría cuantitativa.
- F07 muestra una advertencia breve de no compatibilidad con Choc, y en la ficha técnica sí declara compatibilidad Choc V2. F03 explica que FKcaps usa «Choc» para dos enganches (V1); F10 confirma cruz V2. Interpretación delimitada: preferir declaración específica Choc V2 de F07/F02; no generalizar montaje en cualquier Choc ni placa. Si la revisión exacta importa, confirmar con fabricante.
- F01/F05 describen dye-sub MBK comercial; F09 denomina su MBK PBT personalizado láser. No confundir sets stock y custom. F08/F09 no prueban inexistencia industrial de LPF opaco o LPF dye-sub; solo no verificados en fuentes actuales.
- F11 precisa que los espaciadores no son universales: algunas combinaciones Ambient con MBK chocan al final del recorrido. Este fenómeno no lo resuelve Geometry Guard ni un SVG. F12 muestra que incluso sets dye-sub comercializados requieren evaluación de muestras para color/grosor; no transferir tolerancias no publicadas a ZKS.
- La existencia de retroiluminación SMD (F10) y leyenda transmisiva no garantiza uniformidad de luz/ausencia de sombra. Registrar LED, geometría del stem, capa, color/polaridad y procesos en calibración, no inventar valores.
- F14 prueba presencia de ayuda de importación de imágenes y templates; los enlaces actuales inaccesibles y la guía antigua de SVG se refiere a Yuzu. No se verificaron límites de tamaño, escala, fill-rule, transformaciones, trazos, color o polaridad para MBK/LPF en el editor actual. F15 indica canal de consulta; no se envía solicitud.

### Consultas técnicas que resolverían las reservas (propuesta, no enviadas)

1. Confirmar por escrito disponibilidad de MBK dye-sub personalizado, LPF dye-sub y LPF marcado opaco; material, método, molde y revisión.
2. Solicitar planos de top y envolvente por tamaño/forma/orientación, tolerancias, región de arte y región iluminable; plantilla vectorial con escala, origen y márgenes.
3. Solicitar límites de trazo, hueco y registro, método de comprobación de color y contraste y comportamiento del editor para paths, rellenos, viewBox, recorte, dimensiones/polaridad.
4. Confirmar tamaños, homing, convex, estabilizadores, rotaciones y restricciones de LED por modelo; diferenciar medidas y especificación de proveedor.

## Aplicación al contrato existente de ZKS (sin ratificación de diseño)

El punto de partida es el commit 5f validado `06aabe3baf60de4aca23f69ba4714d2d60ad1c9a` ([main, evidencia CI #6](https://github.com/zeldslayer/Zeldslayer-Keycap-Studio/actions/runs/52645728210)), [issue #3](https://github.com/zeldslayer/Zeldslayer-Keycap-Studio/issues/3). La [especificación](../../ESPECIFICACION.md), [configuración](../../config-inicial.json), [AGENTS](../../AGENTS.md) y [calibración existente](../../calibracion/LEEME.md) son las autoridades internas. Hoy todos los perfiles del catálogo original tienen `drawingAreaMm`, `minStrokeMm` y `minGapMm` nulos y calibración sin verificar. El cuadrado 12 × 12 mm, margen 0,50 mm y tolerancia digital 0,001 mm son parámetros experimentales preexistentes, NO parámetros MBK/LPF ni tolerancias de fabricación.

Mantener los siguientes ejes separados en el futuro Profile Manager (propuesta para LP-01.2, no schema implementado):

- identidad del perfil y molde/revisión; tamaño nominal 1u/u y variantes cóncava, convexa, homing, horizontal/vertical;
- interfaz de tecla (vástago), compatibilidad de interruptor/modelo y holgura mecánica como metadatos, no certificación de PCB/placa/estabilizadores;
- pitch X/Y de la **distribución** del teclado; dimensiones externas X/Y/Z de la tecla y orientación, con fuente y alcance de variante;
- superficie superior, proyección física 2D y región autorizada para el arte; región segura, margen, exclusión de homing y cobertura LED solamente con evidencia;
- material, método de marcado, comportamiento óptico (opaco/transmisivo), contraste/color/polaridad, proveedor y modo stock/custom como ejes ortogonales;
- estado de evidencia y calibración independiente para cada combinación de proveedor, proceso, material, molde/variante y orientación. Lo desconocido se deja nulo, no se inventa ni se reemplaza por otro perfil.

No escalar anisotrópicamente el maestro 6 × 6 mm ni modificar tamaño/peso de leyendas sin aprobación. Preservar S/M/L y pesos nominales, KLS, OAS/KIS v1.3, 39 familias, Unicode, GMK, nueve rondas Wayfinder, Q24 parcial y las interfaces públicas `import_svg` / `assess_containment`. Mantener maestro, GEOS y referencia matemática independiente. Guard valid/outside no certifica la fabricación ni la validez universal. No modificar la geometría ni activar exportación de producción.

### Reservas de evidencia para LP-01.2 / LP-01.4

| ID | Evidencia faltante | Disposición hasta obtenerla |
|---|---|---|
| LP-R01 | LPF dye-sub (material y molde, proveedor custom/stock) | Requisito conservado; sin certificación ni producción. PFF no sustituye LPF. |
| LP-R02 | LPF grabado opaco separado de Glow (material/coating/contraste) | Igual; confirmar procedimiento y que no requiere luz. |
| LP-R03 | LPF X/Y externos, plano/tolerancia y pitch por variante/teclado | Referencias aproximadas no normativas; dimensión oficial nula hasta confirmación. |
| LP-R04 | MBK pitch por teclado y cotas de variantes (homing, convex, tamaños adicionales) | No extender un dato 1u a todas las versiones ni asumir rotación física admisible. |
| LP-R05 | Proyección y región de impresión por molde/variante/proceso; márgenes, huecos y exclusiones homing | Sin área autorizada; no deducir de ancho externo ni de una foto. |
| LP-R06 | Mínimos de trazo, separación, resolución, tolerancia de registro y repetibilidad de fabricación | Nulos; los pesos maestros de diseño NO prueban imprimibilidad. |
| LP-R07 | Transferencia SVG en editor FK Custom vigente (unidades, autoscale, recorte, fill-rule, paths, transformaciones, polaridad/color) | No verificado; vínculo de ayuda no prueba aceptación de un archivo. |
| LP-R08 | Proveedor de MBK dye-sub personalizado, formatos/canal; límites de color y contraste | Stock demostrado ≠ custom demostrado. |
| LP-R09 | Iluminación: LED, stem/sombras, recubrimiento, difusión, contrastes, registro y legibilidad | No predicción fotométrica ni garantía física; medición por combinación. |
| LP-R10 | Holgura a fondo de recorrido, estabilizadores y variantes Choc V1/V2 | No inferir compatibilidad global a partir de vástago o perfil. |
| LP-R11 | Dimensiones top y radios/curvatura de ambas familias, tolerancia de medición | Región irregular desconocida; no construir top medido a partir de envolvente externa. |

El alcance anterior de calibración es **digital** (no encargar muestras). En LP-01.2 se decidirá si las reservas que requieren datos físicos se satisfacen con documentación técnica, medidas proporcionadas por el usuario o se transfieren como reserva explícita. No se ha contactado a fabricantes ni realizado pedidos, importaciones en configuradores o mediciones físicas en LP-01.1. La ruta preferida es reutilizar los CAL-01–CAL-10c ya existentes con la misma configuración del editor por perfil/variante, registrar escala, posición, recorte, trazos, huecos, transformaciones, color y composición; solo diseñar calibraciones nuevas si LP-01.4 demuestra necesidad. No iniciar esa etapa ahora.

### Criterios de salida documental

| Control | Resultado de LP-01.1 |
|---|---|
| Entrada 5f | Identidad exacta de main verificada, CI #6 éxito en 4 perfiles; manifiesto remoto coincide con copia local, 79/79 hashes de copia local aprobados |
| Cinco combinaciones | Conservadas; distinguir stock/custom y proceso/óptica |
| Identificación MBK/LPF | Compatible con familias diferentes, sin equivalencia con PFF |
| Dimensión, pitch, superficie, tolerancia | Separados; datos sin fuente primaria se mantienen pendientes/no normativos |
| Fabricación y adaptadores | Evidencia comercial vs validación real diferenciadas; ninguna certificación nueva |
| Contradicciones | Registradas, sin resolver por suposición |
| Trazabilidad | Fuentes directas, alcance y reservas explícitos |
| Frontera de cambio | Solo documento añadido en rama de auditoría; verificar diff y CI en PR; no fusionar |
| Siguiente puerta | LP-01.2 (decisiones complementarias) previa autorización; no ejecutar LP-01.3 ni 5g.1 |

**Dictamen:** auditoría documental suficiente para pasar a decisiones complementarias con reservas, no suficiente para certificar compatibilidad de fabricación ni fijar valores de área segura. El estado técnico de las cinco combinaciones no es una conclusión sobre su viabilidad industrial universal. El informe no constituye auditoría externa independiente.
