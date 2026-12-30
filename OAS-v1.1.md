# OAS v1.1 — armonía óptica por familias

Estado: requisitos derivados de la observación del usuario; heurísticas y offsets concretos por calibrar. No son tolerancias de fabricación ni implementación.

## Reglas
- Mantener escala común de referencia de la fuente y distinguir cuerpo, contorno total y puntos de anclaje de componentes. La alineación óptica no equivale a normalizar cada caja a la misma altura.
- Punto `.` y dos puntos `:`: usar el punto inferior de `:` como referencia local del punto; comparar centro, diámetro aparente y forma. Coma `,` y punto y coma `;`: utilizar el componente inferior de `;` como referencia de la coma, incluyendo su cola en contención. Los puntos superiores de `:` y `;` comparten eje de referencia cuando sea viable. Si las formas difieren, registrar discrepancia y corregir solo tras revisión; no sustituir automáticamente el contorno.
- Las relaciones se aplican en coordenadas locales de cada celda o banda de leyenda, no en una coordenada absoluta compartida entre niveles. Para composiciones horizontales en una banda común, alinear los componentes homólogos sobre dicha banda. Mantener niveles y separación.
- Zona superior: acento agudo U+00B4, grave U+0060, diéresis U+00A8, circunflejo U+005E, comilla recta simple U+0027 y doble U+0022, comillas tipográficas U+2018/2019/201C/201D, grado U+00B0. Admitir tilde U+007E como variante superior configurable (también eje medio según preset). Alinear el peso visual de sus cuerpos en una banda superior relativa a la celda, con margen y offsets independientes; no igualar cajas ni escalar para forzar igualdad. Comparar comillas simples y dobles por altura, grosor y forma; grado conserva su diámetro y hueco. No confundir grado, ordinales, prima, apóstrofo y acentos; conservar Unicode y forma de la fuente. Distinguir marcas espaciadoras, combinantes y teclas muertas. No desplazar marcas combinantes separadas de su base.
- ¡/! y ¿/? aislados: centro visible como inicio, ajuste óptico por par, sin rotar automáticamente el glifo ni sustituirlo. N/Ñ y O/Q: conservar cuerpo y escala común, controlar contorno completo.
- Texto corrido y palabras: línea base y métricas tipográficas originales; no aplicar reglas de signos aislados.
- Guardar fuente/versión, ejes/peso, glifo, clase, referencia, modo de alineación, preset, desplazamientos X/Y en mm y estado de revisión. Los ajustes automáticos no cambian escala, peso ni forma sin aprobación. Reposicionar grupo si preserva relaciones; si no cabe, advertir y bloquear producción. No recortar. Validar toda geometría visible después de ajustes.

## Casos de aceptación pendientes
| Caso | Criterio |
|---|---|
| OAS-P01 . / : | Componentes inferiores alineados en coordenadas locales, sin cambio no autorizado de escala. |
| OAS-P02 , / ; | Cola íntegra; alineación local del componente homólogo. |
| OAS-P03 : / ; | Puntos superiores armonizados; detectar diferencias de forma y tamaño. |
| OAS-P04 ´ ` ¨ ^ | Banda superior común, no recorte ni deformación; offsets editables. |
| OAS-P05 ' " ‘ ’ “ ” | Alturas ópticas coherentes en banda superior; conservar diferencias entre glifos. |
| OAS-P06 ° º ª | Grado en zona superior; no sustituir ordinales ni cerrar huecos. |
| OAS-P07 ! ¡ ? ¿ | Alineación aislada por pares, métricas originales en texto. |
| OAS-P08 N Ñ O Q | Cuerpo común, contención de acento y cola. |
| OAS-P09 niveles | Relaciones locales preservadas con Shift/AltGr, sin superposición. |
| OAS-P10 límite | Reposicionar grupo si es posible; si no, pedir cambio de tamaño/peso o composición. |
| OAS-P11 texto y Unicode | Mantener composición de acentos y semántica de marcas espaciadoras/combinantes y teclas muertas. |

## Referencias GMK
Recibidas tres imágenes; originales en referencias-GMK/. Ver MATRIZ-OAS-KIS-v1.2.md. No se han medido contornos ni confirmado identificación de todos los símbolos. No bloquean motor experimental.
