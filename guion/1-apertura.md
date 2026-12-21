# Apertura

*3 diapositivas · 860 palabras · unos 7 minutos hablados a 130 palabras por minuto.*

Esto es lo que se dice encima de cada diapositiva. No hace falta leerlo literal: es el punteo de lo que tiene que quedar dicho, en orden.

### 2. El problema  ·  ~1 min

El estudio se realiza sobre péptidos anfifílicos, de modo que conviene precisar primero de qué se trata, porque el resto del trabajo se comprende mejor sabiéndolo.

Un péptido anfifílico es una molécula con dos regiones bien diferenciadas: una cola hidrofóbica, que es una cadena lipídica, y una cabeza hidrofílica, que es un segmento peptídico, en general cargado positivamente. En el compuesto que se muestra unas diapositivas más adelante, la cola tiene catorce carbonos y la cabeza son cuatro argininas.

Son esas dos propiedades combinadas —el carácter anfifílico y la carga positiva— las que explican la actividad antibacteriana. La membrana de una bacteria es una bicapa formada por lípidos también anfifílicos, con superficie hidrofílica e interior hidrofóbico, y está además cargada negativamente. La carga positiva de la cabeza atrae entonces al péptido hacia la membrana, y una vez allí la cola hidrofóbica se inserta entre los lípidos y desorganiza la bicapa hasta permeabilizarla. La inserción resulta favorable precisamente porque la molécula es anfifílica, al igual que la membrana.

La carga explica además la selectividad: la cara externa de las células humanas no está cargada negativamente, de modo que no se produce la misma atracción. Y dado que el blanco es la membrana en su conjunto y no una proteína puntual, la generación de resistencia resulta más difícil. Por ese motivo se los investiga como antibióticos.

Hecha esa aclaración, el problema del que parte el trabajo, que proviene de un proyecto de búsqueda de compuestos de esta clase.

Un modelo informa que cierto péptido es activo contra E. coli con probabilidad 0,87. Con ese número hay que decidir si se lo manda a sintetizar, lo que implica tiempo y costo.

La pregunta que nos planteamos es la más elemental: qué significa ese 0,87. Cabría esperar que, de mil casos en los que el modelo informa 0,87, acierte alrededor de 870. En la práctica eso casi nunca ocurre, porque ese número proviene de un modelo ajustado a datos y no de una garantía.

De esa pregunta se desprende todo el trabajo.

### 3. No compiten: contestan preguntas distintas  ·  ~1,5 min

El tema que elegimos de la lista de la cátedra es la comparación entre el enfoque GLM y la predicción conforme.

Conviene precisar a qué nivel se establece la comparación, porque no comparamos dos modelos sino dos marcos. Ambos responden a la misma cuestión —de dónde proviene la incertidumbre— y lo hacen de maneras opuestas.

El GLM entrega mucho: errores estándar, intervalos de confianza y test sobre cada coeficiente. Pero todo eso vale bajo una condición, que el modelo esté bien especificado, es decir que la familia y el enlace elegidos sean los que generaron los datos. Si esa condición no se cumple, los intervalos y los test dejan de ser lo que declaran ser. Supuestos fuertes, conclusiones fuertes.

La predicción conforme procede a la inversa: exige un único supuesto, la intercambiabilidad, y no requiere que el modelo esté bien especificado. A cambio entrega una sola cosa, la frecuencia con la que acierta, pero la entrega con la muestra disponible y sin suponer ninguna distribución. Supuestos débiles, conclusiones débiles.

Por eso no compiten: el GLM responde qué propiedades fisicoquímicas gobiernan la actividad; la predicción conforme, cuánta confianza merece un candidato puntual.

### 4. La hipótesis, en tres preguntas  ·  ~1 min

Esta diapositiva plantea la hipótesis del trabajo, que no es nuestra: es la promesa que formula el método, y está enunciada arriba en una sola frase.

La predicción conforme, en lugar de devolver una etiqueta, devuelve un conjunto de etiquetas posibles. En nuestro caso las etiquetas son dos, activo e inactivo, de modo que el conjunto puede contener una sola, las dos o ninguna. Y la promesa es la siguiente: la etiqueta verdadera cae dentro de ese conjunto el 90% de las veces. Ese 90% no es un valor que hayamos encontrado, es un nivel que se fija de antemano. A la proporción de veces en que la etiqueta verdadera cae dentro la denominamos cobertura, y es la cantidad que medimos a lo largo de todo el trabajo.

Ahora bien, esa frase afirma menos de lo que parece, y por eso la desagregamos en tres preguntas, que son las tres partes de los resultados.

La primera es la directa: si la frase se cumple, es decir si al aplicar el procedimiento sobre muchos casos nuevos la etiqueta verdadera cae dentro en el 90% de ellos. Porque ese 90% es un promedio sobre todos los casos nuevos, y la pregunta es si ese promedio se alcanza.

La segunda surge justamente de que se trata de un promedio. Nuestros datos tienen dos clases, y un promedio del 90% puede obtenerse cubriendo el 97% de una clase y el 80% de la otra. La pregunta es si el 90% se cumple también dentro de cada clase, o si una clase está compensando a la otra.

Y la tercera es la que importa en la práctica: la promesa es un promedio sobre todos los candidatos, pero en el laboratorio no se sintetizan todos, sino los veinte mejor ranqueados. La pregunta es si la garantía vale dentro de ese subgrupo, que es el único que efectivamente se observa.

Adelanto las respuestas: la primera da que sí, la segunda que no, y la tercera que a veces.
