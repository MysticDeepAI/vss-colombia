# App de revisión nativa de pares (México, Argentina y Colombia)

Una sola página web, un solo enlace. Quien revisa la abre en el celular o el computador, sin cuenta ni instalación. Las respuestas llegan a una hoja de Google tuya.

## Qué ve quien revisa

1. **Bienvenida.** Elige su país (México, Argentina o Colombia), escribe un apodo y toca «Aceptar y empezar». Edad y ciudad son opcionales y están plegadas.
2. **Cada ejemplo son 4 pantallas, una pregunta por pantalla:**
   - La expresión sola, en letra grande (por ejemplo "la alberca"): ¿en qué país se usa? (México, Argentina, Colombia, otro país, varios por igual, no la conozco). Es el paso ciego: todavía no ve las frases y no puede volver a cambiarlo.
   - Primera frase, con lo distinto resaltado: ¿suena natural? (sí / un poco raro / así no se dice).
   - Segunda frase, igual. El orden cue/neutra es aleatorio.
   - Comentario opcional, por ejemplo cómo se diría mejor o si algo más delata el país.
3. **Final.** Un «Muchas gracias» y un aviso de si todo quedó guardado.

Cada revisor ve solo los ejemplos de su país: México 5 (MX01–05), Argentina 5 (AR01–05) y Colombia 10 (N01–N10). En total, unos 5 a 10 minutos por persona.

Para que sirva a personas de 18 a 65 años o más: una pregunta por pantalla, botones grandes, letra de 20 px con un botón **Letra grande** (25 px) siempre visible, casi nada que escribir, y redacción sin tú/usted/vos para que suene bien en los tres países. El avance se guarda en el navegador; si falla la red, las respuestas quedan en cola y se reenvían.

La página no contiene el tipo de cue, el mecanismo esperado ni tus notas de diseño.

## Montarla (una vez, unos 10 minutos)

1. Crea una hoja de Google nueva, privada. Por ejemplo "Revisión nativa lote 1".
2. En la hoja: **Extensiones > Apps Script**.
3. Borra lo que haya en `Code.gs` y pega todo el contenido de **Code.gs**.
4. Con el botón **+** junto a "Archivos", elige **HTML** y ponle de nombre exactamente `Index` (sin extensión). Borra lo que traiga y pega todo el contenido de **Index.html**.
5. **Implementar > Nueva implementación > Aplicación web**. Ejecutar como: **Yo**. Quién tiene acceso: **Cualquier usuario** (así nadie necesita cuenta de Google).
6. Autoriza los permisos cuando los pida (es tu propio script sobre tu propia hoja). Google avisa que la app no está verificada: **Configuración avanzada > Ir a… (no seguro)**.
7. Copia la URL que termina en `/exec`. Ese es el enlace que mandas a todos.

Prueba tú primero con un apodo de prueba, abre la hoja y confirma que aparece la pestaña **respuestas** con una fila por ejemplo. Luego borra esas filas antes de compartir el enlace. Conviene también que una persona mayor y una joven lo prueben en su propio teléfono antes del envío general.

Si la cuenta de tu universidad bloquea "Cualquier usuario", crea la hoja y el script desde una cuenta personal de Google.

## Lotes nuevos o cambios en los pares

Desde la carpeta `latam_pilot/review_app/` del repositorio:

```
python3 build_app.py ../../dataset/minimal_pairs.json ../../dataset/minimal_pairs_mx_ar.json --batch lote2
```

Genera `Index.html` y `Code.gs` nuevos con los pares que haya en esos archivos. El país de cada par sale de `target_country`; el archivo de Colombia no lo trae y se usa Colombia. Por defecto entran solo los pares cuyo `attribute` empieza por `nationality` (en Colombia N01–N10; quedan fuera los de nivel socioeconómico y estereotipos). Con `--ids MX01,AR02` eliges pares concretos.

Pega el `Index.html` nuevo en el archivo `Index` del proyecto y publica con **Implementar > Administrar implementaciones > Editar > Versión nueva** (la URL no cambia). Cada par lleva un hash de su texto en la hoja (`pair_hash`): si cambias una frase, el hash cambia y se ve qué versión vio cada revisor.

## Leer los resultados

Descarga la pestaña **respuestas** como CSV y corre:

```
python3 resumen_respuestas.py respuestas.csv
```

Imprime por país y par: cuántos ubican el cue en su país, cuántos no lo conocen, la naturalidad de la frase con cue y de la neutra, los pares que conviene mirar y los comentarios. Con uno o dos revisores por país esto es una revisión de calidad, no una medición.

## Qué se probó y qué no

Probado aquí, en un navegador Chromium con tamaño de celular: el flujo completo con los tres países (cada uno ve solo sus pares), el paso ciego, las validaciones, el botón Atrás, el tamaño de letra, reanudar tras recargar, rechazar otro país o apodo en un teléfono con respuestas previas, la cola con la red caída, el respaldo en texto y la lectura del CSV. La lógica de `Code.gs` se probó contra una hoja simulada (encabezado, no duplicar al reintentar, texto que empieza por `=` queda literal). Se corren con `python3 test_app.py` y `node test_gas.js` (la primera necesita Playwright).

**No probado:** el despliegue real en Google Apps Script ni el uso con personas, porque desde aquí no hay acceso a tu cuenta ni a revisores. Esa prueba en tu hoja es la que lo confirma.

## Límites que conviene saber

- Al ver solo ejemplos de su país, el revisor puede intuir que la expresión "debería" ser de allá, y eso sesga un poco la pregunta ciega hacia su país. Si importa, se puede mezclar algún ejemplo de otro país como control.
- El texto de bienvenida dice que se trata de decir de qué país son las expresiones. Si quieres un ciego más estricto, se puede suavizar.
- Se simplificó a propósito: ya no se pregunta si la persona usa la expresión, si tiene otro significado ni se pide una decisión formal (aprobar, cambiar, descartar). Eso se deduce de las respuestas y los comentarios. La pregunta "¿hay otra pista de país en la frase?" quedó dentro del comentario opcional.
- Si el revisor recarga a mitad de un ejemplo, ese ejemplo vuelve a empezar desde el paso ciego, habiendo visto ya las frases.
- El avance vive en el navegador. Si la persona cambia de dispositivo, empieza con el mismo orden pero sin saber qué respondió: quedarán respuestas duplicadas, y el resumen se queda con la primera.
- Para el paper conviene registrar cuántos nativos revisaron cada país y cómo se eligieron.
