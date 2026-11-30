# Detectores de IA: cómo funcionan y qué esperar

Información pública a noviembre de 2026. Los proveedores actualizan sus modelos con frecuencia y no publican los detalles técnicos, así que trata todo esto como orientativo.

## 1. Tipos de detector
1. **Estadísticos (perplejidad / burstiness)**: miden qué tan predecible es el texto para un modelo de lenguaje (GPTZero en sus inicios, DetectGPT, Binoculars). Fallan con textos humanos muy formales o de no nativos, que son predecibles.
2. **Clasificadores entrenados**: un modelo tipo transformer entrenado con millones de ejemplos humanos y de IA (Turnitin, Copyleaks, Originality.ai, GPTZero actual). Aprenden rasgos de estilo, estructura y distribución de palabras, no solo perplejidad.
3. **Marcas de agua**: el proveedor de la IA inserta un patrón estadístico invisible en la elección de palabras (por ejemplo, SynthID Text de Google en Gemini). No se ve ni se puede "limpiar" con formato: solo lo diluye una reescritura real, con otras palabras y otra estructura. Editar poco no basta. Se ha reportado que otros proveedores preparan marcas similares; tómalo como posible en cualquier modelo.

## 2. Turnitin en concreto
- Divide el documento en segmentos solapados de unos cientos de palabras, puntúa cada oración y agrega. Por eso el informe resalta frases y párrafos, no solo da un número.
- Necesita un mínimo de texto en prosa (unas 300 palabras) y no evalúa bien listas, tablas, código ni bibliografía.
- Muestra porcentajes bajos (1-19%) con un asterisco en vez de la cifra, porque reconoce que en ese rango los falsos positivos son frecuentes.
- Distingue "texto generado por IA" de "texto generado por IA y luego parafraseado por IA" (QuillBot y similares).
- Desde agosto de 2025 tiene **detección de bypassers**: busca la huella de las herramientas "humanizadoras" automáticas.
- **Idiomas (a noviembre de 2026)**: la detección de IA existe en inglés, español y japonés, y en árabe desde agosto de 2026 (otras fuentes mencionan también neerlandés, alemán y turco desde octubre, sin confirmar en la página de Turnitin). La detección de **parafraseo y de bypassers sigue siendo solo para inglés**.
- **Modelo en español reentrenado en mayo de 2026** para reconocer texto de modelos más nuevos (GPT-5, Gemini 2.5 Flash). Los informes anteriores no se recalculan. Conclusión práctica: en español, Turnitin sí detecta IA "pura" de modelos recientes, aunque no tenga el detector de humanizadores.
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

## 6. Fuentes
- Turnitin, [Product updates](https://guides.turnitin.com/hc/en-us/articles/29645383597965-Turnitin-product-updates) y [AI writing detection model](https://guides.turnitin.com/hc/en-us/articles/28294949544717-AI-writing-detection-model) (consultadas vía buscador, noviembre de 2026).
- Detección de bypassers (2025): [Plagiarism Today](https://www.plagiarismtoday.com/2025/08/27/turnitin-launches-anti-ai-humanizer-feature/), [The Journal](https://thejournal.com/articles/2025/09/02/new-turnitin-bypasser-detection-feature-helps-identify-use-of-ai-humanizer-tools.aspx).
- Señales nuevas de 2026: [Fast Company sobre el análisis de The Economist](https://www.fastcompany.com/91584243/how-to-identify-ai-generated-writing-viral-report-has-surprising-new-clues-economist), [Inc. sobre el estudio de Graphite](https://www.inc.com/chris-morris/wondering-if-ai-wrote-that-document-these-are-the-surprising-new-clues/91413963).