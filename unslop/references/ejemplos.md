# Ejemplos antes / después

Para calibrar el nivel de cada modo. Los datos personales de los "después" son ejemplos de lo que aportaría el autor; en un caso real, si no los da, van como `[COMPLETAR: ...]`.

---

## 1. Ensayo académico (modo profundo)

**Antes** (índice 76 en `analizar.py`):
> En el mundo actual, la inteligencia artificial juega un papel fundamental en la transformación de la educación. Cabe destacar que esta tecnología no solo optimiza los procesos de enseñanza, sino que también potencia el aprendizaje personalizado de los estudiantes. Sin lugar a dudas, estamos ante un antes y un después en el ámbito educativo.
>
> En este sentido, es importante señalar que las herramientas basadas en IA permiten a los docentes ahorrar tiempo, mejorar la evaluación y fomentar la participación. [...]
>
> En conclusión, la inteligencia artificial representa una oportunidad transformadora para la educación. [...] El futuro de la educación es prometedor, y la IA seguirá evolucionando para ofrecer nuevas posibilidades.

**Después** (índice 0):
> Hace tres semestres, en el curso de Programación I, el docente empezó a usar un corrector automático para los laboratorios. Antes esperábamos una semana por la nota; ahora el sistema devuelve los errores en minutos. Esa es, para mí, la diferencia más concreta que trae la inteligencia artificial a la educación: el tiempo entre equivocarse y enterarse se vuelve casi nulo.
>
> [...] ¿Mejora eso las notas? Hay evidencia, pero menos de la que prometen las empresas. El metaanálisis de Ma et al. (2014) sobre sistemas de tutoría inteligente encontró un efecto moderado frente a la clase tradicional, y casi nulo frente a la tutoría humana uno a uno. O sea: ayudan, sobre todo donde no hay un profesor disponible.
>
> [...] Mi conclusión es más modesta que la de los folletos. La IA ya acorta la retroalimentación y libera horas del docente. No reemplaza al profesor, y si la universidad no resuelve el acceso, va a ensanchar la brecha que dice cerrar.

Qué cambió:
- Apertura: de "En el mundo actual" a un caso concreto del autor.
- Las afirmaciones infladas ("antes y un después", "papel fundamental") se reemplazan por un efecto medible (minutos vs. una semana).
- "Diversos estudios señalan" → una fuente real con su matiz (y su límite).
- El párrafo de "desafíos" se volvió dos problemas concretos y locales (datos, conectividad en provincia).
- La conclusión toma postura y no repite.
- Ritmo: CV 0.29 → 0.55; 0% → 22% de oraciones cortas; conectores iniciales 36% → 0%.
- Los textos completos están en `pruebas/` del repositorio.

---

## 2. Introducción de informe de laboratorio (modo medio)

**Antes:**
> El presente informe tiene como objetivo principal analizar el comportamiento de los circuitos RC, abordando de manera integral sus características fundamentales. Asimismo, se busca comprender la importancia de la constante de tiempo en diversos contextos prácticos, lo que permitirá consolidar los conocimientos adquiridos en clase.

**Después:**
> En este laboratorio medimos la carga y descarga de un circuito RC con R = 10 kΩ y C = 100 µF para comprobar si la constante de tiempo experimental coincide con la teórica (τ = RC = 1 s). Usamos el osciloscopio del laboratorio 3 y repetimos cada medición cinco veces. La diferencia que encontramos, de casi 8%, se explica sobre todo por la tolerancia del capacitor.

Qué cambió: objetivo concreto en vez de "analizar de manera integral"; datos reales del montaje (`[COMPLETAR]` si el usuario no los dio); fuera "asimismo", "diversos contextos", la coletilla "lo que permitirá consolidar". Se mantiene el registro formal y la primera persona del plural, normal en informes de laboratorio.

---

## 3. Post de LinkedIn (modo medio)

**Antes:**
> 🚀 ¡Emocionado de compartir que he completado mi certificación en AWS! 🎉
>
> Este viaje no ha sido fácil, pero me ha enseñado que la constancia es la clave del éxito. 💡 No se trata solo de aprobar un examen, sino de crecer profesionalmente.
>
> ✅ Aprendí sobre computación en la nube
> ✅ Desarrollé habilidades de resolución de problemas
> ✅ Fortalecí mi pensamiento crítico
>
> ¿Tú también estás aprendiendo cloud? ¡Te leo en los comentarios! 👇

**Después:**
> Aprobé el AWS Cloud Practitioner. Me tomó dos intentos: en el primero subestimé la parte de facturación y me quedé a 30 puntos.
>
> Lo que más me sirvió fue montar algo real en la capa gratuita, una API pequeña con Lambda y DynamoDB para el proyecto del curso de Base de Datos, en vez de solo ver videos. Ahí entendí de verdad para qué sirve cada servicio.
>
> Siguiente: Solutions Architect Associate, para antes de junio.

Qué cambió: fuera emojis, "viaje", "la clave del éxito", el "No se trata solo de... sino de", la lista de tres con ✅ y la pregunta-cebo. Entra un detalle que solo el autor sabe (dos intentos, qué falló, qué construyó).

---

## 4. Correo a un docente (modo ligero)

**Antes:**
> Estimado profesor, espero que este mensaje lo encuentre bien. Me dirijo a usted con el fin de solicitar, de la manera más atenta, una prórroga para la entrega del trabajo final. Cabe mencionar que he tenido diversos inconvenientes de salud que han afectado significativamente mi rendimiento. Agradezco de antemano su comprensión y quedo atento a cualquier consulta. Sin otro particular, me despido cordialmente.

**Después:**
> Buenas tardes, profesor:
>
> Le escribo para pedirle una prórroga de tres días para el trabajo final de Estructuras de Datos. Estuve con descanso médico del 18 al 22 (le adjunto el certificado) y no llegué a terminar las pruebas del árbol AVL. Podría entregarlo el lunes 7 antes de las 23:59.
>
> Gracias,
> [Nombre]

Qué cambió: el pedido va primero y es concreto (cuántos días, qué falta, cuándo entrega); se reemplaza "diversos inconvenientes" por el hecho y la prueba; una sola fórmula de cierre.

---

## 5. English paragraph (medium mode)

**Before:**
> In today's fast-paced digital landscape, cybersecurity plays a pivotal role in safeguarding organizations. Moreover, it's important to note that threats are constantly evolving, underscoring the need for robust, comprehensive, and proactive strategies. Ultimately, investing in cybersecurity is not just a technical decision—it's a business imperative.

**After:**
> Most breaches still start with a password. In Verizon's annual breach reports, stolen credentials keep showing up as one of the top ways attackers get in, year after year. That makes multi-factor authentication the cheapest fix most companies haven't fully rolled out, and a better place to spend the first dollar than another monitoring dashboard.

What changed: "fast-paced digital landscape", "pivotal role", "it's important to note", the triad and the "not just X—it's Y" all go; a concrete claim with a named source and a recommendation replace them. *(Check the current report's exact figures before citing.)*
