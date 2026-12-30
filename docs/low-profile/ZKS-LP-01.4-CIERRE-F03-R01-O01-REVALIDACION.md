# ZKS-LP-01.4-CIERRE-F03-R01–O01-REVALIDACIÓN

Fecha 2026-12-30 (Lima). **F03-R01 y O01 conformes en alcance dirigido; cierre formal integral LP-01.4 NO PROCEDENTE.** Se demuestra FO-RV01, residual preexistente de identidad contextual tipada (T17/C08/C09, transversal FO-T10). No constituye regresión de la aritmética v2 ni fallo O01. No se modifica código en este corte de reauditoría ni se declara un RED/GREEN nuevo.

## 1. Entrada y evidencia reproducida

- HEAD remoto 419fa142ac4e17379ca6a696ef85a0f67bea1b1f; copia local 7768e56960ac68e3da886880c3697d0cee84b09e; punto fijo da583ed (ratificación remota 8691361a0d5873fb21e5999aea84982f7c78c138). Diff de siete archivos, 488 adiciones/25 eliminaciones; sin cambios a motor, catálogo original, CI o dependencias en ese delta. PR #4 draft/open/unmerged; main 5f 06aabe3baf60de4aca23f69ba4714d2d60ad1c9a. Comparación acumulada remota: 15 commits, 30 archivos (incluye workflow CI previo, documentos, pruebas PM y módulo PM); ningún archivo protegido de 5f modificado.
- Cotejo de 31 blobs relevantes: 30 exactos, LP-01.2-CIERRE.md difiere exclusivamente por un espacio final antes de último salto (autoridad remota, contenido normativo idéntico; no reescribir). Manifiesto SHA256 5914baac0819ed799e8aeb95b85cf0bd667046e9c4995cf32f58f18a6c5d0961. Diff --check de entrada limpio.
- Reejecución local antes de crear sondas: 47/47 PM (39+8), 292/292 5f, 13/13 diagnósticos separados, 29/29 casos no temporales (5+7+17), 79/79 hashes, pip check limpio. Warning anyio del anfitrión en pytest. [Actions #21](https://github.com/zeldslayer/Zeldslayer-Keycap-Studio/actions/runs/52742746515) success; los logs de cuatro jobs se cotejaron de nuevo con todos esos recuentos y checks. No se certifican latencias.
- Sonda histórica original intacta: 60/62, dos positivos legacy esperadamente degradados; sucesora 62/62 y O01 5/5. No redefinir oráculo retrospectivamente.
- Conciliación documental: 12 IDs C ratificados, 11 IDs R abiertas, 5 AT ratificadas, 24 T, 6 FO-D ratificadas y 16 FO-T, todos contiguos y únicos. 24/24 vínculos directos C/R coinciden con plan fuente. 14 SVG, 14×5=70 celdas (28 P, 42 B); 0 observaciones externas según expediente, no se hicieron importaciones ni contactos externos durante revalidación. Ninguna reserva se levanta ni se añade.

## 2. Revisión de dos ejes

### Standards

Sin violaciones materiales documentadas de AGENTS, LP-AT02/05. Pruebas por S-P/S-G, sondas separadas, no nuevas dependencias ni ampliación geométrica; fixtures positivos enriquecidos según FO-D03. Observación no bloqueante de código duplicado: zks_profiles.py:264–271 asigna dos veces null en screenshot insuficiente; no refactorizar ahora. Diff limpio. Revisión interna por agente separado, no auditoría externa.

### Spec

FO-D01–05 implementadas según plan; FO-D06 cumple implementación, seams, regresión, y oráculos literales, pero la suficiencia de aplicación contextual (FO-T10/T17) sigue parcial por residual preexistente. La revisión fresca confirma que fixtures conservan afirmaciones, y sucesora solo enriquece dos positivos. No expansión de alcance. Un hallazgo material de identidad (FO-RV01) reproducido por ambos seams: dict equality en zks_profiles.py:258 admite True==1==1.0, False==0, también bool dentro de pitch numérico. LP-01.3 §2.4/§3.3 y T17, PLAN-RAT §§2–3 requieren contexto exacto previo a evaluar escala. El estado aceptado/medida se asignan a registro de identidad inválida. No es falsedad autenticada ni ataque a Guard. No elevarlo a defecto 5f. Eje estándares 0 bloqueantes/1 heurística menor; eje spec 1 hallazgo material preexistente, sin nuevo fallo dirigido de FO.

## 3. Sondas adversariales nuevas

Archivo ZKS-LP-01.4-CIERRE-FO-REVALIDACION-SONDAS.py y salida literal -RESULTADOS.txt, desde raíz con PYTHONPATH=motor:. (Windows: motor;.) y el intérprete del entorno existente. El script describe comparaciones y no es un gate automático; imprime discrepancias, no cambia suite. Oráculos literales/sintéticos: cinco combinaciones × dos métodos de observación × ocho casos aritméticos/estructurales (80), cuatro selecciones O01 compuestas (4), diez contextos tipados (10). Cada comparación métrica/contextual verifica resolve y evaluate conjuntamente, historial, maestro SVG, Guard valid en región sintética 6×6, bloqueo de producción y calibración no verificada. No son 94 métodos unitarios ni medidas de proveedor.

| Grupo | Resultado |
|---|---|
| FO-metric | 80/80: 0.1×3=1×0.3, signo/cero, productos > rango flotante, casi igualdad rechazada, fuente literal, extras y m nula |
| FO-O01 | 4/4: ejes nulos simultáneos, combinación conocida/desconocida, región inválida, no candidato |
| T17-identity | 5/10: cinco diferencias reales, cinco controles correctos |
| Total adicional | 89/94 |

### FO-RV01 — equivalencia de tipos en identidad histórica

| Selección válida | Registro histórico adulterado | Esperado en ambas operaciones | Observado |
|---|---|---|---|
| confirmMask=True | 1 | unverified/null | accepted/-0.1 |
| confirmMask=True | 1.0 | unverified/null | accepted/-0.1 |
| layoutPitchMm=(1,17) | (True,17) | unverified/null | accepted/-0.1 |
| confirmMask=False, dye-sub | 0 | unverified/null | accepted/-0.1 |
| confirmMask=False, dye-sub | 0.0 | unverified/null | accepted/-0.1 |

Pitch 1 es dato sintético de estrés, no tamaño real. El número no es una confirmación óptica booleana (la entrada pública exige bool); bool tampoco es pitch numérico admitido. Comparación estructural de dicts usa igualdad Python, no validación de los tipos de los valores históricos. Positivos con bool genuino o pitch correcto aceptados; discrepancias reales de texto/pitch no aplicables. Los cinco casos conservan historial, maestro, Guard y producción false; defecto de atribución, no de geometría. Reproducción adicional en código local anterior da583ed cargado mediante git show, usando registro editor cualitativo sin medida, con los cinco mismos valores: accepted/null en ambas operaciones; por tanto preexistente y no atribuible al delta v2. No exigir que 1 y 1.0 sean identidades físicas diferentes para una dimensión legítima: el defecto demostrado es la equivalencia transversal bool/número, no igualdad numérica válida.

Recomendación mínima (sin implementar): validar tipos semánticos de identidad histórica, comparar solo identidad compatible con selección, no mutar historia ni recalcular mm; preservar equiparación lícita int/float para magnitudes numéricas si corresponde, excluir bool en pitch y exigir bool genuino en confirmMask, mantener null distinto. Determinar tratamiento de entradas de contexto histórico incompatibles sin expandir otros errores; no imponer autenticación ni normalización amplia. Ratificación de tratamiento y TDD específico antes de código. FO-RV01 es identificador de hallazgo, no una duodécima reserva.

## 4. Conciliación y dictamen

Ver -TRAZA-FO.tsv (16 filas) y -TRAZA-T.tsv (24 filas; vínculos preservados). 16/16 FO-T con evidencia literal; 15 conformes en alcance ratificado, FO-T10 parcial en suficiencia contextual por contraejemplos adicionales. FO-D01–05 conformes en alcance probado; FO-D06 ejecutada como decisión metodológica, el cierre de suficiencia queda condicionado. 24/24 T con evidencia, 23 conformes experimentales (incluido T18 en corrección métrica y T03/O01), T17 parcial por FO-RV01. T18 no certifica aplicabilidad cuando T17 falla. No confundir estas cifras con métodos ejecutados.

| Contrato | Disposición de suficiencia experimental |
|---|---|
| C06 | Conforme en intención/método/metadatos y bloqueo de conversión; atribución de evidencia de máscara condicionada por C08, no predicción óptica. |
| C07 | Conforme probado; montaje no inferido ni certificado. |
| C08 | Parcial: F03-R01 corregido, FO-RV01 identidad histórica tipada residual; no mezclar evidencia de contextos. |
| C09 | Parcial: consistencia métrica y preservación histórica conformes; atribución contextual todavía insuficiente. Ninguna observación/medida externa nueva. |
| C10 | Conforme probado; interfaces existentes y sin nueva capacidad/dependencia. |
| C11 | Conforme en independencia de Guard, correspondencia, calibración y producción bloqueada; no promoción por evidencia accepted. |

C01–C05/C12 preservados, no fabricar ni certificar. Doce contratos ratificados y once reservas intactos, 5 AT, 9 rondas Wayfinder, OAS/KIS v1.3, GMK, 39 familias, Unicode, calibraciones y Q24 parcial. Sin GUI, exportación de producción, LP-01.5/5g.1, fusión ni cierre de issues #1/#3.

**Disposición:** F03-R01 y O01 conformes como correcciones dirigidas; no proceder al cierre integral LP-01.4. FO-RV01 requiere delimitar/ratificar tratamiento de identidad histórica tipada antes de implementación mínima TDD; después reauditar. No modificar los 24 criterios, 16 FO-T ni contratos fuente. Publicar exclusivamente el presente informe, matrices sucesoras, sonda y salida de diagnóstico, cinco archivos añadidos. CI documental de salida se registra en issue #3 y PR #4; CI verde no resuelve hallazgo.
