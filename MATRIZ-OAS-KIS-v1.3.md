# ZKS — Matriz OAS/KIS v1.3
Estado: aprobada en ronda 9 (2026-12-12). Reglas cualitativas, no offsets medidos ni geometría oficial. Complementa OAS-v1.1.md; las decisiones aprobadas de las rondas 1–8 prevalecen.

## Principios de aceptación
- Separar carácter Unicode, glifo, función, icono, composición, anclaje de celda y geometría del fabricante. Una forma idéntica no implica una función idéntica (p. ej. caret ^ vs Control ⌃).
- Conservar escala de cuerpo, peso objetivo y proporciones. No igualar la altura de todas las cajas. Las referencias se aplican en coordenadas locales de cada celda, no en Y absoluta entre Base/Shift. En texto corrido conservar línea base, kerning y marcas combinantes.
- Medir contornos finales: bbox, anclajes de componentes homólogos, grosor perpendicular, separación mínima, huecos y ocupación. Centro de masa y bbox son diagnósticos, no un criterio óptico definitivo. Usar revisión visual humana a escala relativa y en el contexto de teclas vecinas.
- Reposicionar automáticamente solo si no rompe las relaciones, niveles ni márgenes; mover grupo si es necesario. Cambio de tamaño/peso requiere aprobación; nunca recortar, sustituir o deformar silenciosamente. Validar con Geometry Guard después de cada transformación. Si no cabe, bloquear producción y proponer alternativa.
- Guardar por fuente/version/ejes/peso, tamaño, glifo o ID KIS, preset y tecnología: referencia, anclaje semántico, banda, offset X/Y (mm), geometría revisada, estado, procedencia. No fijar offsets universales a partir de una fotografía. Tolerancia óptica por definir mediante prototipo; tolerancia computacional provisional 0,001 mm no equivale a tolerancia visual o física.

## Matriz de glifos (P0 = regresión inicial OAS; P1 = siguiente repertorio)
| Caso | Familia y glifos | Referencia | Banda/eje | Compensación y prueba | Prioridad |
|---|---|---|---|---|---|
| OAS-P01 | . : | punto inferior de : | inferior | igualar posición local y comparar forma/diámetro aparente; no ampliar punto a altura del colon | P0 |
| OAS-P02 | , ; | componente inferior de ; | inferior | alinear cuerpo del punto y conservar cola; comparar contornos antes de corregir | P0 |
| OAS-P03 | : ; | puntos superiores homólogos | doble | mantener niveles y separación superior/inferior; no comprimir cola | P0 |
| OAS-P04 | ´ ` ¨ ^ ~ | anclaje superior y pares agudo/grave | superior (tilde configurable) | equilibrar altura, inclinación, longitud, simetría y huecos; tilde también central cuando proceda | P0 |
| OAS-P05 | ' " ‘ ’ “ ” | comillas simples/dobles de misma familia | superior | alinear cuerpos y peso; conservar separación de dobles; no sustituir por acentos o primas | P0 |
| OAS-P06 | ° º ª | grado y anclajes superiores propios | superior | preservar diámetro y hueco de grado, identidad de ordinales y tamaño relativo | P0 |
| OAS-P07 | ! ¡ ? ¿ | ! y ? | central aislado | centro visible inicial y offset óptico por par; sin giro ni cambio de glifo automático | P0 |
| OAS-P08 | N Ñ A Á E É I Í O Ó U Ú Ü O Q C Ç J | cuerpo de letra base | cuerpo | misma escala; mantener overshoot, cola, virgulilla/diacríticos íntegros; inspeccionar J/Q según fuente | P0 |
| OAS-P09 | Base/Shift/AltGr/AltGr+Shift y capas | celda KLS | local | relaciones por componente, sin intercambiar posiciones ni colisiones; prueba también horizontal | P0 |
| OAS-P10 | cualquier glifo | área segura | local | contención real de contorno final; desplazamiento de grupo o bloqueo | P0 |
| OAS-P11 | marcas combinantes/espaciadoras, teclas muertas, texto | letra o línea base | contextual | preservar semántica Unicode, no desplazar marca combinante sola; sin sustitución | P0 |
| OAS-P12 | / \ | par de diagonales | central | conservar pendientes de diseño, comparar grosor perpendicular y extremos; no asumir espejo exacto | P1 |
| OAS-P13 | barra vertical U+007C, barra partida ¦ | eje de barra | central | comparar extremos y separación del corte | P1 |
| OAS-P14 | + − = ± × ÷ | eje matemático cuando exista | central | alinear eje y separación de componentes, mantener signos distintos del guion | P1 |
| OAS-P15 | < > ≤ ≥ | pares especulares | central | vértice y apertura equivalentes, conservar extensión de barra | P1 |
| OAS-P16 | ( ) [ ] { } | pares apertura/cierre | central | alturas y simetría por familia; mantener curvatura | P1 |
| OAS-P17 | @ # % & * | cuerpo y ocupación | según carácter | detectar densidad, detalles, espacios negativos; asterisco puede ser superior | P1 |
| OAS-P18 | $ € £ ¥ ¢ | cuerpo de moneda | central | preservar astas y cruces; peso óptico no solo grosor nominal | P1 |
| OAS-P19 | a e n x g j p q y | altura x y línea base | cuerpo | preservar descendentes/ascendentes y forma | P1 |
| OAS-P20 | 0–9 | serie numérica elegida | cuerpo | fijar variante de números cuando exista; comprobar 0/O, 1/I/l, 5/S, 8/B | P1 |
| OAS-P21 | - – — _ | familia de trazos horizontales | eje central / inferior | preservar longitudes y altura propia del subrayado; no confundir guion y menos | P1 |
| OAS-P22 | … · • | punto y eje contextual | inferior/central | medir relación de diámetro y espaciado; no reducir puntos suspensivos a tres puntos arbitrarios | P1 |
| OAS-P23 | « » ‹ › | pares de comillas angulares | central | simetría, separación de dobles, no confundir con desigualdades | P1 |
| OAS-P24 | ′ ″, ¹ ² ³ | familias de primas/superíndices | superior | preservar Unicode y tamaño relativo, diferenciar comillas, acentos y ordinales | P1 |
| OAS-P25 | texto junto a icono | cuerpo visible | local | comparar cuerpos, no lienzos SVG; mantener tamaño nominal | P0 |
| OAS-P26 | peso texto/icono | grosor, densidad, huecos | local | diagnosticar cierre de huecos/fusión; no cambiar peso automáticamente | P0 |
| OAS-P27 | S/M/L | tamaño correspondiente | local | verificar cada escala por separado | P0 |
| OAS-P28 | offsets acumulados | original + compensaciones | local | recalcular desde base; no acumular desplazamientos | P0 |
| OAS-P29 | modificadores de diferente ancho | área útil | anclaje KLS | preservar margen y tamaño, no centrar globalmente | P0 |
| OAS-P30 | positivo/negativo | polaridad y contraste | local | verificar huecos y contraste sin cambiar geometría automáticamente | P1 |
| OAS-P31 | homógrafos | función y carácter | contextual | no inferir equivalencia semántica por forma | P1 |
| OAS-P32 | leyendas múltiples | jerarquía KLS | grupo | preservar separación y niveles | P0 |
| OAS-P33 | números/fracciones | ejes numéricos | cuerpo | mantener proporciones y variantes | P1 |
| OAS-P34 | texto multilínea | línea base y bloque | grupo | conservar interlineado, equilibrio y métricas | P1 |

## Lectura de las tres referencias aportadas
Observaciones visuales, no medición de píxeles ni extracción de contornos. No hay evidencia suficiente para asignar todas las imágenes a GMK Classic o GMK Neue; no se debe inferir identidad del set ni dimensiones físicas. Ver originales en referencias-GMK/.

| Referencia | Observado | Interpretación a confirmar |
|---|---|---|
| Q30LUBa.webp | R1 flecha circular con punta diagonal, R3 lazo de cuatro lóbulos y flecha hueca abajo, R4 símbolo Option, lazo, chevrón superior, tres barras horizontales; diversas anchuras con leyenda en zona izquierda | Command/Option/Control y menú probables por convención; no asignar función exacta de flecha circular o hacia abajo sin contexto; chevrón no equivale a caret tipográfico |
| gfdgfdg.webp | Seis teclas: a bajo chevrón, flechas diagonales NO/SE, flechas verticales con barras transversales, contorno con X | Caps Lock y navegación Home/End o Page Up/Down son hipótesis; dirección y función del contorno con X por confirmar, imagen pequeña |
| IxmUcfc.webp | Tabla GMK marcada R1–R4; Esc, ~ y grave, barra partida y diagonal, flecha izquierda simple, Tab de dos flechas con topes, contorno con X, candado, Enter horizontal e ISO vertical, Shift hueco, logo Windows, Fn, menú enmarcado, Control/Alt/Alt Gr | Candado parece representar bloqueo, no ratón. La flecha hueca y la simple rellena son topologías diferentes. No asumir posición central: muchos modificadores aparecen desplazados hacia la izquierda. |

## Matriz de iconografía KIS: prioridades de redibujo
P0 = los doce símbolos de referencia ya aprobados en ronda 6 (no se sustituyen); P1 = ampliación específica GMK; P2 = siguientes aplicaciones/sistema. Variantes son alternativas, no identidades intercambiables. Todas requieren contención de contornos, peso objetivo, espacios negativos y revisión a tamaños S/M/L. Presets Classic y Neue independientes; las referencias recibidas no bastan para verificar el lenguaje Neue.

| Símbolo o grupo | Ref. visual | Anclaje / conflicto | Tratamiento recomendado | Prioridad |
|---|---|---|---|---|
| Shift | IxmUcfc | cuerpo de flecha hueca; vértice y hueco | preservar proporción punta/asta, apertura y uniones; no rellenar automáticamente | P0 |
| Enter ANSI/ISO | IxmUcfc | brazo horizontal vs vertical; punta sólida | trayectos específicos por variante, controlar longitud y masa; mantener cabeza y asta coherentes | P0 |
| Backspace | IxmUcfc | flecha izquierda simple vs contorno con X; significado depende de tecla | registrar variantes separadas; caja y X con huecos claros; no confundir Delete | P0 |
| Tab | IxmUcfc | flechas opuestas y topes | alinear ejes de ambas, comparar puntas, separación y longitud | P0 |
| Caps Lock | IxmUcfc, gfdgfdg | candado, a con chevrón y posibles otras variantes | conservar identidad, no imponer flecha con barra; confirmar asignación de referencia | P0 |
| Flecha cardinal | IxmUcfc, Q30LUBa | cabeza hueca o sólida, orientación | separar familias; giro permitido solo si conserva geometría visual y semántica | P0 |
| Brillo | no aparece | radial, separación de rayos | centro común, hueco central y rayos equilibrados | P0 |
| Volumen | no aparece | curvas y elementos discontinuos | arco y altavoz legibles; relación de huecos | P0 |
| Calculadora | no aparece | alta densidad | medir espacios de pantalla/botones; simplificación solo aprobada | P0 |
| Imprimir | no aparece | contenedor/papel | conservar separaciones y evitar falsos rellenos | P0 |
| Guardar | no aparece | huecos rectangulares | jerarquía de compartimentos; comprobar uniones | P0 |
| Bézier | no aparece | nodos y curvas | controlar cruces y detalles pequeños | P0 |
| Command | Q30LUBa | cuatro lóbulos y centro | simetría, radio, separación de huecos | P1 |
| Option | Q30LUBa | diagonal y segmentos horizontales separados | longitud, inclinación y hueco entre brazos | P1 |
| Control chevrón | Q30LUBa | vértice, apertura y terminaciones | no sustituir por caret de fuente; identificar por función | P1 |
| Menú | Q30LUBa, IxmUcfc | tres líneas, con o sin marco | pesos y separaciones; geometrías distintas | P1 |
| Windows | IxmUcfc | módulos sólidos | conservar vacíos; marca de tercero, uso sujeto a licencia | P1 |
| Navegación diagonal y con barras | gfdgfdg | puntas, cruces y simetría | confirmar funciones antes de nombrar archivos; variantes geométricas propias | P1 |
| Flecha circular y flecha hueca abajo | Q30LUBa | curva y punta / contorno cerrado | verificar función, proporción, huecos; no adivinar significado | P1 |
| Fn, Esc, Ctrl, Alt, AltGr | IxmUcfc | texto y ancho variable | métricas de fuente y abreviaturas ES/EN; no escalar por ancho de tecla | P1 |

## Criterios históricos de cierre del ticket GMK
1. Usuario valida interpretación visual, familias y prioridades, o corrige símbolos ambiguos. No es necesario conocer nombre de cada set para avanzar con motor experimental.
2. Seleccionar por función una geometría base y variantes explícitas; Classic y Neue siguen independientes. Los 12 P0 no se reemplazan por caret/tilde, que son glifos tipográficos; pueden compartirse pruebas de forma sin mezclar semántica.
3. Prototipar contornos originales/reconstruidos con procedencia y licencia documentadas; comparar visualmente con referencias sin afirmar identidad exacta.
4. Revisar pesos, componentes, ejes, huecos y anclaje en S/M/L; verificar contención por perfil cuando esté calibrado. Guardar offsets revisados y estado experimental. No hay validación física.

No se han trazado ni fabricado iconos nuevos en esta actualización. No se ha confirmado equivalencia con GMK Neue, ni dimensiones físicas ni tolerancias de fabricación. Las recomendaciones de planificación fueron aprobadas en ronda 9; las mediciones, prototipos y validaciones de ejecución siguen pendientes.

## Resolución aprobada de ronda 9 (prevalece sobre hipótesis anteriores)
1. Matriz OAS-P01–P34 aprobada. Puntuación por componentes homólogos; banda superior por familia y cuerpo común sin igualar bbox completo. Mantener texto contextual y marcas combinantes.
2. Armonización texto–icono por cuerpo visible, densidad, grosor y espacios negativos; mantener S/M/L (texto 2,5/3,5/5 mm, lienzos 4/6/8 mm, arte nominal 20/24 del lienzo). Aprobar cualquier cambio de escala/peso/forma; OAS corrige posición.
3. Presets GMK pueden combinar contorno y relleno; seis lenguajes KIS y distinción Classic/Neue intactos. Revisar terminales, uniones, puntas, astas, masas, separaciones, ejes y simetría.
4. Caps Lock: candado base para preset inspirado en IxmUcfc; letra con chevrón y flecha hueca inferior alternativas. Esta última interpretación es contextual/provisional, no equivalencia universal con Caps Lock.
5. Escape circular, navegación y variantes: identificación semántica separada; hipótesis GMK no certificadas. El repertorio Unicode complementario queda en [REPERTORIO-UNICODE-KIS.md](REPERTORIO-UNICODE-KIS.md). No sustituye maestros ni cambia defaults.
6. Cuatro compensaciones independientes: anclaje KLS, óptica OAS, manual (prevalece sobre heurística), geométrica (contención). Recalcular desde original; conservar diagnóstico de desplazamiento. La protección geométrica no permite cambios de peso/tamaño/forma no autorizados; respetar grupo y celda, o bloquear.
7. P0: los doce símbolos aprobados intactos. P1: Escape circular, Command, Option, Control y variantes Caps Lock (alta); Home/End, Page Up/Down, Delete, menú y Windows (media, licencia pendiente donde aplique). P2 ampliaciones especializadas. Calibración por fuente, peso, tamaño, perfil y reconstrucción GMK posteriores al motor experimental.

Flujo conceptual: semántica → normalización → KLS → OAS/manual → Geometry Guard → validación/exportación según estado. El ticket de decisión está cerrado; no implica que los criterios de ejecución 3–4 históricos estén realizados. Ver [resolución](wayfinder/GMK-cierre.md).
