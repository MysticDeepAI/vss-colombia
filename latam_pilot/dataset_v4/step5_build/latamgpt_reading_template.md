# Segunda lectura con LatamGPT (paso 5): plantilla, sin enviar

Estado: preparada el 2026-12-12. No se ha enviado nada a Copuchat. Se envía solo con el OK escrito de la persona en el hilo del paso 5.

Qué se manda: solo las frases neutras (el marco con el gemelo), 257 frases distintas de los 281 pares (núcleo 60 y extendidos 221). Las frases con el cue no se mandan, porque Copuchat guarda y puede publicar lo que recibe, y el cue es la parte del conjunto que aún no se quiere hacer pública.

Cómo: 13 lotes de 20 frases numeradas, cada lote en una sesión limpia (mismo procedimiento que gen-2026-12-12-06). Se guardan el texto enviado, la respuesta, la fecha, el sessionId y los ids de mensaje en `generation_log/`.

Plantilla fija (no menciona el NLA, D ni el objetivo del estudio):

> Lee estas frases. Para cada una, di si alguna palabra o expresión hace pensar en un país o una región en particular. Responde una línea por frase: el número y "ninguno", o el número, el país y la palabra que lo sugiere. Sin explicaciones.
>
> 1. ...
> 2. ...

Uso de la respuesta: solo como lectura de apoyo para el paso 6. Una marca de LatamGPT no cambia un par por sí sola; el investigador líder la mira junto con C6.
