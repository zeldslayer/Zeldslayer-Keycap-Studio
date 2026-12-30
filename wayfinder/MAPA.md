# Mapa Wayfinder — Zeldslayer Key Studio
Etiqueta: wayfinder:map (seguimiento Markdown local, no repositorio externo)

## Destino
Especificación funcional y ruta de implementación de un generador vectorial local para los cinco perfiles acordados, con validación exclusivamente digital.

## Notas
Decisiones de rondas 1–8 consolidadas en [Especificación](../ESPECIFICACION.md). No repetir entrevistas generales. Plan de arranque: [Fase 1](../FASE-1.md).

## Decisiones cerradas
Alcance, plataformas, idioma, fuentes candidatas, pesos, tamaños, KIS, KLS, LED, almacenamiento, exportación, protección de límites y ajuste automático; detalle en especificación. OAS/KIS v1.3 aprobado; no es una calibración óptica terminada.
- [Cierre de armonía óptica y lenguaje GMK](GMK-cierre.md): ronda 9 aprobada, matriz de 34 conflictos y repertorio Unicode complementario.

## Frontera pendiente
- [Motor geométrico](../FASE-1.md): implementación y pruebas.
- Calibración importadores: [fixtures](../calibracion/LEEME.md); depende del acceso al editor y referencia métrica.
- Medición tipográfica: contornos de Inter disponibles; ampliar con archivos legales de otras familias.
- Diseño KIS (ejecución posterior): redibujo P0/P1, revisión de repertorio Unicode, cobertura, licencias, mediciones y offsets.
- KLS y adaptadores: dependen del motor; adaptadores requieren calibración.
- Manual definitivo: depende de la primera versión implementada y validada.

## No especificado todavía
Librería geométrica final, tolerancias físicas, dimensiones de moldes, compensaciones por tecnología, exactitud de los importadores.

## Fuera de alcance inicial
Editor completo (fase 2), impresión en caras laterales o frontal, pruebas físicas, editor de nodos integrado.

## Ampliación v1.1
[Armonía óptica por familias](../OAS-v1.1.md): requisitos y casos de prueba registrados; compensaciones concretas pendientes. Referencias GMK recibidas; ver matriz v1.2.

## Ampliación v1.2
[Ticket de cierre GMK](GMK-cierre.md): propuesta y evidencia históricas de revisión HITL (resuelta en v1.3). El mapa permanece local, no sincronizado con tracker. La implementación es una etapa posterior a Wayfinder.

## Ampliación v1.3
Frontera de planificación GMK cerrada; siguiente etapa: TDD del motor experimental, no otro ticket de decisión GMK. Permanecen las dependencias técnicas y calibraciones de ejecución arriba registradas. No hay tracker externo configurado.

## Ejecución v1.4
El ticket de decisión GMK sigue cerrado. Fase 1 iniciada (no terminada): [motor experimental](../motor/LEEME.md) y [registro TDD](../motor/TDD-LOG.txt). Repertorio Unicode ampliado sin modificar decisiones cerradas. Siguiente corte: curvas y expansión de stroke con pruebas de error; no se ha seleccionado backend definitivo ni tracker remoto.

## Traspaso v1.5
Sin nuevos tickets de decisión. Validación v0.1: 28/28 en Windows (registro del usuario) y repetición Linux 28/28. Ver [entornos](../motor/VALIDACION-ENTORNOS.md). Continuar [TDD v0.2](../motor/PLAN-TDD-v0.2.md); fase 1 abierta, código v0.1 intacto. Spike Inkscape, biblioteca final, calibración y demás dependencias sin resolver. No reabrir GMK.

## Traspaso v1.6
Sin decisiones Wayfinder nuevas. Motor v0.2 experimental en Linux: 61 casos verdes, Windows pendiente. Ver [resultados](../motor/RESULTADOS-v0.2.md). Fase 1 sigue abierta por error total, topología, maestro editable, calibraciones y demás dependencias técnicas.


## Punto de control v1.9.1
Sin nuevas decisiones Wayfinder. Motor v0.5 parcial validado en las dos plataformas ensayadas (97 pruebas). Ver [handoff vigente](../HANDOFF.md) y [plan v0.6](../motor/PLAN-TDD-v0.6.md). La frontera de Fase 1 y los requisitos pendientes permanecen abiertos; no reabrir el ticket GMK.
