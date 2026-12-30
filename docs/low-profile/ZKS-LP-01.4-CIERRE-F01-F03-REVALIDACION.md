# ZKS-LP-01.4-CIERRE-F01–F03-REVALIDACIÓN

Fecha 2026-12-30 (Lima). Reauditoría ejecutada: **cierre experimental condicionado, no formalizado**. F01/F02 conformes en casos probados; F03-R01 material reproducido; O01 persiste como deuda menor de entrada. No modificar implementación, contratos, reservas ni motor; no iniciar LP-01.5/5g.1, GUI, producción ni fusionar PR #4.

## Entrada y verificación

- HEAD remoto 0cc22266be4f8b0f721ca60f7c2a2ba0a1443e5b, padre 278366d274da55972cc35bbca64604afbed47271. Copia local b4287de, fixed point 63ba606. Delta 4 archivos, 325 adiciones, 9 eliminaciones; 11 commits/20 archivos acumulados frente a main 5f 06aabe3baf60de4aca23f69ba4714d2d60ad1c9a, sin alteración de archivos protegidos. PR #4 abierto, draft y no fusionado.
- Cotejo remoto/local de 12 archivos clave: 11 exactos, LP-01.2-CIERRE solo diferencia de salto final, contenido normativo exacto. Autoridad remota. Diff --check limpio. SHA256 del manifiesto 5914baac0819ed799e8aeb95b85cf0bd667046e9c4995cf32f58f18a6c5d0961.
- Reproducción local: 39/39 PM, 292/292 5f, 13/13 diagnósticos, 29/29 casos no temporales (5+7+17), 79/79 hashes, pip check limpio. Warning anyio anfitrión, no proyecto. [Actions #17](https://github.com/zeldslayer/Zeldslayer-Keycap-Studio/actions/runs/52732406831) success, logs de los cuatro jobs revisados: Ubuntu 24.04 historical, Ubuntu latest current, Windows latest historical, Windows latest current con mismos recuentos y 39 métodos ok por job. No certificar latencias.
- Contratos 12/12 IDs exactos y ratificados, reservas 11/11 IDs exactos y abiertas, 5/5 AT ratificadas. Recalculo de filas T01–T24 directas 24/24 idénticas al plan y sus inversas C→T 12/12 y R→T 11/11. matriz 14×5=70, 28 P/42 B, 14 SVG, 0 ejecución externa según registro y tareas realizadas. Ninguna reserva se levanta ni se añade; F03-R01 es residual de implementación, no reserva fabril.
- Preservados 9 Wayfinder, OAS/KIS v1.3, GMK, 39 familias, Unicode, calibraciones, Q24 parcial, maestro SVG/GEOS/referencia matemática separados. CI de salida documental se registrará tras commit en #3/#4.

## Revisión de suficiencia por seams S-P/S-G

Skills code-review y tdd. Oráculo LP-01.2-CIERRE, LP-01.3-PLAN §2.4.3, §3.3 y §4, LP-01.3-CIERRE (LP-AT01–05), calibracion/LEEME, actas V1–V5 y cierre/corrección. No se crea seam ni nuevo test canónico. Sondas sintéticas reproducibles en archivo compañero -SONDAS.py, salida literal -RESULTADOS.txt; ejecutar desde raíz con PYTHONPATH=/tmp/zks-cierre-deps:motor:. PYTHONDONTWRITEBYTECODE=1 python docs/low-profile/ZKS-LP-01.4-CIERRE-F01-F03-REVALIDACION-SONDAS.py (en Windows adaptar PYTHONPATH con ; y .venv existente). Diagnóstico descriptivo no gate; imprime fallos explícitos y no cambia la regresión. 62 comparaciones independientes en grupos: F01 13/13; F02 20/20; F03 9/14; historial 14/14; integración 1/1. Total 57/62; adicionalmente 5 casos O01 de caracterización de entrada, no incluidos en 62. No declarar RED/GREEN: esta fase solo reproduce/observa.

### Standards
Sin nueva infracción estructural de AGENTS/LP-AT02/05; V5 fixtures positivos conservan expectativas, seams S-P/S-G, no helpers privados en tests, sin nueva geometría/dependencia. O01 preexistente contraviene respuesta/error explícito (§3.3). Heurísticas menores, no infracciones ni autorización de refactor: normalización repetida, vocabulario de técnica repetido, data clumps de mapas por ámbito distinto, primitive obsession/message chains de identidad. Historial Git registra código/test juntos; no prueba por sí solo el orden RED/GREEN de etapa anterior. Revisión interna, no auditoría externa.

### Spec
F01 y F02 conformes en dominio examinado. F03 parcial: captura exacta LP-02 con scaleReference={kind:editor_dimension,unit:mm,length:4,reference:screen}, measurementMm=4 → accepted/4; esperaba relative/null, historial intacto. screen ya existía en negativos V5 sin tipo válido. Otros casos reproducidos pantalla, screen width, 2x (editor_dimension), DPI 96 (metric_artifact), todos mismo resultado. No son cinco defectos independientes ni pretensión de autenticación de texto libre. Causa: tipo métrico declarado y referencia textual no garantizan procedencia explícitamente métrica; filtro reconoce ciertos términos y combinaciones, no estas fuentes meramente no métricas. No vulnera bloqueo de producción ni contención. T18/C08/C09 material; F03-R01 abierto. Referencia nominal, zoom, px, escala sin tipo, longitud 0/inf/bool ya degradan correctamente. Las dos referencias métricas sintéticas positivas conservan 4 mm. No se atribuye medida externa/física.

## Conciliación sucesora

Ver -TRAZA.tsv (24 filas sin cambiar vínculos de C/R ni precedencia histórica). 24/24 criterios con evidencia de regresión/control documental; 23 PASS en alcance literal/experimental, T18 PARCIAL por F03-R01. T03 literal PASS con O01 menor; no convertir esto en 24/24 suficiencia. F01 transversal C06 recupera suficiencia en área examinada; T17 F01/F02 conforme; T19 original outside, candidato +1 mm, evidencia accepted y producción false. Resultados separados sin certificación.

| Contrato | Disposición experimental |
|---|---|
| C06 | Conforme probado: técnica separada del modo óptico, no conversión ni predicción |
| C07 | Conforme probado: mecánica no inferida; no montaje certificado |
| C08 | Parcial por F03-R01; F01/F02 conforme en identidad/aplicabilidad probada |
| C09 | Parcial por F03-R01; historial preservado, sin ejecución externa ni certificación |
| C10 | Conforme probado: seams existentes, sin extensión geométrica/dependencia |
| C11 | Conforme probado en bloqueo y separación de Guard/evidencia; no elevación a producción, O01 menor de entrada |
C01–C05 y C12 se mantienen en el alcance literal aprobado, no fabricabilidad. Todas las 12 ratificaciones y 11 reservas intactas.

## Disposición de O01 y puerta

O01 reproducido con Drawing válido CAL-01 y región explícita: variant=None/2 → not_in_catalogue en resolve, ValueError en evaluate; variant=[] → TypeError incidental; surface=None/2 → informational y ValueError en evaluate. No se obtiene valid ni candidato en estos recorridos, no se habilita producción. Inconsistencia menor de entrada, no defecto del motor. Disposición: conservar abierta y proponer corrección mínima explícita en la siguiente autorización (decidir cómo representar null genuino; tipos inválidos con diagnóstico homogéneo; valores string desconocidos informativos/inaplicables, sin fallback). No implementarla ni darla por ratificada ahora.

F03-R01: proponer corrección dirigida que distinga procedencia métrica declarada de información no métrica, preservando histórico literal; evitar secuencia indefinida de sinónimos. Alternativas: (A) ampliar filtro conservador para los ejemplos reproducidos, mínimo delta pero riesgo de nuevas elusiones; (B) discriminar procedencia por campos estructurados específicos del tipo y referencia identificable, no mera etiqueta, mantener registros anteriores en historial y tratar insuficiencia como relative/null; más cambio de entrada y fixtures, requiere ratificación de representación antes de código. Recomendación B con alcance mínimo y sin autenticación, no red ni nuevas capacidades. No afirmar que esquema evita declaraciones falsas. Mantener positivos métricos, rechazo contextual y no escalada de estados.

Puerta de salida: (1) ratificar representación de procedencia y disposición O01; (2) RED/GREEN específico F03-R01 y O01 si autorizado, con comparación 62 sondas (5 fallos actuales deberán desaparecer) y cinco entradas O01 según contrato ratificado; (3) 39 pruebas vigentes y nuevas, 292/13/29/79, CI cuatro configuraciones y nueva revisión interna; (4) formalizar cierre solo si suficiencia material demostrada. No LP-01.5/5g.1, no merge ni cierre de issues.
