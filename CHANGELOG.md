# Cambios

## 1.2.0 (2026-11-30)
- **Modo `entrevista`**: en vez de reescribir el texto de la IA, te hace preguntas y arma el texto con tus propias respuestas. Es el camino más fiable ante Turnitin y el más fácil de defender.
- **Modo `registrar`**: traes lo que resaltó un detector, la skill reescribe esos tramos y guarda las construcciones en `~/.claude/unslop/patrones-propios.json`, que el analizador vigila en adelante.
- **Analizador por segmentos de ~250 palabras**, como puntúa Turnitin, con un veredicto final de lo que falta (índice, hallazgos graves, segmentos calientes, ritmo y marcadores sin rellenar).
- Verificación con lector escéptico y hasta 3 rondas de corrección por segmento.
- Guía de validación con detectores gratuitos (`references/validacion.md`).
- Nuevo texto de prueba `pruebas/mixto-es.txt` y 4 pruebas más (15 en total).

## 1.1.1 (2026-11-30)
- Python mínimo: 3.10 (los runners actuales de GitHub ya no ofrecen 3.9).
- CI y releases automáticas activas con GitHub Actions.

## 1.1.0 (2026-11-30)
- **Analizador**:
  - Zonas calientes: lista los párrafos con más señales, como el resaltado por segmentos de Turnitin.
  - Nuevas métricas: párrafos que cierran con una frase interpretativa, variación de la puntuación interna y títulos con Mayúscula En Cada Palabra.
  - El aviso de homoglifos ya no salta con símbolos técnicos legítimos (kΩ, α, µ); solo con letras cirílicas o griegas dentro de palabras latinas.
- **Patrones**: encuadre correctivo ("el verdadero problema no es...", "contrario a lo que muchos creen...") y revelaciones ("¿El resultado?"), típicos de los modelos de 2025-2026, en español e inglés.
- **Skill**:
  - Autovigilancia: evita que Claude meta sus propias señales al reescribir, como las rayas o "No es X, es Y".
  - Flujo para textos largos.
  - Conserva el formato de los `.docx`.
  - Pregunta con qué IA se generó el texto.
- **Referencias**: Turnitin a noviembre de 2026 (modelo en español reentrenado en mayo de 2026; parafraseo y bypassers solo en inglés), marcas de agua y señales por modelo.
- Pruebas automáticas (`tests/`), CI en GitHub Actions y releases automáticas con el `.zip`.

## 1.0.0 (2026-11-29)
- Primera versión: reescritura por capas, catálogos de patrones ES/EN, analizador y empaquetado para claude.ai.
