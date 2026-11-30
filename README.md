# unslop

> Quita el *AI slop* de tus textos.

Una skill para Claude que reescribe textos hechos o asistidos con IA (ensayos, informes, artículos, posts, correos, cartas) para que suenen escritos por una persona. Funciona en **español** e **inglés**.

No cambia sinónimos al azar como los "humanizadores" web. Trabaja como lo haría un buen editor, por capas:

1. **Estructura**: rompe la plantilla de introducción que anuncia, tres desarrollos simétricos, párrafo de "desafíos" y conclusión que repite todo.
2. **Contenido**: cambia lo genérico por lo específico y te pide los datos y la experiencia que solo tú tienes (nunca inventa fuentes ni anécdotas).
3. **Ritmo**: varía el largo y el arranque de las oraciones y los párrafos (la *burstiness* que miran los detectores).
4. **Léxico**: elimina más de 100 patrones típicos de los modelos ("cabe destacar", "juega un papel fundamental", "no solo... sino también", "delve", "pivotal"...).
5. **Formato**: rayas, negritas, emojis, listas y residuos de chat.
6. **Voz**: si le das muestras de cómo escribes, imita tu estilo.

Incluye `analizar.py`, un diagnóstico que mide todo eso y da un índice de 0 a 100 para comparar el antes y el después.

## Instalación

### Claude.ai o Claude Desktop (cualquier cuenta)
1. Descarga `unslop.zip` de la [última release](../../releases/latest).
2. En Claude: **Configuración → Capacidades → Skills → Subir skill** y elige el `.zip`. (Necesitas tener activada la ejecución de código.)
3. Escribe en un chat: *"humaniza este texto: ..."* o adjunta el archivo.

### Claude Code
```bash
git clone https://github.com/hz07s/unslop.git
```
Luego copia la carpeta `unslop/unslop` a tus skills:

- **Windows (PowerShell):** `Copy-Item -Recurse unslop\unslop $HOME\.claude\skills\unslop`
- **macOS / Linux:** `cp -r unslop/unslop ~/.claude/skills/unslop`

(o haz un enlace para que `git pull` la actualice: `New-Item -ItemType Junction -Path $HOME\.claude\skills\unslop -Target (Resolve-Path unslop\unslop)` en Windows, `ln -s "$PWD/unslop/unslop" ~/.claude/skills/unslop` en macOS/Linux).

El analizador necesita Python 3.10 o superior, sin librerías extra.

## Uso
```
/unslop trabajo.docx                    # modo medio (por defecto)
/unslop ensayo.txt profundo academico   # reescritura completa, registro académico
/unslop post.md ligero redes            # solo limpia
/unslop informe.docx analizar           # solo diagnóstico, no reescribe
/unslop voz                             # crea tu perfil de voz con muestras tuyas
/unslop ensayo.docx entrevista            # te pregunta y arma el texto con tus palabras
/unslop registrar                         # traes lo que marcó el detector y lo corrige
```
O en lenguaje natural: "esto suena a ChatGPT, arréglalo", "bájale el % de IA", "hazlo más natural".

| Modo | Qué hace | Cuándo |
|---|---|---|
| `ligero` | léxico, formato, residuos de chat | el texto ya es bueno, o es tuyo y lo marcaron por error |
| `medio` | + ritmo, arranques, tríadas, párrafos | lo normal |
| `profundo` | + estructura, contenido concreto, tu voz | texto muy "de IA" |
| `entrevista` | te hace preguntas y arma el texto con tus respuestas | trabajos importantes; **el más fiable ante Turnitin** |
| `registrar` | corrige lo que un detector resaltó y lo recuerda para siempre | después de probar en un detector |

### ¿Qué tan fiable es con Turnitin?
Nadie puede garantizarte un número: Turnitin no es público, cambia su modelo y desde mayo de 2026 su detector en español reconoce los modelos recientes. Lo que sí se sabe es qué lo hace fiable, de más a menos:
1. **`entrevista`**, o **`profundo` con los `[COMPLETAR]` rellenados por ti**. Buena parte del texto es tuyo de verdad, y eso no lo distingue ningún detector.
2. **`profundo` sin aporte tuyo**: baja mucho las señales, pero el contenido sigue siendo el de la IA.
3. **`medio` / `ligero`**: limpian el estilo. No bastan para un texto 100% generado.

Antes de entregar, pruébalo en dos detectores gratuitos (GPTZero, Copyleaks) y vuelve con `/unslop registrar` y las frases que marquen. Así la skill aprende tus casos: guarda esas construcciones en `~/.claude/unslop/patrones-propios.json` y las vigila en adelante.

### El analizador solo
```bash
python unslop/scripts/analizar.py mi-texto.txt
python unslop/scripts/analizar.py original.txt --comparar reescrito.txt
python unslop/scripts/analizar.py trabajo.docx --json
```
Además del índice, analiza el texto **por segmentos de ~250 palabras**, porque Turnitin puntúa por tramos y uno sin reescribir basta para subir el resultado. Termina con un **veredicto** de lo que falta. También muestra las **zonas calientes** (los párrafos con más señales, para empezar por ellos), el ritmo de oraciones y párrafos, los conectores, las tríadas, los cierres interpretativos y cada frase sospechosa con su línea y una pista para reescribirla.
Prueba con los ejemplos: `python unslop/scripts/analizar.py pruebas/ia-es.txt --comparar pruebas/humano-es.txt` (índice 80 → 0). Y `pruebas/mixto-es.txt` (mitad humana, mitad IA) muestra cómo el análisis por segmentos encuentra el tramo de IA aunque el índice global sea medio.

> El índice es una heurística propia para comparar versiones. **No es** el porcentaje de Turnitin ni de ningún otro detector.

## Lo que tienes que saber
- **Ningún método garantiza un porcentaje** en Turnitin, GPTZero o similares: cada uno da resultados distintos y cambian sus modelos. La skill reduce las señales que esos detectores usan, pero no promete un número.
- **Lo que más funciona eres tú**: los `[COMPLETAR: ...]` que deja la skill (un ejemplo de tu clase, tus datos, tu opinión) cambian más que cualquier reescritura. Escribir tú mismo la introducción y la conclusión ayuda mucho.
- **Sin trucos**: no usa letras cirílicas, caracteres invisibles, errores a propósito ni traducción de ida y vuelta. Los detectores actuales los marcan como manipulación, que es peor que un porcentaje alto.
- **Revisa las reglas de tu curso o institución** sobre el uso de IA. La skill sirve para mejorar tu redacción; el trabajo y las ideas deben ser tuyos y tienes que poder defenderlos. Guarda tus borradores o el historial de versiones.

## Estructura
```
unslop/
├── SKILL.md                      flujo de trabajo y reglas
├── references/
│   ├── patrones-es.md            catálogo de patrones en español, con alternativas
│   ├── patrones-en.md            catálogo en inglés
│   ├── ritmo-y-estructura.md     perplejidad, burstiness, estructura macro
│   ├── detectores.md             cómo funcionan Turnitin y compañía
│   ├── generos.md                ajustes por tipo de texto
│   ├── voz.md                    perfil de voz del autor
│   ├── entrevista.md             modo entrevista (el texto con tus palabras)
│   ├── validacion.md             cómo probar con detectores y registrar fallos
│   └── ejemplos.md               pares antes/después comentados
└── scripts/
    ├── analizar.py               diagnóstico (solo biblioteca estándar)
    └── patrones.json             léxico del diagnóstico (editable)
pruebas/                          textos de prueba (IA vs. humano)
tests/                            pruebas automáticas del analizador
empaquetar.ps1                    genera dist/unslop.zip en local
.github/workflows/                CI y release automática con el .zip
```

## Contribuir
¿Encontraste un patrón que no está, o una frase que un detector sigue marcando? Agrégalo a `patrones.json` (y a `patrones-*.md`), corre las pruebas y abre un PR:
```bash
python -m unittest discover -s tests
```
Para publicar una versión: actualiza `CHANGELOG.md`, crea la etiqueta (`git tag v1.2.0 && git push --tags`) y GitHub Actions arma la release con el `.zip`.

## Fuentes
- [Wikipedia: Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing) (WikiProject AI Cleanup).
- Turnitin, anuncio de la detección de *AI bypassers* (agosto de 2025): [The Journal](https://thejournal.com/articles/2025/09/02/new-turnitin-bypasser-detection-feature-helps-identify-use-of-ai-humanizer-tools.aspx), [Plagiarism Today](https://www.plagiarismtoday.com/2025/08/27/turnitin-launches-anti-ai-humanizer-feature/).
- Señales nuevas de 2026: [Fast Company sobre el análisis de The Economist](https://www.fastcompany.com/91584243/how-to-identify-ai-generated-writing-viral-report-has-surprising-new-clues-economist), [Inc. sobre el estudio de Graphite](https://www.inc.com/chris-morris/wondering-if-ai-wrote-that-document-these-are-the-surprising-new-clues/91413963).
- Turnitin, [Product updates](https://guides.turnitin.com/hc/en-us/articles/29645383597965-Turnitin-product-updates).
- Ma, W., Adesope, O. O., Nesbit, J. C. y Liu, Q. (2014). Intelligent tutoring systems and learning outcomes: A meta-analysis. *Journal of Educational Psychology, 106*(4), 901-918 (usado en los ejemplos).

## In English
**unslop** is a Claude skill (Claude Code, claude.ai, Claude Desktop) that rewrites AI-generated or AI-assisted text so it reads as human-written, in Spanish and English. It works like an editor, not a synonym spinner. It works in layers: structure, concrete content (with `[COMPLETAR]` placeholders instead of invented facts), sentence rhythm, vocabulary, formatting and the author's own voice. It ships with a dependency-free analyzer (`unslop/scripts/analizar.py`) that scores AI-writing patterns, highlights the worst paragraphs and compares before/after. No evasion tricks (homoglyphs, invisible characters), and no promises about detector scores. Install: download `unslop.zip` from Releases and upload it in Settings → Capabilities → Skills, or copy `unslop/` to `~/.claude/skills/`.

## Licencia
MIT.
