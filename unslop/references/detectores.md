# Detectores de IA: cómo funcionan y qué esperar

Información pública a noviembre de 2026. Los proveedores actualizan sus modelos con frecuencia y no publican los detalles técnicos, así que trata todo esto como orientativo.

## 1. Tipos de detector
1. **Estadísticos (perplejidad / burstiness)**: miden qué tan predecible es el texto para un modelo de lenguaje (GPTZero en sus inicios, DetectGPT, Binoculars). Fallan con textos humanos muy formales o de no nativos, que son predecibles.
2. **Clasificadores entrenados**: un modelo tipo transformer entrenado con millones de ejemplos humanos y de IA (Turnitin, Copyleaks, Originality.ai, GPTZero actual). Aprenden rasgos de estilo, estructura y distribución de palabras, no solo perplejidad.
3. **Marcas de agua**: algunos proveedores de IA pueden insertar patrones estadísticos invisibles en lo que genera su modelo. Reescribir a fondo los diluye; no dependen de lo que mira esta skill.

## 2. Turnitin en concreto
- Divide el documento en segmentos solapados de unos cientos de palabras, puntúa cada oración y agrega. Por eso el informe resalta frases y párrafos, no solo da un número.
- Necesita un mínimo de texto en prosa (unas 300 palabras) y no evalúa bien listas, tablas, código ni bibliografía.
- Muestra porcentajes bajos (1-19%) con un asterisco en vez de la cifra, porque reconoce que en ese rango los falsos positivos son frecuentes.
- Distingue "texto generado por IA" de "texto generado por IA y luego parafraseado por IA" (QuillBot y similares).
- Desde agosto de 2025 tiene **detección de bypassers**: busca la huella de las herramientas "humanizadoras" automáticas. Al lanzarse funcionaba solo en inglés. Tiene detección de IA en español desde 2024.
- Turnitin dice que su falso positivo es menor al 1% a nivel de documento; investigadores independientes lo discuten y la propia empresa dice que el resultado no debe usarse como única prueba.

## 3. Qué NO funciona (o empeora las cosas)
| Truco | Por qué falla |
|---|---|
| Sinónimos / parafraseador automático | La estructura queda intacta; Turnitin lo clasifica como "AI-paraphrased". |
| Humanizadores web (pegar y copiar) | Dejan su propia huella; justo lo que busca la detección de bypassers. Suelen arruinar la redacción. |
| Homoglifos (letras cirílicas que parecen latinas) | Se detectan como manipulación; el texto deja de ser buscable y llama la atención del docente. |
| Caracteres invisibles, espacios raros, texto blanco | Igual: se ven en el informe y es prueba de intención de engañar. |
| Errores ortográficos a propósito | Bajan la nota y no cambian la estructura. |
| Traducir a otro idioma y volver | Produce calcos raros y sigue siendo texto de máquina. |
| Pedirle a la IA "escribe como humano" | Cambia algunas palabras; la uniformidad sigue. |

## 4. Qué sí reduce las señales
En orden de impacto:
1. **Contenido propio**: experiencias, datos, contexto, opiniones del autor (ver `ritmo-y-estructura.md` §5).
2. **Reestructurar**: orden de los argumentos, apertura y cierre, párrafos asimétricos.
3. **Ritmo irregular**: longitud y arranque de oraciones variados.
4. **Léxico simple y preciso** en vez del registro "LLM".
5. **Escribir partes a mano**: el autor reescribe con sus palabras al menos la introducción, la conclusión y las transiciones. Es lo que más rompe la uniformidad estadística.

## 5. Expectativas honestas
- Nadie puede garantizar un porcentaje. Dos detectores dan resultados distintos sobre el mismo texto, y el mismo detector cambia entre versiones.
- Los textos humanos también salen marcados (sobre todo los muy formales, los de estudiantes no nativos y los que siguen plantillas rígidas). Si es el caso del usuario, el modo `ligero` y una explicación de qué rasgos pudieron disparar el detector suelen bastar.
- Lo que más protege al autor ante una revisión no es el número, es poder demostrar el proceso: borradores, historial de versiones (Google Docs, Word con OneDrive), notas, y poder explicar y defender el texto con sus palabras.
