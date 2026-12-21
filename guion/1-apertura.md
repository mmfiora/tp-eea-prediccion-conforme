# Apertura

*3 diapositivas · 379 palabras · unos 3 minutos hablados a 130 palabras por minuto.*

Esto es lo que se dice encima de cada diapositiva. No hace falta leerlo literal: es el punteo de lo que tiene que quedar dicho, en orden.

### 2. El problema  ·  ~1 min

El problema del que parte el trabajo es concreto: viene de un proyecto de búsqueda de péptidos
antimicrobianos.

Un modelo informa que cierto péptido es activo contra E. coli con probabilidad 0,87. Con ese
número hay que decidir si se manda a sintetizar, lo que implica tiempo y costo.

La pregunta que nos hicimos es la más elemental: qué significa ese 0,87. Uno esperaría que, de
mil casos en los que el modelo dice 0,87, acierte alrededor de 870. En la práctica eso casi
nunca ocurre. Ese número sale de un modelo ajustado a datos, no de una garantía.

De esa pregunta se desprende todo el trabajo.

### 3. No compiten: contestan preguntas distintas  ·  ~1,5 min

El tema que elegimos de la lista de la cátedra es la comparación entre el enfoque GLM y la
predicción conforme.

Conviene aclarar primero a qué nivel se compara. No comparamos dos modelos: comparamos dos
marcos, y ambos responden a la misma cuestión —de dónde sale la incertidumbre— de maneras
opuestas.

El GLM ofrece una garantía que depende de que el modelo esté bien especificado. A cambio
entrega mucho: errores estándar, intervalos de confianza y test sobre los coeficientes.
Supuestos fuertes, conclusiones fuertes.

La predicción conforme exige casi nada: un solo supuesto, la intercambiabilidad. A cambio
entrega una sola cosa, pero la entrega con muestra finita y sin suponer ninguna distribución.
Supuestos débiles, conclusiones débiles.

La conclusión del trabajo es que no compiten. El GLM responde qué propiedades gobiernan la
actividad; la predicción conforme responde cuánta confianza merece un candidato puntual.

### 4. La hipótesis, en tres preguntas  ·  ~1 min

La hipótesis del trabajo es la promesa del método, y la desagregamos en tres preguntas, que son
las tres partes de los resultados.

La primera es la directa: si ese promedio se cumple. La respuesta será que sí, y con precisión,
cuando el supuesto se cumple.

La segunda es más fina. Ese 90% es un promedio sobre todo el conjunto. La pregunta es si también
se cumple dentro de cada clase, o si una clase está compensando a la otra.

Y la tercera es la que importa en la práctica: no se sintetizan todos los candidatos, sino los
diez o veinte mejor rankeados. La pregunta es si la garantía vale en ese subgrupo.

Adelanto las respuestas: la primera da que sí, la segunda que no, y la tercera que a veces.
