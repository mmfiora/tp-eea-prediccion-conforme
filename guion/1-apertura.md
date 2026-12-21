# Apertura

*3 diapositivas · 838 palabras · unos 6 minutos hablados a 130 palabras por minuto.*

Esto es lo que se dice encima de cada diapositiva. No hace falta leerlo literal: es el punteo de lo que tiene que quedar dicho, en orden.

### 2. El problema  ·  ~1 min

Antes del problema, dos palabras sobre qué son estos péptidos, porque el trabajo se entiende mejor sabiéndolo.

Un péptido antimicrobiano es una cadena corta de aminoácidos que mata bacterias atacándoles la membrana, y lo hace por dos propiedades que actúan juntas. La primera es la carga: suelen tener varios aminoácidos positivos, arginina o lisina, y la membrana de una bacteria está cargada negativamente, así que el péptido es atraído hacia ella. La cara externa de nuestras propias células es neutra, y de ahí sale buena parte de la selectividad. La segunda es que son anfipáticos: tienen una cara con los aminoácidos cargados y otra cara hidrofóbica. Una vez que la carga lo acercó, la cara hidrofóbica se mete entre los lípidos y desorganiza la membrana hasta permeabilizarla.

Como el blanco es la membrana entera y no una proteína puntual, a la bacteria le cuesta más generar resistencia. Por eso se los busca como antibióticos.

Dicho eso, el problema del que parte el trabajo, que viene de un proyecto de búsqueda de estos compuestos.

Un modelo informa que cierto péptido es activo contra E. coli con probabilidad 0,87. Con ese número hay que decidir si se manda a sintetizar, lo que implica tiempo y costo.

La pregunta que nos hicimos es la más elemental: qué significa ese 0,87. Uno esperaría que, de mil casos en los que el modelo dice 0,87, acierte alrededor de 870. En la práctica eso casi nunca ocurre, porque ese número sale de un modelo ajustado a datos y no de una garantía.

De esa pregunta se desprende todo el trabajo.

### 3. No compiten: contestan preguntas distintas  ·  ~1,5 min

El tema que elegimos de la lista de la cátedra es la comparación entre el enfoque GLM y la predicción conforme.

Conviene aclarar primero a qué nivel se compara, porque no comparamos dos modelos: comparamos dos marcos. Los dos contestan de dónde sale la incertidumbre, y lo hacen de maneras opuestas.

El GLM entrega mucho: errores estándar, intervalos de confianza y test sobre cada coeficiente. Pero todo eso vale bajo una condición, que es que el modelo esté bien especificado, es decir, que la familia y el enlace que elegimos sean efectivamente los que generaron los datos. Si esa condición no se cumple, los intervalos y los test dejan de ser lo que dicen ser. Supuestos fuertes, conclusiones fuertes.

La predicción conforme hace lo contrario. Pide un solo supuesto, la intercambiabilidad, que vamos a definir en la segunda parte, y no pide que el modelo esté bien especificado. A cambio entrega una sola cosa: la frecuencia con la que acierta. Pero la entrega con la muestra que uno tiene, sin pedir que sea grande, y sin suponer ninguna distribución. Supuestos débiles, conclusiones débiles.

Por eso la conclusión del trabajo es que no compiten. El GLM contesta qué propiedades fisicoquímicas gobiernan la actividad; la predicción conforme contesta cuánta confianza merece un candidato puntual. Son dos preguntas distintas y cada marco contesta la suya.

### 4. La hipótesis, en tres preguntas  ·  ~1 min

Esta diapositiva plantea la hipótesis del trabajo, que no es nuestra: es la promesa que hace el método, y está escrita arriba, en una sola frase.

La predicción conforme, en lugar de devolver una etiqueta, devuelve un conjunto de etiquetas posibles. En nuestro caso las etiquetas son dos, activo e inactivo, así que el conjunto puede traer una sola, las dos, o ninguna. Y la promesa es esta: la etiqueta verdadera cae adentro de ese conjunto el 90% de las veces. El 90% no es un valor que encontramos, es un número que elegimos nosotros de antemano; podríamos haber pedido 95% y la promesa se ajusta.

A esa proporción de veces en que la verdad cae adentro la vamos a llamar cobertura, y es la cantidad que medimos durante todo el trabajo.

Ahora bien, esa frase dice menos de lo que parece, y por eso la abrimos en tres preguntas, que son las tres partes de los resultados.

La primera es la directa: si esa frase se cumple. Es decir, si al correr el procedimiento sobre muchos casos nuevos la verdad efectivamente cae adentro en el 90% de ellos. Porque el 90% es un promedio sobre todos los casos nuevos, y la pregunta es si ese promedio se alcanza.

La segunda es más fina, y aparece justamente porque es un promedio. Nuestros datos tienen dos clases, activo e inactivo, y un promedio del 90% sobre el total se puede conseguir cubriendo el 97% de una clase y el 80% de la otra. La pregunta es si el 90% también se cumple adentro de cada clase, o si una clase está compensando a la otra.

Y la tercera es la que importa en la práctica. La promesa es un promedio sobre todos los candidatos, pero en el laboratorio no se sintetizan todos: se sintetizan los veinte mejor ranqueados. La pregunta es si la garantía también vale adentro de ese grupo, que es el único que uno va a mirar.

Adelanto las respuestas, porque el trabajo no tiene suspenso: la primera da que sí, la segunda que no, y la tercera que a veces.
