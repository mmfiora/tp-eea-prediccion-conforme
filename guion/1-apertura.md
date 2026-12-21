# Apertura

*3 diapositivas · 651 palabras · unos 5 minutos hablados a 130 palabras por minuto.*

Esto es lo que se dice encima de cada diapositiva. No hace falta leerlo literal: es el punteo de lo que tiene que quedar dicho, en orden.

### 2. El problema  ·  ~1,5 min

El estudio se realiza sobre péptidos anfifílicos: moléculas con una cola lipídica hidrofóbica y una cabeza peptídica cargada positivamente.

Son antimicrobianos por esas dos propiedades combinadas. La membrana bacteriana es también anfifílica y está cargada negativamente: la carga de la cabeza atrae a la molécula y la cola se inserta entre los lípidos hasta permeabilizarla. Hay selectividad porque la cara externa de las células humanas no es aniónica, y la resistencia es más difícil porque el blanco es la membrana y no una proteína puntual.

El problema proviene de un proyecto de búsqueda de compuestos de esta clase. Un modelo informa que cierto péptido es activo contra E. coli con probabilidad 0,87, y con ese número hay que decidir si se lo manda a sintetizar, lo que implica tiempo y costo.

Nuestra pregunta es la más elemental: qué significa ese 0,87. Cabría esperar que, de mil casos en los que el modelo informa 0,87, acierte alrededor de 870. Casi nunca ocurre, porque ese número proviene de un modelo ajustado a datos y no de una garantía.

De ahí se desprende todo el trabajo.

### 3. No compiten: contestan preguntas distintas  ·  ~1,5 min

El tema que elegimos de la lista de la cátedra es la comparación entre el enfoque GLM y la predicción conforme.

Conviene precisar a qué nivel se establece, porque no comparamos dos modelos sino dos marcos. Ambos responden a la misma cuestión —de dónde proviene la incertidumbre— y lo hacen de maneras opuestas.

El GLM entrega mucho: errores estándar, intervalos de confianza y test sobre cada coeficiente. Pero todo eso vale bajo una condición, que el modelo esté bien especificado, es decir que la familia y el enlace sean los que generaron los datos. Si no se cumple, los intervalos y los test dejan de ser lo que declaran ser. Supuestos fuertes, conclusiones fuertes.

La predicción conforme procede a la inversa: exige un único supuesto, la intercambiabilidad, y no requiere que el modelo esté bien especificado. A cambio entrega una sola cosa, la frecuencia con la que acierta, pero la entrega con la muestra disponible y sin suponer ninguna distribución. Supuestos débiles, conclusiones débiles.

Por eso no compiten: el GLM responde qué propiedades fisicoquímicas gobiernan la actividad; la predicción conforme, cuánta confianza merece un candidato puntual.

### 4. La hipótesis, en tres preguntas  ·  ~2 min

Arriba está enunciada la hipótesis del trabajo, que no es nuestra: es la promesa que formula el método.

La predicción conforme, en lugar de devolver una etiqueta, devuelve un conjunto de etiquetas posibles. Siendo dos las etiquetas, activo e inactivo, el conjunto puede contener una sola, las dos o ninguna. Y la promesa es que la etiqueta verdadera cae dentro de ese conjunto el 90% de las veces. Ese 90% no es un valor que hayamos encontrado: es un nivel que se fija de antemano. A la proporción de veces en que la etiqueta verdadera cae dentro la llamamos cobertura, y es lo que medimos a lo largo de todo el trabajo.

Esa frase afirma menos de lo que parece, y por eso la desagregamos en tres preguntas, que son las tres partes de los resultados.

La primera es la directa: si al aplicar el procedimiento sobre muchos casos nuevos la etiqueta verdadera cae dentro en el 90% de ellos. Ese 90% es un promedio sobre todos los casos nuevos, y la pregunta es si ese promedio se alcanza.

La segunda surge de que se trata de un promedio. Un promedio del 90% puede obtenerse cubriendo el 97% de una clase y el 80% de la otra, de modo que preguntamos si el 90% se cumple también dentro de cada clase.

Y la tercera es la que importa en la práctica: en el laboratorio no se sintetizan todos los candidatos, sino los veinte mejor ranqueados. La pregunta es si la garantía vale dentro de ese subgrupo, que es el único que efectivamente se observa.

Adelanto las respuestas: la primera da que sí, la segunda que no, y la tercera que a veces.
