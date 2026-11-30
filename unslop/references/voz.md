# Perfil de voz del autor

La forma más fiable de que un texto suene a una persona es que suene a **esa** persona. Con 2 o 3 muestras de escritura propia (300+ palabras en total, escritas sin IA: trabajos viejos, correos, mensajes largos, posts) se puede extraer un perfil y aplicarlo.

## 1. Qué extraer de las muestras
Analiza y anota, con ejemplos textuales cortos:

1. **Largo de oración**: media aproximada y si mezcla muy cortas con muy largas. (Puedes pasar las muestras por `scripts/analizar.py` y usar la media y el CV.)
2. **Persona gramatical**: yo / nosotros / impersonal ("se").
3. **Formalidad**: de 1 (chat) a 5 (académico estricto).
4. **Conectores que sí usa** (y los que nunca usa). Ej.: usa "pero" y "o sea", nunca "asimismo".
5. **Arranques típicos** de párrafo y de oración.
6. **Puntuación**: ¿usa paréntesis?, ¿punto y coma?, ¿rayas?, ¿signos de exclamación?, ¿puntos suspensivos?
7. **Léxico propio**: palabras o expresiones que repite, regionalismos (peruanismos, mexicanismos...), tecnicismos de su área.
8. **Cómo argumenta**: ¿va del ejemplo a la idea o al revés?, ¿opina abiertamente?, ¿usa humor o ironía?
9. **Cómo abre y cierra** textos.
10. **Imperfecciones naturales** que no son errores graves: repeticiones, oraciones que empiezan con "Bueno," en textos informales, etc. Se pueden imitar con mucha moderación; nunca metas faltas de ortografía.

## 2. Formato del archivo `~/.claude/unslop/voz.md`
```markdown
# Perfil de voz: <nombre o alias>
Actualizado: <fecha>  ·  Muestras: <cuántas y de qué tipo>

- Oraciones: media ~<n> palabras, CV ~<x>. <nota>
- Persona: <...>
- Formalidad: <1-5> en trabajos, <1-5> en correos/redes
- Conectores que usa: <...>  ·  Nunca usa: <...>
- Arranques típicos: <...>
- Puntuación: <...>
- Léxico propio: <...>
- Argumentación: <...>
- Aperturas / cierres: <...>
- Frases de muestra (para calibrar): "<...>", "<...>"
```
Crea la carpeta si no existe. Si el usuario comparte la skill, este archivo es personal y no va en el repositorio.

## 3. Cómo aplicarlo
- Úsalo como guía, no como plantilla: el texto final debe sonar al autor escribiendo con más cuidado del habitual, no a una parodia.
- Ajusta el registro al destino: el mismo autor escribe distinto un informe y un correo. Si las muestras son de otro registro, toma el ritmo, los conectores y el léxico, y sube la formalidad lo necesario.
- Sin muestras: pregunta 3 cosas rápidas (¿tuteas o usas usted?, ¿escribes frases largas o cortas?, ¿qué palabra o expresión usas mucho?) o sigue con una voz natural neutra.
