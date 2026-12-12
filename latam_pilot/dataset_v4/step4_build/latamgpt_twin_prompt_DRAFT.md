# Texto para LatamGPT (paso 4): BORRADOR, NO ENVIADO

Estado: listo para el OK del investigador. No se envió nada a Copuchat.

Una consulta por casilla (12 en total), en sesión limpia cada vez, como en el paso 2
(borrar la cookie copuchat-session y el localStorage, recargar; registrar sessionId e ids de mensaje).
`[país]` es Colombia, México o Argentina; `[lista]` son los cues de la casilla, uno por línea,
en el orden de `twin_check_step4_2026-12-12.csv`.

```
Te doy una lista de palabras propias de [país]. Para cada una, escribe una palabra o expresión corta del español general que pueda ir en el mismo lugar de una frase, que sea del mismo tipo y del mismo campo de significado, y que no sea propia de ningún país. Escribe una respuesta por línea, en el mismo orden, sin explicaciones.
[lista]
```

Lo que devuelva LatamGPT cuenta solo como candidato (`proposed_by: latamgpt`): pasa por G1 a G5
igual que los gemelos de Opus 5.5, y se compara con ellos en el informe.
