# Ritmo y estructura

El léxico se arregla en minutos; el ritmo y la estructura son lo que separa un texto "limpio de muletillas" de uno que suena a persona. También es lo que más pesa en los detectores.

## 1. Por qué el ritmo importa: perplejidad y *burstiness*
- **Perplejidad**: qué tan predecible es cada palabra para un modelo de lenguaje. Un LLM elige, por diseño, continuaciones probables, así que su texto tiene perplejidad baja y pareja. Los humanos eligen a veces la palabra menos obvia, cuentan detalles inesperados, cambian de rumbo.
- **Burstiness** (variabilidad): cuánto cambia esa predictibilidad, y la longitud y forma de las oraciones, a lo largo del texto. Los humanos escriben a ráfagas: una oración larga con dos subordinadas, luego una de cinco palabras. Los modelos producen oraciones de largo y estructura muy parecidos.

Los clasificadores comerciales (Turnitin, GPTZero, Copyleaks, Originality) no son solo perplejidad, pero aprenden rasgos muy relacionados: distribución de palabras probables, uniformidad, estructura repetida. Por eso cambiar sinónimos sirve poco: la forma sigue igual.

## 2. Métricas que mide `analizar.py`
| Métrica | Texto típico de IA | Texto humano típico | Objetivo al reescribir |
|---|---|---|---|
| CV de longitud de oración (desviación / media) | 0.20-0.35 | 0.45-0.80 | ≥ 0.45 |
| % de oraciones entre 14 y 30 palabras | 70-90% | 35-55% | < 60% |
| % de oraciones cortas (≤ 8 palabras) | 0-5% | 10-25% | ≥ 10% |
| CV de longitud de párrafo | < 0.20 | 0.35+ | ≥ 0.30 |
| Oraciones que empiezan con conector | 25-40% | 5-12% | < 12% |
| Tríadas por 1000 palabras | 6-15 | 1-3 | ≤ 2-3 |
| Párrafos que cierran con una frase interpretativa | 30-60% | 5-20% | ≤ 25% |
| CV de la puntuación interna por oración | < 0.45 | 0.6+ | ≥ 0.45 |

Además, el script lista las **zonas calientes**: los párrafos con más señales juntas. Turnitin también puntúa por segmentos, así que un solo párrafo muy "de IA" puede pesar en el resultado aunque el resto esté bien.

Son referencias aproximadas para prosa en español o inglés (ensayo, informe, artículo). En textos técnicos o legales los humanos también son más uniformes; no fuerces.

## 3. Técnicas de ritmo
1. **Corta una idea importante en una oración breve**, justo después de una larga que la prepara. "El sistema devuelve los errores en minutos. Antes eran siete días."
2. **Funde dos oraciones cortas y relacionadas** con una subordinada ("como", "porque", "aunque", "cuando", "mientras", relativo "que/donde") en vez de un conector suelto al inicio.
3. **Mueve el arranque**: empieza por el complemento ("Para el docente, el cambio..."), por una cifra, por la subordinada ("Aunque nadie lo pidió, ..."), por el verbo en una pregunta.
4. **Incisos naturales**: un paréntesis con una aclaración o un comentario breve; dos comas con un aposición. Sin abusar.
5. **Enumera de forma irregular**: dos elementos, o cuatro con uno desarrollado, en vez de tres paralelos.
6. **Rompe el molde del párrafo**: no todos empiezan con la idea general. Algunos empiezan con el ejemplo y llegan a la idea; otros son de una o dos oraciones.
7. **Cambios de registro mínimos** donde el género lo permite: una concesión ("eso sí"), una reformulación coloquial ("o sea, ..."), una pregunta que el autor de verdad se hace.
8. **Lee en voz alta**: si todas las oraciones respiran igual, cambia una de cada tres.

## 4. Estructura macro: la plantilla de IA y cómo romperla
Plantilla típica:
1. Introducción: contexto grandilocuente + "En este ensayo se abordará X, Y y Z".
2. Tres desarrollos simétricos, uno por punto, cada uno con subtítulo.
3. Párrafo "Sin embargo, también existen desafíos...".
4. "En conclusión, ..." que repite los tres puntos y termina en "el futuro es prometedor".

Alternativas según el género:
- **Ensayo / artículo de opinión**: abre con un caso, una escena, un dato o la tesis directa. Desarrolla en el orden en que el argumento lo necesita (a veces la objeción va primero). Cierra con una postura, una consecuencia o una pregunta concreta.
- **Informe académico**: la estructura formal se mantiene (introducción, desarrollo, conclusiones), pero cada sección dice cosas concretas sobre ESTE trabajo: objetivo específico, método real, resultados con cifras, conclusiones que responden a los objetivos y limitaciones honestas. Lo humano está en lo específico, no en romper la estructura.
- **Post / blog**: gancho concreto, una idea principal, un ejemplo, un cierre corto. Nada de "En conclusión".
- **Correo**: el pedido o la información en la primera o segunda oración. Sin "Espero que este mensaje te encuentre bien" salvo que el autor escriba así.

## 5. Contenido específico: el mayor "humanizador"
Los detectores y los lectores reaccionan a lo mismo: un texto que podría haber sido escrito sobre cualquier caso. Lo que un modelo no tiene es:
- La experiencia del autor (qué vio, qué le pasó, qué hizo en el laboratorio, qué dijo el docente).
- El contexto local (la ciudad, la universidad, la empresa, el curso, la normativa del país).
- Datos propios (resultados del experimento, encuestas que hizo, cifras de su trabajo).
- Opiniones con razones, incluidas dudas reales.
- Lecturas concretas del curso (el autor que vieron en clase, la página).

Pide estos elementos en modo `profundo` y deja marcadores `[COMPLETAR: ...]` cuando falten. Tres o cuatro detalles reales en un texto de 1000 palabras cambian más que cien sinónimos.
