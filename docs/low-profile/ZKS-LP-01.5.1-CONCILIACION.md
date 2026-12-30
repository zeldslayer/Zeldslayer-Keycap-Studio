# ZKS-LP-01.5.1 — Conciliación documental y arquitectónica LP / v2.7

Fecha: 2026-12-30 (Lima). **Conciliación documental realizada; retorno geométrico condicional, no autorizado en este corte.** No es ratificación de una estrategia nueva ni cierre global LP-01.5. Autorización: «ZKS-LP-01.5.1 — Conciliación documental y arquitectónica entre la implementación experimental MBK/LPF y la rama v2.7, evaluación de las condiciones de retorno a 4B.2b.5g.1 y delimitación de las obligaciones pendientes, preservando la base 5f, los doce contratos y las once reservas abiertas, sin iniciar todavía la auditoría geométrica ni fusionar el PR #4.»

## 1. Autoridad y preflight

- Base 5f pública `06aabe3baf60de4aca23f69ba4714d2d60ad1c9a` (main); entrada PR #4 `1ec40fa8a9e4c004d1d1cef5896240bb478eae91` (borrador, abierto, no fusionado); copia local documental `3e0665c727b0d7f2a9b4374593191bfb46401571`. El SHA público es autoridad, no el identificador local.
- Cotejo de entrada: 13/14 blobs exactos; LP-01.2-CIERRE.md conserva la discrepancia histórica de espacio final ya documentada en cierre formal (autoridad remota, sin modificación). Diff remoto 5f→entrada: 21 commits, 46 archivos (45 añadidos y solo workflow modificado previamente, +4/-0); ninguna ruta protegida alterada.
- Manifiesto público `ci/baseline.sha256` SHA256 `5914baac0819ed799e8aeb95b85cf0bd667046e9c4995cf32f58f18a6c5d0961`: 79/79 comprobados localmente en este corte. El manifiesto privado de 228 entradas se verificó históricamente al importar; no se equipara al subconjunto público. Mantener exclusiones de recursos de terceros según PUBLICATION.
- [Actions #27](https://github.com/zeldslayer/Zeldslayer-Keycap-Studio/actions/runs/52754004615) cuatro jobs success: Linux histórico/actual y Windows histórico/actual. Cotejo actual de logs de entrada: cada job 292 regresión, 13 diagnósticos, 55 PM, 79 hashes, pip check limpio. Los 29 casos de los tres benchmarks comparan columnas no temporales (CI exige coincidencia exacta; no certificar latencia).
- [Cierre LP-01.4](ZKS-LP-01.4-CIERRE-FORMAL.md) es autoridad de V1–V5 y correcciones F01–F03, F03-R01/O01 y FO-RV01. Sus [64 unidades](ZKS-LP-01.4-CIERRE-FORMAL-TRAZA.tsv) y [11 reservas](ZKS-LP-01.4-CIERRE-FORMAL-RESERVAS.tsv) no se reescriben. Contratos [LP-C01–12](ZKS-LP-01.2-CIERRE.md), aprobación [LP-AT01–05](ZKS-LP-01.3-CIERRE.md) y [plan CAL/TDD](ZKS-LP-01.3-PLAN-CAL-TDD.md) continúan en vigor.
- El expediente 5f conserva sus textos históricos (incluidas menciones entonces pendientes de Windows); el usuario informó validación posterior y Actions acredita ejecución en runners, no recuperación del ZIP validado privado ni equivalencia a cualquier Windows local. No actualizar retroactivamente esos textos.

## 2. Conciliación de módulos e interfaces

| Dominio | Situación observada | Frontera al retorno |
|---|---|---|
| S-P Profile Manager | Módulo separado `zks_profiles.py`: catalog, resolve_selection, evaluate_drawing; copia catálogo histórico recibido, cinco combinaciones LP. Contexto tipado, procedencia métrica v2 y óptica/evidencia independientes. | Datos y elegibilidad; sin persistencia, GUI, certificación fabril ni exportación productiva. No nueva interfaz. |
| S-G Geometry Guard | `Drawing` completo, región experimental explícita, assess_containment; no inferir área de envolvente ni pitch. Se conserva topologyStatus y totalBoundMm; valid/outside/uncertain no equivalen a correspondencia certificada. | 5g.1 utilizará import_svg y assess_containment directamente, con referencia matemática independiente de maestro y GEOS. |
| S-P → S-G | Imports de Drawing, GeometryError, assess_containment, Offsets, place_from_master, reposition_rectangle y helper preexistente guard.validate_polygon; no dependencia inversa del motor hacia Profile Manager observada. | El helper existente es detalle de integración LP, no nueva interfaz de auditoría. En dibujo no poligonal la colocación queda uncertain; no extender reposicionamiento. |
| S-D / calibración | 14 SVG originales protegidos, 70 celdas (28 P candidatas, incluidas dos de máscara; 42 B), cero observaciones externas según cierre. | No efectuar calibración ni solicitar evidencia; las P no equivalen a pruebas ejecutadas. |

La lectura estática, orientada por codebase-design, mantiene profundidad y localidad de ambos módulos: el motor concentra decisión matemática; PM concentra identidad y aplicabilidad de evidencia. Eliminar la separación mezclaría estado de proveedor con geometría; no se justifica un adaptador nuevo, duplicar certificación ni rediseñar. Sin región no hay contención; con región experimental no hay validación de perfil. El original SVG, dimensiones del maestro 6×6 mm/viewBox 24×24 y offsets se preservan, sin reescalado automático. Independencia entre maestro SVG, GEOS y referencia matemática no se negocia.

## 3. Conciliación de alcance y obligaciones

[Registro de obligaciones](ZKS-LP-01.5.1-OBLIGACIONES.tsv) conserva las 25 filas Q01–Q25 con sus escenarios, resultados exigidos y evidencia textual; las 11 LP-R con evidencia faltante, disposición, vínculos y seguimiento. Son denominadores diferentes y los tres renglones de contexto D/recursos no constituyen nuevos contratos. El cierre de 64 unidades sigue 6 RV-D + 12 RV-T + 16 FO-T + 24 T + 6 LP-C; FO-D01–06 permanecen por referencia, no se suman. No levantar ninguna reserva.

Cinco combinaciones conservadas: MBK dye-sub y shine-through; LPF dye-sub, láser opaco y shine-through. Dos combinaciones LPF sin confirmación industrial específica; stock no equivale a custom, PFF no sustituye LPF. No añadir variante ni inferir compatibilidad mecánica/óptica. Las 11 reservas bloquean las afirmaciones que les corresponden sobre medidas, región, fabricación, editor, iluminación o montaje; **no son prerrequisito de auditoría matemática pura** con regiones sintéticas explícitas. No declarar cerrada issue #3.

Prioridades candidatas para 5g.1 (sin ejecución):
1. Q18/D09 y Q19/D10: anillos genuinos no circulares Q3 de 3+ vértices con diámetro exacto y aproximación al umbral intervalar bilateral. Controlar selección de arco, sweep y fill-rule; pares válidos por ruta distinta no demuestran anillo.
2. Q11 y Q20: familias genuinamente cuadráticas de centros distintos próximos y positivos casi colineales; distinguir pertenencia y signo exactos de aproximaciones GEOS.
3. Q24 y recursos: revisar alcanzabilidad natural desde SVG, no confundir inyección del constructor con testigo; 100 SVG previos, pico 2117 bits sin exceso. Presupuesto posoperación y análisis antes de certify conservan riesgo de coste. Q23 64/65 no garantiza latencia. Q24 permanece parcial hasta demostración natural; no prometer encontrar testigo.
4. Q14/Q15: si procede, aislar etapa de rechazo sin reinterpretar negativo conservador. D01–D08 carecían de definición individual; conservar fenómeno y recuperar autoridad solo si disponible. D11/D12 ya caracterizados de forma acotada. No ampliar capacidades.

Diseño futuro, no autorizado: referencia exacta mediante aritmética racional/cuadrática sin SymPy, invariantes de centro/cuerda/orientación y soporte independientes; suites mediante interfaces públicas, distinguir caracterización inicial que pasa de RED/GREEN ante defecto demostrado. No inferir corrección universal, no introducir dependencias. Mantener pruebas de diagnóstico separadas y tres benchmarks por columnas no temporales.

## 4. Puertas y estrategia propuesta

[Puertas](ZKS-LP-01.5.1-PUERTAS.tsv) separa integridad técnica, gobernanza y autorización. Issue #1 deja pendiente el tag de base validada antes de abrir auditoría residual; el éxito CI permite acreditar condición técnica, no sustituye ese requisito administrativo sin decisión expresa. No se crea tag, release ni rama en este corte. Dos alternativas para ratificación siguiente: (A) resolver tag documentado sobre SHA 5f, sin release; (B) excepción explícita que acepte SHA inmutable, manifiesto y CI como anclaje, sin afirmar que se creó tag. Preferencia A por fidelidad al checklist; B si no hay acceso a operación de tag y titular acepta excepción.

Recomendación arquitectónica: rama separada desde 5f para 5g.1, sin fusionar PR #4 ni tomar su HEAD como base matemática. Reduce confusión causal y mantiene intacta regresión original. Trabajar dentro del PR #4 mezclaría linajes; alternativa no preferida. Si después hay defecto probado del motor, corrección mínima TDD en rama residual autorizada y, solo en etapa de integración autorizada, revalidar impactos PM (55 pruebas y trazabilidad de 64 unidades según impacto, sin alterar oráculos), 292, 13, tres benchmarks y CI multiplataforma. No afirmar aprobación anticipada de integración.

## 5. Disposición y salida

LP-01.5.1 cierra exclusivamente la conciliación documental, con retorno condicionado a resolución de P04, ratificación P05 y autorización P06. La estrategia y criterios son propuestas administrativas, no contratos ratificados nuevos. No abrir 5g.1, no ejecución de sondas geométricas, no calibración externa, GUI o producción. Preservar Wayfinder, OAS/KIS v1.3, repertorio Unicode, referencias GMK y calibraciones según alcance de publicación, base 5f y Q24 parcial. 4B.2b.4 y Fase 1 abiertas, 4B.2c no automático. No auditoría externa independiente.

PQA de salida: solo tres documentos nuevos, sin cambios de código, pruebas, workflows, fuentes o dependencias; cotejo de filas, hashes y delta remoto. La CI automática de regresión del commit documental no es apertura de 5g.1; resultado se registrará tras ejecución, no se anticipa. No fusionar PR #4, no cerrar issues #1/#3. Próxima etapa propuesta: **LP-01.5.2 — ratificación de estrategia de retorno y resolución explícita de puerta GH08/tag**, sin iniciar 5g.1 ni fusionar PR #4.
