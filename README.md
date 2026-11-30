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

El analizador necesita Python 3.9 o superior, sin librerías extra.

## Uso
```
/unslop trabajo.docx                    # modo medio (por defecto)
/unslop ensayo.txt profundo academico   # reescritura completa, registro académico
/unslop post.md ligero redes            # solo limpia
/unslop informe.docx analizar           # solo diagnóstico, no reescribe
/unslop voz                             # crea tu perfil de voz con muestras tuyas
```
O en lenguaje natural: "esto suena a ChatGPT, arréglalo", "bájale el % de IA", "hazlo más natural".

| Modo | Qué hace | Cuándo |
|---|---|---|
| `ligero` | léxico, formato, residuos de chat | el texto ya es bueno, o es tuyo y lo marcaron por error |
| `medio` | + ritmo, arranques, tríadas, párrafos | lo normal |
| `profundo` | + estructura, contenido concreto, tu voz | texto muy "de IA"; es el que más funciona |

### El analizador solo
```bash
python unslop/scripts/analizar.py mi-texto.txt
python unslop/scripts/analizar.py original.txt --comparar reescrito.txt
python unslop/scripts/analizar.py trabajo.docx --json
```
Prueba con los ejemplos: `python unslop/scripts/analizar.py pruebas/ia-es.txt --comparar pruebas/humano-es.txt` (índice 76 → 0).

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
│   └── ejemplos.md               pares antes/después comentados
└── scripts/
    ├── analizar.py               diagnóstico (solo biblioteca estándar)
    └── patrones.json             léxico del diagnóstico (editable)
pruebas/                          textos de prueba
empaquetar.ps1                    genera dist/unslop.zip para claude.ai
```

¿Encontraste un patrón que no está? Agrégalo a `patrones.json` (y a `patrones-*.md`) y abre un PR.

## Fuentes
- [Wikipedia: Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing) (WikiProject AI Cleanup).
- Turnitin, anuncio de la detección de *AI bypassers* (agosto de 2025): [The Journal](https://thejournal.com/articles/2025/09/02/new-turnitin-bypasser-detection-feature-helps-identify-use-of-ai-humanizer-tools.aspx), [Plagiarism Today](https://www.plagiarismtoday.com/2025/08/27/turnitin-launches-anti-ai-humanizer-feature/).
- Ma, W., Adesope, O. O., Nesbit, J. C. y Liu, Q. (2014). Intelligent tutoring systems and learning outcomes: A meta-analysis. *Journal of Educational Psychology, 106*(4), 901-918 (usado en los ejemplos).

## Licencia
MIT.
