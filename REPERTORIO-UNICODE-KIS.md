# Repertorio Unicode funcional KIS — registro de ronda 9
Fecha: 2026-12-12. Estado: incorporación al inventario de candidatos; no selección de maestros ni asignación automática de funciones. 48 secuencias originales, 49 puntos de código (incluye VS15); ver ampliación v1.4 al final.

## Entrada original
```text
✲ ⎈ ⎇ ⇞ ⇟ ↹ ⇆ • 🄰 🅰⇪ ⇧ ⇫ ⇬ ⇭ ⇮ ⇯ ⮸ ⮹  ⌤ ↖ ↘ ⌦ ⎋ ⤒  ⤓ ▤ ☰ « » ← → ↑ ↓ ↩︎ ⇩ ⇱ ⇲ ↸ ⏎ ↲ ⮐ ⌧ ⌨ ⎉⎊ ⎚ ⎙
```

Se separan 🅰 y ⇪, y ⎉ y ⎊; ↩︎ conserva U+FE0E como parte de una sola secuencia. No convertir mediante NFKC (p. ej., letras encerradas). Los nombres Unicode se obtienen de unicodedata 15.1.0; las funciones documentadas se contrastan con las tablas de nombres Unicode, y las asignaciones de proyecto siguen siendo explícitas. “Documentado” no significa que la tecla física o el atajo hayan sido configurados.

| Símbolo | Secuencia | Nombre Unicode | Función o candidato | Estado semántico |
|---|---|---|---|---|
| ✲ | U+2732 | OPEN CENTRE ASTERISK | Asterisco abierto; candidato a función personalizada | provisional |
| ⎈ | U+2388 | HELM SYMBOL | Control | documentado |
| ⎇ | U+2387 | ALTERNATIVE KEY SYMBOL | Alt / tecla alternativa | documentado |
| ⇞ | U+21DE | UPWARDS ARROW WITH DOUBLE STROKE | Page Up | documentado |
| ⇟ | U+21DF | DOWNWARDS ARROW WITH DOUBLE STROKE | Page Down | documentado |
| ↹ | U+21B9 | LEFTWARDS ARROW TO BAR OVER RIGHTWARDS ARROW TO BAR | Tab / Shift+Tab | documentado |
| ⇆ | U+21C6 | LEFTWARDS ARROW OVER RIGHTWARDS ARROW | Intercambio o navegación bidireccional | provisional |
| • | U+2022 | BULLET | Viñeta; posible marcador funcional | provisional |
| 🄰 | U+1F130 | SQUARED LATIN CAPITAL LETTER A | A en recuadro; candidato Caps Lock/estado | provisional |
| 🅰 | U+1F170 | NEGATIVE SQUARED LATIN CAPITAL LETTER A | A en recuadro negativo; candidato Caps Lock/estado | provisional |
| ⇪ | U+21EA | UPWARDS WHITE ARROW FROM BAR | Caps Lock | documentado |
| ⇧ | U+21E7 | UPWARDS WHITE ARROW | Shift / selección nivel 2 | documentado |
| ⇫ | U+21EB | UPWARDS WHITE ARROW ON PEDESTAL | Bloqueo nivel 2 | documentado |
| ⇬ | U+21EC | UPWARDS WHITE ARROW ON PEDESTAL WITH HORIZONTAL BAR | Caps Lock | documentado |
| ⇭ | U+21ED | UPWARDS WHITE ARROW ON PEDESTAL WITH VERTICAL BAR | Num Lock | documentado |
| ⇮ | U+21EE | UPWARDS WHITE DOUBLE ARROW | Selección nivel 3 (posible AltGr según mapa) | documentado |
| ⇯ | U+21EF | UPWARDS WHITE DOUBLE ARROW ON PEDESTAL | Bloqueo nivel 3 | documentado |
| ⮸ | U+2BB8 | UPWARDS WHITE ARROW FROM BAR WITH HORIZONTAL BAR | Caps Lock | documentado |
| ⮹ | U+2BB9 | UP ARROWHEAD IN A RECTANGLE BOX | Escape | documentado |
| ⌤ | U+2324 | UP ARROWHEAD BETWEEN TWO HORIZONTAL BARS | Enter | documentado |
| ↖ | U+2196 | NORTH WEST ARROW | Noroeste; candidato Home | provisional |
| ↘ | U+2198 | SOUTH EAST ARROW | Sureste; candidato End | provisional |
| ⌦ | U+2326 | ERASE TO THE RIGHT | Delete hacia la derecha | documentado |
| ⎋ | U+238B | BROKEN CIRCLE WITH NORTHWEST ARROW | Escape | documentado |
| ⤒ | U+2912 | UPWARDS ARROW TO BAR | Flecha arriba con tope; candidato inicio/límite | provisional |
| ⤓ | U+2913 | DOWNWARDS ARROW TO BAR | Flecha abajo con tope; candidato fin/límite | provisional |
| ▤ | U+25A4 | SQUARE WITH HORIZONTAL FILL | Cuadrado con relleno horizontal; candidato menú/lista | provisional |
| ☰ | U+2630 | TRIGRAM FOR HEAVEN | Trigrama; candidato menú | provisional |
| « | U+00AB | LEFT-POINTING DOUBLE ANGLE QUOTATION MARK | Comilla angular izquierda; candidato navegación anterior | provisional |
| » | U+00BB | RIGHT-POINTING DOUBLE ANGLE QUOTATION MARK | Comilla angular derecha; candidato navegación siguiente | provisional |
| ← | U+2190 | LEFTWARDS ARROW | Flecha izquierda | direccional |
| → | U+2192 | RIGHTWARDS ARROW | Flecha derecha | direccional |
| ↑ | U+2191 | UPWARDS ARROW | Flecha arriba | direccional |
| ↓ | U+2193 | DOWNWARDS ARROW | Flecha abajo | direccional |
| ↩︎ | U+21A9 U+FE0E | LEFTWARDS ARROW WITH HOOK | Retorno/retroceso candidato; conservar VS15 | provisional |
| ⇩ | U+21E9 | DOWNWARDS WHITE ARROW | Flecha hueca inferior; candidato Caps Lock solo en contexto GMK | provisional |
| ⇱ | U+21F1 | NORTH WEST ARROW TO CORNER | Home | documentado |
| ⇲ | U+21F2 | SOUTH EAST ARROW TO CORNER | End | documentado |
| ↸ | U+21B8 | NORTH WEST ARROW TO LONG BAR | Home | documentado |
| ⏎ | U+23CE | RETURN SYMBOL | Return | documentado |
| ↲ | U+21B2 | DOWNWARDS ARROW WITH TIP LEFTWARDS | Retorno candidato | provisional |
| ⮐ | U+2B90 | RETURN LEFT | Return izquierdo | documentado |
| ⌧ | U+2327 | X IN A RECTANGLE BOX | Clear (no Delete) | documentado |
| ⌨ | U+2328 | KEYBOARD | Teclado; candidato selector de teclado | provisional |
| ⎉ | U+2389 | CIRCLED HORIZONTAL BAR WITH NOTCH | Pause | documentado |
| ⎊ | U+238A | CIRCLED TRIANGLE DOWN | Break / interrupción | documentado |
| ⎚ | U+239A | CLEAR SCREEN SYMBOL | Clear Screen | documentado |
| ⎙ | U+2399 | PRINT SCREEN SYMBOL | Print Screen (no imprimir documento) | documentado |

## Política de integración (detalle técnico propuesto, no cambio de defaults)
- Un mismo identificador de función admite texto, glifo de fuente o icono vectorial original; un glifo puede vincularse a más de una función mediante selección explícita. No inferir un atajo por su dibujo. Mantener carácter, secuencia, función, geometría y variante independientes.
- Noto Sans Symbols y Noto Sans Symbols 2 son fuentes candidatas auxiliares de símbolos, no reemplazos ni ampliación del catálogo de 39 familias de texto aprobado. Otras fuentes globales pueden evaluarse por cobertura, licencia y coherencia; ninguna se declara compatible sin comprobar archivo concreto, versión, cmap y contorno. No se incluye TTF/OTF.
- Registrar fuente/versión/ejes, secuencia exacta, licencia/procedencia, geometría original y normalizada, familia KIS, S/M/L, peso, anclaje y estado. Evitar fallback silencioso, glifo .notdef, emoji de color o raster inadvertidos; si no hay contorno monocromo apto, advertir y seleccionar alternativa explícita. VS15 solicita estilo texto, no lo garantiza; no eliminar el selector.
- Revisar espacios negativos (especialmente A en negativo), polaridad, trazos, ejes, topes, dobles flechas y tamaño visible con OAS. No invertir, rellenar, eliminar componentes ni deformar automáticamente. La geometría de producción debe quedar vectorizada y validada sin dependencia de fuente.
- Prioridad: conservar P0. Variantes de funciones P0 se evalúan después del maestro inicial; repertorio GMK P1 mantiene orden aprobado; los demás candidatos entran en ampliaciones P1/P2 según función, sin imponer redibujar los 48 ni todos los pesos y familias ahora. La decisión de usar un glifo directamente o redibujarlo depende de coherencia, licencia y validación.
- Casos de regresión futuros: ausencia de glifo; secuencia con selector; A en recuadro/negativo; pares de navegación; distintos niveles de bloqueo; Clear frente a Delete; Print Screen frente a imprimir; menú frente a trigrama; glifo vs icono de misma función; no acumulación de offsets.

## Fuentes públicas consultadas
- https://www.unicode.org/Public/UCD/latest/charts/nameslist/2190/
- https://www.unicode.org/Public/UCD/latest/charts/nameslist/2300/
- https://www.unicode.org/Public/UCD/latest/charts/nameslist/2B00/
- https://notofonts.github.io/noto-docs/specimen/NotoSansSymbols/
- https://notofonts.github.io/noto-docs/specimen/NotoSansSymbols2/
- https://github.com/notofonts/symbols (procedencia y licencia a verificar por archivo).

## Ampliación v1.4 — 2026-12-12

Entrada del usuario: `⏻ ⏼⏽⭘⏾⏎ ⎀␣`. Return U+23CE ya estaba registrado. Se incorporan 7 secuencias nuevas del usuario y 73 candidatos adicionales de investigación, sin duplicados; total 128. Se preservan los 48 registros anteriores. Los candidatos se asignan explícitamente a funciones; no se convierten en defaults ni en nuevos maestros P0. Nombres Unicode obtenidos de unicodedata 15.1.0. Ninguna fuente binaria ni contorno ha sido evaluado. En multimedia y pictogramas exigir contorno monocromo; no añadir VS15 indiscriminadamente, solo si la secuencia está soportada y registrada.

### Nuevos símbolos del usuario

| Símbolo | Secuencia | Nombre Unicode | Función candidata | Estado |
|---|---|---|---|---|
| ⏻ | U+23FB | POWER SYMBOL | Power / standby (no asumir apagado) | documentado |
| ⏼ | U+23FC | POWER ON-OFF SYMBOL | Power On/Off | documentado |
| ⏽ | U+23FD | POWER ON SYMBOL | Power On | documentado |
| ⭘ | U+2B58 | HEAVY CIRCLE | Power Off; HEAVY CIRCLE según nombre Unicode | documentado |
| ⏾ | U+23FE | POWER SLEEP SYMBOL | Power Sleep | documentado |
| ⎀ | U+2380 | INSERTION SYMBOL | Insert | documentado |
| ␣ | U+2423 | OPEN BOX | Space; representación gráfica del espacio | documentado |

### Investigación complementaria

| Símbolo | Secuencia | Nombre Unicode | Función candidata | Estado |
|---|---|---|---|---|
| ⌘ | U+2318 | PLACE OF INTEREST SIGN | Command | documentado |
| ⌥ | U+2325 | OPTION KEY | Option | documentado |
| ⌫ | U+232B | ERASE TO THE LEFT | Backspace | documentado |
| ⎆ | U+2386 | ENTER SYMBOL | Enter | documentado |
| ⎗ | U+2397 | PREVIOUS PAGE | Página anterior | documentado |
| ⎘ | U+2398 | NEXT PAGE | Página siguiente | documentado |
| ⎌ | U+238C | UNDO SYMBOL | Deshacer | documentado |
| ␥ | U+2425 | SYMBOL FOR DELETE FORM TWO | Borrado reversible | documentado |
| ⎄ | U+2384 | COMPOSITION SYMBOL | Compose | documentado |
| ⎖ | U+2396 | DECIMAL SEPARATOR KEY SYMBOL | Separador decimal | documentado |
| ⍽ | U+237D | SHOULDERED OPEN BOX | Espacio inseparable | documentado |
| ␢ | U+2422 | BLANK SYMBOL | Representación gráfica de espacio | documentado |
| ␠ | U+2420 | SYMBOL FOR SPACE | Representación gráfica de espacio | documentado |
| ⎁ | U+2381 | CONTINUOUS UNDERLINE SYMBOL | Subrayado continuo | documentado |
| ⎂ | U+2382 | DISCONTINUOUS UNDERLINE SYMBOL | Subrayado discontinuo | documentado |
| ⎃ | U+2383 | EMPHASIS SYMBOL | Énfasis | documentado |
| ⎅ | U+2385 | WHITE SQUARE WITH CENTRE VERTICAL LINE | Centrar | documentado |
| ⌃ | U+2303 | UP ARROWHEAD | Control en mapas macOS | provisional |
| ⇥ | U+21E5 | RIGHTWARDS ARROW TO BAR | Tab siguiente | provisional |
| ⇤ | U+21E4 | LEFTWARDS ARROW TO BAR | Tab anterior | provisional |
| ⇦ | U+21E6 | LEFTWARDS WHITE ARROW | Izquierda hueca | provisional |
| ⇨ | U+21E8 | RIGHTWARDS WHITE ARROW | Derecha hueca | provisional |
| ⇐ | U+21D0 | LEFTWARDS DOUBLE ARROW | Izquierda doble | provisional |
| ⇒ | U+21D2 | RIGHTWARDS DOUBLE ARROW | Derecha doble | provisional |
| ⇑ | U+21D1 | UPWARDS DOUBLE ARROW | Arriba doble | provisional |
| ⇓ | U+21D3 | DOWNWARDS DOUBLE ARROW | Abajo doble | provisional |
| ↵ | U+21B5 | DOWNWARDS ARROW WITH CORNER LEFTWARDS | Return alternativo | provisional |
| ⏵ | U+23F5 | BLACK MEDIUM RIGHT-POINTING TRIANGLE | Play | documentado |
| ⏸ | U+23F8 | DOUBLE VERTICAL BAR | Pause multimedia | documentado |
| ⏯ | U+23EF | BLACK RIGHT-POINTING TRIANGLE WITH DOUBLE VERTICAL BAR | Play/Pause | documentado |
| ⏹ | U+23F9 | BLACK SQUARE FOR STOP | Stop | documentado |
| ⏮ | U+23EE | BLACK LEFT-POINTING DOUBLE TRIANGLE WITH VERTICAL BAR | Pista anterior | documentado |
| ⏭ | U+23ED | BLACK RIGHT-POINTING DOUBLE TRIANGLE WITH VERTICAL BAR | Pista siguiente | documentado |
| ⏪ | U+23EA | BLACK LEFT-POINTING DOUBLE TRIANGLE | Retroceso rápido | documentado |
| ⏩ | U+23E9 | BLACK RIGHT-POINTING DOUBLE TRIANGLE | Avance rápido | documentado |
| ⏺ | U+23FA | BLACK CIRCLE FOR RECORD | Grabar | documentado |
| ⏏ | U+23CF | EJECT SYMBOL | Expulsar | documentado |
| 🔀 | U+1F500 | TWISTED RIGHTWARDS ARROWS | Aleatorio | documentado |
| 🔁 | U+1F501 | CLOCKWISE RIGHTWARDS AND LEFTWARDS OPEN CIRCLE ARROWS | Repetir | documentado |
| 🔂 | U+1F502 | CLOCKWISE RIGHTWARDS AND LEFTWARDS OPEN CIRCLE ARROWS WITH CIRCLED ONE OVERLAY | Repetir una pista | documentado |
| 🔇 | U+1F507 | SPEAKER WITH CANCELLATION STROKE | Silenciar | documentado |
| 🔈 | U+1F508 | SPEAKER | Altavoz bajo | documentado |
| 🔉 | U+1F509 | SPEAKER WITH ONE SOUND WAVE | Altavoz medio | documentado |
| 🔊 | U+1F50A | SPEAKER WITH THREE SOUND WAVES | Altavoz alto | documentado |
| 🔅 | U+1F505 | LOW BRIGHTNESS SYMBOL | Brillo bajo | documentado |
| 🔆 | U+1F506 | HIGH BRIGHTNESS SYMBOL | Brillo alto | documentado |
| ☀ | U+2600 | BLACK SUN WITH RAYS | Brillo | provisional |
| ☾ | U+263E | LAST QUARTER MOON | Modo nocturno | provisional |
| ⚙ | U+2699 | GEAR | Ajustes | provisional |
| ⚡ | U+26A1 | HIGH VOLTAGE SIGN | Rendimiento | provisional |
| ⟳ | U+27F3 | CLOCKWISE GAPPED CIRCLE ARROW | Actualizar | provisional |
| ↶ | U+21B6 | ANTICLOCKWISE TOP SEMICIRCLE ARROW | Deshacer | provisional |
| ↷ | U+21B7 | CLOCKWISE TOP SEMICIRCLE ARROW | Rehacer | provisional |
| ⛶ | U+26F6 | SQUARE FOUR CORNERS | Pantalla completa | provisional |
| ⊕ | U+2295 | CIRCLED PLUS | Añadir | provisional |
| ⊖ | U+2296 | CIRCLED MINUS | Reducir | provisional |
| ⊗ | U+2297 | CIRCLED TIMES | Cancelar | provisional |
| ✓ | U+2713 | CHECK MARK | Confirmar | provisional |
| ✂ | U+2702 | BLACK SCISSORS | Cortar | provisional |
| ⧉ | U+29C9 | TWO JOINED SQUARES | Duplicar | provisional |
| 📋 | U+1F4CB | CLIPBOARD | Pegar | provisional |
| 💾 | U+1F4BE | FLOPPY DISK | Guardar | provisional |
| 🖶 | U+1F5B6 | PRINTER ICON | Imprimir | provisional |
| 🖩 | U+1F5A9 | POCKET CALCULATOR | Calculadora | provisional |
| 🔍 | U+1F50D | LEFT-POINTING MAGNIFYING GLASS | Buscar | provisional |
| ⚲ | U+26B2 | NEUTER | Anclaje (forma candidata; nombre Unicode no indica anclaje) | provisional |
| ⌂ | U+2302 | HOUSE | Inicio | provisional |
| ☷ | U+2637 | TRIGRAM FOR EARTH | Cuadrícula | provisional |
| 🗔 | U+1F5D4 | DESKTOP WINDOW | Ventana | provisional |
| 🔒 | U+1F512 | LOCK | Bloquear | provisional |
| 🔓 | U+1F513 | OPEN LOCK | Desbloquear | provisional |
| 🎙 | U+1F399 | STUDIO MICROPHONE | Micrófono | provisional |
| 📷 | U+1F4F7 | CAMERA | Captura/cámara | provisional |

### Fuentes de la ampliación
- https://www.unicode.org/Public/UCD/latest/charts/nameslist/2300/ (teclado, alimentación, reproducción)
- https://www.unicode.org/Public/UCD/latest/charts/nameslist/2400/ (espacio y borrado)
- https://www.unicode.org/Public/UCD/latest/charts/nameslist/2190/ (flechas)
- https://www.unicode.org/Public/UCD/latest/charts/nameslist/2B00/ (apagado)
- https://www.unicode.org/Public/UCD/latest/charts/nameslist/1F300/ (multimedia)
- https://www.unicode.org/versions/Unicode17.0.0/core-spec/chapter-22/ (contexto funcional)

Las asociaciones de productividad son propuestas del proyecto, no equivalencias normalizadas; verificar cada glifo y licencia por archivo.
