# Validar con detectores y aprender de los resultados

El analizador de la skill mide patrones conocidos; no es un detector entrenado. La única forma de saber cómo le va a un texto es probarlo, y la forma de que la skill mejore es registrar qué sigue fallando.

## 1. Con qué probar
| Herramienta | Notas |
|---|---|
| Turnitin | La referencia, pero solo la tiene la institución. Algunos cursos permiten entregas de borrador; úsalas. |
| GPTZero (versión gratuita) | Clasificador serio; resalta oraciones. Buen proxy. |
| Copyleaks (versión gratuita) | Otro clasificador entrenado, con soporte para español. |
| Scribbr / QuillBot AI detector | Útiles como segunda opinión. |
| ZeroGPT y detectores "gratis ilimitados" | Poco fiables: muchos falsos positivos y negativos. No decidas nada por ellos. |

Reglas para que la prueba sirva:
- Prueba **el texto final**, con al menos 300 palabras de prosa (sin bibliografía ni tablas).
- Usa **dos detectores distintos**. Si discrepan mucho, ninguno es concluyente.
- Mira **qué oraciones resaltan**, no solo el porcentaje. Eso dice qué hay que tocar.
- No pegues trabajos con datos personales o confidenciales en sitios que no conoces.

## 2. Cómo leer el resultado
- **Bajo 20% en Turnitin** se muestra con asterisco (`*%`) porque en ese rango hay muchos falsos positivos; en la práctica es la zona "verde".
- Si un detector marca **tramos concretos**, son casi siempre partes que no se reescribieron a fondo (la introducción y la conclusión son las más frecuentes). Pásalas por `entrevista` o reescríbelas tú.
- Si marca **todo el texto** de forma pareja, el problema es la estructura o el ritmo general: vuelve a `profundo`.
- Si marca un texto que **escribiste tú**, es un falso positivo. Pasa por `ligero` y guarda tus borradores como prueba.

## 3. Registrar lo que sigue fallando
Cuando un detector siga resaltando una frase después de reescribir, la skill la agrega a `~/.claude/unslop/patrones-propios.json`. El analizador lee ese archivo en cada uso, así que esa construcción queda vigilada para siempre:

```json
{
  "es": [
    {"cat": "propio", "re": "\\bde manera (significativa|considerable)\\b", "peso": 2,
     "sug": "Turnitin la resaltó el 2026-12-03 en el ensayo de Ética. Cuantifica o quítala."}
  ],
  "en": []
}
```

- Generaliza un poco la expresión regular (variantes de género, número y tiempo verbal) sin volverla tan amplia que marque frases normales.
- Anota en `sug` cuándo y dónde se marcó.
- Para que la mejora llegue a todos, abre un issue o PR en el repositorio de la skill con la frase y el detector.

Llevar también un registro corto de resultados (texto, modo usado, detector, % antes y después) en `~/.claude/unslop/registro.md` permite ver con el tiempo qué modo funciona mejor para cada tipo de trabajo.
