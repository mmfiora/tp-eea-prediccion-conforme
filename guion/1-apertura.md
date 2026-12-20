# Apertura

*3 diapositivas · 375 palabras · unos 3 minutos hablados a 130 palabras por minuto.*

Esto es lo que se dice encima de cada diapositiva. No hace falta leerlo literal: es el punteo de lo que tiene que quedar dicho, en orden.

### 2. El problema  ·  ~1 min

Arrancamos con el problema concreto, que no es abstracto: viene de un proyecto real de
búsqueda de péptidos antimicrobianos.

Tenés un modelo que te dice "este péptido es activo contra E. coli con probabilidad 0,87". Y
con eso tenés que decidir si lo mandás a sintetizar, que cuesta tiempo y plata.

La pregunta que nos hicimos es la más básica de todas: ¿qué significa ese 0,87? Uno esperaría
que si el modelo dice 0,87 mil veces, acierte unas 870. Y resulta que casi nunca es así. Ese
número sale de un modelo ajustado a datos, no de ninguna garantía.

Todo el trabajo sale de esa pregunta.

### 3. No compiten: contestan preguntas distintas  ·  ~1,5 min

El tema que elegimos de la lista de la cátedra es la comparación entre el enfoque GLM y la
predicción conforme.

Lo primero que hay que aclarar es a qué nivel se compara. No comparamos dos modelos:
comparamos dos marcos, y los dos contestan la misma pregunta —de dónde sale la
incertidumbre— de maneras opuestas.

El GLM te da una garantía que depende de que el modelo esté bien especificado. A cambio te da
mucho: errores estándar, intervalos de confianza, test sobre los coeficientes. Supuestos
fuertes, conclusiones fuertes.

La predicción conforme casi no pide nada: un solo supuesto, la intercambiabilidad. A cambio
te da una sola cosa, pero te la da con muestra finita y sin suponer ninguna distribución.
Supuestos débiles, conclusiones débiles.

La conclusión del trabajo es que no compiten. El GLM contesta "qué maneja la actividad"; el
conforme contesta "cuánta confianza le tengo a este péptido".

### 4. La hipótesis, en tres preguntas  ·  ~1 min

La hipótesis del trabajo es la promesa del método, y la desarmamos en tres preguntas que son
las tres partes de los resultados.

La primera es la obvia: ¿se cumple ese promedio? La respuesta va a ser que sí, y clavado,
cuando el supuesto se cumple.

La segunda es más fina: ese 90% es un promedio sobre todo. ¿Se cumple también adentro de cada
clase, o hay una clase que se está llevando puesta a la otra?

Y la tercera es la que importa en la práctica: uno no sintetiza todos los candidatos,
sintetiza los diez o veinte mejores. ¿La garantía vale ahí?

Spoiler: la primera da que sí, la segunda da que no, y la tercera da que a veces.
