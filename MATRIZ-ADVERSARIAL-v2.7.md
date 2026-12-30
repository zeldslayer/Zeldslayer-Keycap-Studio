# Matriz adversarial v2.7 — candidato acumulativo

Estado: revisión local de las 25 filas, con evidencia acotada y alcance residual explícito. **No** es una matriz de demostración exhaustiva. Windows de entrada 214/214 según el usuario; Linux de candidato 292/292, 13 diagnósticos separados. Las nuevas evidencias Linux requieren validación del candidato en Windows. Un negativo conservador puede ser GeometryError o certificado ausente/Guard uncertain; no implica SVG matemáticamente inválido. Los casos positivos de arcos preservan análisis unverified y cota None.

| ID | Escenario | Resultado exigido | Evidencia ejecutada y alcance |
|---|---|---|---|
| Q01 | Traslación | valid | 5d `test_affine_support_and_small_overflow[Q01]`, valid/outside, Linux |
| Q02 | Rotación afín | valid | 5d Q02, rotate(30), Linux |
| Q03 | Escalado anisotrópico | valid | 5d Q03 y `test_anisotropic_viewbox`, Linux |
| Q04 | Cizalla | valid | 5d Q04 y semiplano oblicuo, Linux |
| Q05 | Reflexión | valid | 5d Q05, Linux; evidencia histórica 60° con sweep invertido |
| Q06 | Transformaciones compuestas | valid | 5d Q06 y Q06-nested, Linux |
| Q07 | Desborde 1e-4 mm | outside | 5d siete mapas, dos paredes por mapa, Linux |
| Q08 | Desborde 1e-7 mm | outside | 5d siete mapas, dos paredes por mapa, Linux; 5a.1 soporte |
| Q09 | Tangencia exacta | conservador | 5d `test_Q09_exact_tangent_at_zero`: uncertain en y=0 exacto, valid/outside a ±1e-7, Linux |
| Q10 | Radios casi iguales | sin certificado indebido | A/B04 y perturbaciones individuales, Linux y Windows previos; evidencia finita |
| Q11 | Centros casi coincidentes | sin certificado indebido | Parcial: B05/B05b y 5e `test_Q11_nearby_distinct_circle_centers`, separación ~0,002 mm, Linux; no separación arbitrariamente pequeña ni caso genuino Q3 cercano |
| Q12 | Intercambio equivalente de ejes | valid | A/B02/B10, equivalencias verificadas Linux/Windows |
| Q13 | Recorrido doble | rechazo seguro | 5c.1 doble triángulo Linux/Windows; D12 dos subtrayectos en ambas reglas Linux, evidencia acotada |
| Q14 | Orden incorrecto | rechazo seguro | C10 cruzado cuadrático y circular Linux/Windows; etapa de rechazo no aislada |
| Q15 | Autointersección | rechazo seguro | Orden cruzado circular/cuadrático, 5c.1 Linux/Windows y combinaciones de flags 5c.2, etapa de rechazo no aislada |
| Q16 | Dos arcos mayores incompatibles | rechazo seguro | 16 combinaciones triángulo Linux/Windows, 32 combinaciones cuatro vértices Linux; ambos rellenos |
| Q17 | Sweep inconsistente | rechazo seguro | 5c.1 Linux/Windows; D12 ambas reglas Linux |
| Q18 | Arco diametral no soportado en anillo | conservador | Parcial: D09 círculo 3 arcos, flags y reglas; pares circulares y no circulares 30° válidos por ruta separada, Linux. Sin fixture genuino no circular Q3 de 3+ vértices con diámetro exacto |
| Q19 | Próximo a diámetro | según demostración | D10 circular a ~0,002 rad y no circular exacto a ~0,183 rad, ambos lados del diámetro y flags correctos/incorrectos, Linux; no límite arbitrariamente cercano a cero intervalar |
| Q20 | Vértices casi colineales | según demostración | Parcial: B07/B07b, positivo circular, Linux/Windows; sin positivo genuino no circular casi colineal |
| Q21 | Corrección de radios necesaria | sin certificado indebido de anillo | B09 conservador; tapas con corrección válidas por ruta separada según pruebas históricas. No prohibición universal de corrección SVG |
| Q22 | Transformación singular | rechazo seguro | 5d tres transformaciones singulares, GeometryError Linux |
| Q23 | Exceso de arcos | rechazo seguro | 5e control positivo 64 arcos y negativo 65 exactos, Linux; 65 importado sin certificado/uncertain en observación adicional; no garantía temporal |
| Q24 | Exceso de límite algebraico | rechazo seguro | **Parcial**: AC01–04b, AC10b–c; rechazo inyectado del constructor real y Guard uncertain comprobados; 100 SVG pico 2117 bits sin excesos; alcanzabilidad natural no demostrada |
| Q25 | Configuración algebraica no soportada | uncertain | B11 31° no circular, uncertain Linux/Windows previos |

Referencias de evidencia: `motor/auditoria-v2.7/CORTE-4B2b5a1.md`, `CORTE-4B2b5a2.md`, `CORTE-4B2b5b.md`, `CORTE-4B2b5c1.md`, `CORTE-4B2b5c2-final.md`, `CORTE-4B2b5d.md`, `CORTE-4B2b5e.md`, `CORTE-4B2b5f.md`. Los identificadores D01–D08 no estaban definidos individualmente en el traspaso; la revisión por fenómenos se documenta en 5c.2, no se asignan IDs inventados.
