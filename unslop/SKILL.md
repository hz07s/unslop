---
name: unslop
description: Reescribe textos generados o asistidos por IA (ensayos, informes, artículos, monografías, posts, correos, cartas) para que suenen escritos por una persona. Elimina los patrones de redacción de los modelos de lenguaje (muletillas, inflación, tríadas, paralelismos, ritmo monótono, formato de chatbot), aplica la voz del autor y baja las señales que miran detectores como Turnitin, GPTZero o Copyleaks, sin trucos que los delaten. Funciona en español e inglés. Úsalo cuando el usuario diga /unslop, "humanizar", "humaniza este texto", "que no parezca hecho con IA", "suena a ChatGPT", "bájale el % de IA", "pasa Turnitin", "Turnitin me marcó esto" o "reescríbelo más natural".
argument-hint: "<archivo o texto> [ligero|medio|profundo] [academico|informe|articulo|blog|redes|correo|carta] [analizar | voz | entrevista | registrar]"
---

# /unslop

Objetivo: entregar un texto que una persona atenta lea como escrito por un humano con criterio, que conserve el significado, los datos y las citas del original, y que dé menos señales a los detectores automáticos.

Lo que de verdad hace humano un texto no es cambiar sinónimos: es **contenido específico, decisiones de estructura y ritmo irregular**. Los detectores modernos están entrenados contra los parafraseadores y "humanizadores" de sinónimos, así que esta skill trabaja de arriba abajo (estructura, contenido, oraciones, léxico, formato), en ese orden.

## Archivos de apoyo (léelos cuando toque, no todos de golpe)
- `references/patrones-es.md`: catálogo de patrones de IA en español con alternativas. **Léelo siempre** si el texto está en español.
- `references/patrones-en.md`: lo mismo para inglés.
- `references/ritmo-y-estructura.md`: perplejidad, *burstiness*, ritmo de oraciones y párrafos, estructura macro. Léelo en modo `medio` y `profundo`.
- `references/detectores.md`: cómo funcionan Turnitin, GPTZero y compañía, qué funciona y qué los delata. Léelo si el usuario menciona un detector o un porcentaje.
- `references/generos.md`: ajustes por tipo de texto (académico, informe, artículo, redes, correo, carta).
- `references/voz.md`: cómo extraer y aplicar la voz del autor a partir de muestras.
- `references/ejemplos.md`: pares antes/después comentados. Úsalos para calibrar el nivel.
- `references/entrevista.md`: modo `entrevista` (el texto se arma con las palabras del autor). Léelo en ese modo.
- `references/validacion.md`: cómo probar con detectores y registrar lo que sigue fallando. Léelo en `registrar` o si el usuario trae un resultado de un detector.
- `scripts/analizar.py`: diagnóstico automático (solo biblioteca estándar de Python). `scripts/patrones.json`: su léxico.

## 0. Modos
- `ligero`: limpia léxico, formato y residuos de chat; casi no toca la estructura. Para textos que ya son buenos.
- `medio` (por defecto): además, reescribe el ritmo, cambia arranques, rompe tríadas y paralelismos, reorganiza párrafos.
- `profundo`: además, rehace la estructura (introducción, orden de argumentos, cierre), mete contenido concreto y voz propia. Es el que más baja la señal de IA y el que más pide al usuario.
- `analizar`: solo diagnóstico. Ejecuta el script, lista los patrones encontrados y da 5 recomendaciones priorizadas. No reescribe.
- `voz`: construye o actualiza el perfil de voz del usuario (ver `references/voz.md`) y lo guarda en `~/.claude/unslop/voz.md`.
- `entrevista`: el más fiable de todos. En vez de reescribir el texto de IA, le hace preguntas al autor y arma el texto con sus propias respuestas (ver `references/entrevista.md`). Recomiéndalo para trabajos importantes o cuando un detector siguió marcando después de `profundo`.
- `registrar`: el usuario trae el resultado de un detector (porcentaje, frases resaltadas o una captura). Reescribe solo lo resaltado y agrega las construcciones que siguieron marcando a `~/.claude/unslop/patrones-propios.json` (ver `references/validacion.md`).

**Qué tan fiable es cada camino** (dilo así al usuario cuando pregunte por Turnitin, sin inventar porcentajes):
1. `entrevista`, o `profundo` con los `[COMPLETAR]` rellenados por el autor: lo más fiable, porque buena parte del texto es humano de verdad.
2. `profundo` sin aporte del autor: baja mucho las señales, pero el contenido sigue siendo el del modelo.
3. `medio` o `ligero`: limpia el estilo; no basta para un texto 100% generado si se va a pasar por un detector.

## 1. Entrada y contexto
1. Obtén el texto: pegado en el chat, o un archivo (`.txt`, `.md`, `.docx`; para `.pdf` extrae el texto primero). Si es largo (más de ~2500 palabras), trabaja por secciones y mantén la coherencia entre ellas.
2. Deduce lo que puedas del propio texto (idioma, variante, género, registro). Pregunta **en un solo mensaje y solo lo que falte y cambie el resultado**:
   - Tipo de texto y destino: ¿curso (cuál), blog, LinkedIn, correo, publicación?
   - Modo (`ligero`, `medio`, `profundo`).
   - ¿Tiene muestras de su propia escritura? (o si ya existe `~/.claude/unslop/voz.md`, úsalo sin preguntar).
   - Para `profundo`: datos propios que se puedan meter. Experiencias, ejemplos de clase, cifras de su trabajo, el contexto local, la opinión del autor.
   - Si lo sabe: ¿con qué IA se generó (ChatGPT, Gemini, Claude, Copilot...)? Cada familia de modelos tiene señales propias (ver `references/patrones-es.md` §16), así que conviene saber cuáles buscar.
   Si el usuario no responde o dice "tú decide", usa `medio`, conserva el registro original y sigue.
3. Variante del español: respeta la del texto o la del usuario. Si no hay pista, usa un español latinoamericano neutro (no "vosotros", no "ordenador" ni "móvil" si el autor dice "computadora" y "celular").

## 2. Diagnóstico
1. Guarda el texto original en un archivo temporal y ejecuta:
   `python <ruta-de-la-skill>/scripts/analizar.py original.txt` (o `uv run`, o `py` en Windows).
   Si no se puede ejecutar Python (por ejemplo, sin entorno de código), haz el diagnóstico a mano con `references/patrones-*.md`.
2. Lee el informe: índice, componentes, **zonas calientes** (los párrafos con más señales: empieza por ellos, igual que Turnitin resalta por segmentos), hallazgos con número de línea, ritmo (CV de oraciones y párrafos), conectores iniciales, tríadas, párrafos con cierre interpretativo, puntuación y formato.
3. Completa lo que el script no ve, leyendo el texto entero:
   - Estructura de plantilla: introducción que anuncia, tres desarrollos simétricos, párrafo de "desafíos", conclusión que resume.
   - Cada párrafo con el mismo molde (idea, desarrollo, frase de cierre que interpreta).
   - Afirmaciones genéricas que valen para cualquier tema; ejemplos inventados o vagos; cifras redondas sin fuente.
   - Equilibrio artificial: todo tiene "ventajas y desventajas" y el autor nunca toma partido.
   - Tono uniforme de principio a fin, sin una sola opinión, duda real ni detalle personal.
4. En modo `analizar`, entrega aquí: un resumen corto, las zonas calientes, los 10 hallazgos más graves con su línea y 5 recomendaciones. Fin.

**Textos largos** (más de ~2500 palabras: monografías, tesis): trabaja sección por sección, empezando por las zonas calientes. Antes, anota los términos técnicos y nombres que deben quedar idénticos en todo el documento, y la voz elegida, para que todas las secciones suenen a la misma persona. Al final, pasa el analizador por el documento completo.

## 3. Reescritura por capas
Trabaja en este orden. Cada capa supone que la anterior está hecha.

**A. Estructura (medio: ajustes; profundo: a fondo)**
- Quita la introducción que anuncia lo que viene ("En este ensayo se abordará...") salvo que el género la exija (en un informe académico sí puede ir; entonces que sea concreta).
- Rompe la simetría: no todos los apartados del mismo largo ni con el mismo número de ideas. Une dos párrafos flojos, parte uno sobrecargado.
- Ordena por argumento, no por plantilla. Si hay un párrafo de "desafíos", conviértelo en problemas concretos integrados donde corresponde, o elimínalo.
- La conclusión no resume todo: cierra con una implicancia, una postura, una limitación o una pregunta abierta concreta.
- Párrafos de largos distintos: alguno de dos líneas, alguno largo.

**B. Contenido**
- Cambia lo genérico por lo específico: nombres, fechas, lugares, cifras, casos. Solo con datos que estén en el texto, que el usuario te dé o que sean hechos verificables y no polémicos.
- **Nunca inventes** experiencias, citas, fuentes, estadísticas ni anécdotas como si fueran reales. Donde haga falta un dato del autor, pon un marcador visible: `[COMPLETAR: un ejemplo de tu curso en el que ...]`.
- Atribuciones vagas ("diversos estudios señalan") → la fuente real si está en el texto o la conoces con certeza; si no, suaviza la afirmación o pon `[FUENTE]`.
- Deja que el autor opine o tome partido donde el género lo permite. Un texto humano elige; uno de IA equilibra.

**C. Oraciones y ritmo** (ver `references/ritmo-y-estructura.md`)
- Varía la longitud de verdad: mezcla oraciones de 4 a 8 palabras con otras de 30 o más. Objetivo: CV de longitud de oración ≥ 0.45 y menos del 60% de oraciones entre 14 y 30 palabras.
- Cambia los arranques: sujeto, complemento, subordinada, cifra, pregunta. Menos del 12% de oraciones que empiezan con conector.
- Rompe las tríadas ("X, Y y Z"): deja dos, deja cuatro, o desarrolla una sola.
- Elimina la coletilla en gerundio que interpreta (", lo que demuestra...", ", consolidando así..."). Si la idea vale, hazla oración aparte con sujeto.
- Paralelismos y contrastes de plantilla ("no solo... sino también", "no se trata de X, sino de Y", "no es X, es Y"): como máximo uno en todo el texto.
- Algún recurso humano con moderación y según el género: un paréntesis, una pregunta real, una aclaración, una concesión ("aunque", "eso sí").

**D. Léxico**
- Sustituye o elimina lo marcado en `references/patrones-*.md`. Prefiere la palabra simple y precisa: "usar" antes que "utilizar", "ayudar a" antes que "potenciar", "mejorar en 12%" antes que "optimizar significativamente".
- No cambies un cliché por un sinónimo raro: eso baja la calidad y es justo lo que buscan los detectores de parafraseo.
- Conserva intactos los términos técnicos, nombres propios, citas textuales y referencias.

**E. Formato y tipografía**
- Rayas (—): en español úsalas solo para incisos donde un hablante las usaría; casi siempre van mejor una coma, un paréntesis o dos puntos. En inglés, máximo una o dos por texto.
- Fuera negritas decorativas, emojis, títulos en cada párrafo y listas con "**Término:** explicación" en textos que deben ser prosa.
- Títulos: en español, solo mayúscula inicial (no "La Importancia De La IA").
- Quita residuos de chat ("¡Claro!", "Espero que te sea útil", "A continuación te presento").
- Si el texto tiene caracteres invisibles o letras cirílicas mezcladas (el script avisa), quítalos.

**F. Voz**
- Si hay perfil de voz o muestras, aplícalo (`references/voz.md`): largo típico de oración, conectores que usa, grado de formalidad, persona gramatical, muletillas propias, cómo abre y cierra.
- Un texto académico sigue siendo académico: la voz se nota en las decisiones, los ejemplos y el ritmo, no en meter coloquialismos.

**G. Autovigilancia: no metas tus propias señales**
Quien reescribe también es un modelo, y tiene sus muletillas. Al reescribir, evita en particular:
- Rayas (—) para incisos: Claude es de los pocos modelos que todavía las usa más que los humanos. En la versión final, cero o casi cero, salvo que el original o el autor las usen.
- Contrastes "No es X, es Y" / "no se trata de X, sino de Y", también cuando parecen elegantes.
- Tríadas de adjetivos o de ejemplos; terminar párrafos con una frase redonda tipo aforismo.
- Párrafos de cierre que resumen; equilibrar cada afirmación con su "aunque".
- Palabras comodín de los modelos recientes ("silencioso/silenciosamente", "discreto", "matiz", "capa", "fiable/dependable"). Ver `references/patrones-es.md` §16.
- Si la reescritura sale del analizador con hallazgos nuevos que no estaban en el original, son tuyos: corrígelos.

## 4. Verificación
1. Guarda la versión nueva y compara: `python <skill>/scripts/analizar.py original.txt --comparar nuevo.txt`. El informe termina con un **VEREDICTO** y, en textos de 400 palabras o más, con los **segmentos de ~250 palabras**. Turnitin puntúa por tramos, así que un solo tramo caliente (marcado `XX`) puede subir el resultado aunque el resto esté bien.
2. Criterios mínimos (modo `medio` o más): índice < 25, cero hallazgos de peso 3, CV de oraciones ≥ 0.45, conectores iniciales < 12%, tríadas ≤ 2 por 1000 palabras, párrafos con cierre interpretativo ≤ 25%, ninguna zona caliente con puntaje > 15 y **todos los segmentos limpios** (el veredicto dice "sin señales pendientes"). Si queda un segmento caliente, reescribe solo ese tramo y vuelve a medir. Repite como máximo 3 rondas; si no baja, el problema es de contenido: propón `entrevista` para esa parte. Si no se cumplen, vuelve a la capa que corresponda. No persigas el 0: un texto humano también tiene algún "sin embargo".
3. Relee entero como **lector escéptico** (un docente que sospecha), no como autor:
   - ¿Hay alguna frase que podría estar en cualquier trabajo sobre el tema? Cámbiala o pide un dato.
   - ¿La introducción y la conclusión, que son lo primero que se mira, suenan a la misma persona que el desarrollo?
   - ¿Hay algo que el autor no sabría explicar si se lo preguntan? Simplifícalo o márcalo.
   - ¿Dice lo mismo que el original? ¿Se perdió algún dato, cita o matiz?
   - ¿Caíste en un patrón nuevo? (todas las oraciones cortas, preguntas retóricas en cada párrafo, "Y" al inicio de muchas oraciones, coloquialismos forzados). Eso también delata.
   - ¿Suena a la misma persona de principio a fin?
4. Revisa que la longitud esté en ±15% del original salvo que el usuario pida otra cosa (los trabajos suelen tener un mínimo de palabras).

## 5. Entrega
1. El texto final completo, listo para copiar. Si el original era un archivo, entrégalo en el mismo formato: para `.docx`, usa la skill de Word si está disponible y cambia solo el texto de los párrafos, conservando estilos, títulos, tablas, notas al pie y la bibliografía; si no se puede, entrega el texto y avisa qué hay que pegar dónde.
2. Un resumen breve: índice y % de segmentos limpios antes → después, y las 4 o 5 transformaciones principales.
3. Los marcadores `[COMPLETAR: ...]` y `[FUENTE]` que quedaron, en lista, explicando qué poner en cada uno. Insiste en que rellenarlos con contenido propio es lo que más humaniza y lo que más protege al autor.
4. Si el texto se va a pasar por un detector: recomienda probarlo antes en dos detectores gratuitos (ver `references/validacion.md`) y volver con las frases resaltadas usando `registrar`.
5. Si es un trabajo para un curso: 3 o 4 ideas del texto que el autor debería poder explicar con sus palabras si se lo preguntan, y una recomendación de guardar borradores o el historial de versiones.

## Reglas
- Nunca uses trucos de evasión: homoglifos (letras cirílicas que parecen latinas), caracteres invisibles, texto blanco, espacios raros, errores ortográficos a propósito, ni traducción de ida y vuelta. Los detectores actuales los marcan como manipulación y quedan peor que un texto con IA.
- Nunca inventes datos, fuentes, citas ni experiencias. Usa marcadores.
- No prometas un porcentaje en Turnitin u otra herramienta. Ningún método lo garantiza, cada detector da resultados distintos y cambian sus modelos. Puedes decir qué señales se redujeron.
- Si el texto fue escrito por una persona y lo marcaron como IA (falso positivo), dilo: aplica el modo `ligero` y explica qué rasgos pudieron disparar el detector.
- Respeta el formato de citas del original (APA, IEEE...) y no toques las referencias bibliográficas.
- Responde en el idioma del usuario; el texto final va en el idioma del original salvo que se pida traducir.
