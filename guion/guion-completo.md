# Guion completo

*40 diapositivas · 7425 palabras · unos 57 minutos hablados a 130 palabras por minuto.*

Esto es lo que se dice encima de cada diapositiva. No hace falta leerlo literal: es el punteo de lo que tiene que quedar dicho, en orden.

---

## Apertura

*Diapositivas 2 a 4 · unos 7 minutos.*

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

---

## El problema y el enfoque GLM

*Diapositivas 6 a 17 · unos 14 minutos.*

### 6. Los datos: 8.193 ensayos de DBAASP  ·  ~1,5 min

Los datos provienen de DBAASP, la base pública de péptidos antimicrobianos, en su versión 4: 8.193 ensayos crudos.

Cada fila contiene la secuencia del péptido, su estructura química en formato SMILES, la bacteria contra la que fue ensayado, la cepa, el medio de cultivo, la publicación de origen y el MIC medido, que es la concentración mínima que inhibe el crecimiento: cuanto más bajo, más potente el péptido.

De allí se deriva la etiqueta, mediante un umbral: se considera activo al péptido que inhibe a 32 microgramos por mililitro o menos, que es el umbral habitual en la literatura del área. El problema queda entonces planteado como una clasificación binaria, y activo e inactivo son las dos etiquetas de todo el resto del trabajo.

### 7. Así es uno de los candidatos: RRRR con cola C14  ·  ~1 min

Este es un compuesto real de la base, y corresponde al tipo de péptido anfifílico descrito al comienzo, con sus dos regiones a la vista.

A la izquierda, la cola: catorce carbonos, la región hidrofóbica, la que se inserta entre los lípidos de la membrana. A la derecha, la cabeza: cuatro argininas. Las cuatro ramas verticales con nitrógenos en azul son sus grupos guanidinio, que a pH fisiológico se encuentran protonados y aportan una carga positiva cada uno; esa es la carga que atrae a la molécula hacia la membrana bacteriana. Y no hay ninguna carga negativa que las compense, porque el extremo C está amidado, de modo que no presenta el carboxilato que llevaría carga negativa, y el extremo N está ocupado por la cola. La carga neta resulta entonces de cuatro.

Su peso molecular es 852, tiene sesenta átomos pesados y figura como activo contra Staphylococcus epidermidis.

Esto importa para entender qué información utiliza el modelo: los catorce descriptores que empleamos son medidas de estas mismas propiedades, la carga positiva, el largo de la cola y la hidrofobicidad del conjunto.

### 8. Una fila es un ensayo, no un péptido  ·  ~1,5 min

Hay aquí un detalle que parece menor y que explica buena parte del trabajo.

Una fila no es un péptido: es un ensayo. Un péptido ensayado contra una bacteria, en una cepa, reportado en una publicación. Y dado que un mismo péptido se ensaya contra varias bacterias, aparece en varias filas: al final de la limpieza quedan 3.185 filas y solo 790 compuestos distintos, es decir cuatro filas por compuesto en promedio.

La razón por la que esto importa es la siguiente: si para validar se parten estas filas al azar, el mismo péptido queda de ambos lados, el modelo entrena con él contra una bacteria y luego se lo evalúa con el mismo péptido contra otra. No se trata de un dato nuevo sino de casi el mismo dato, y eso infla cualquier medición de desempeño.

Y es exactamente lo que pondrá en duda el supuesto de la predicción conforme. Conviene retener los dos números: 3.185 filas, 790 compuestos.

### 9. De 8.193 a 3.185: se va el 61%  ·  ~2 min

Este es el embudo de la preparación de los datos, resuelto en un único script y registrado etapa por etapa. Las dos etapas que más filas descartan son los duplicados y el panel de bacterias, que consiste en restringirse a nueve especies; el motivo de ese recorte se trata dos diapositivas más adelante.

Los duplicados se llevan el 28%, y allí hubo que adoptar un criterio. Dos filas se consideran la misma medición si coinciden en secuencia, especie y terminales, pero deliberadamente no se les exige coincidir en la cepa, porque la decisión que se busca tomar es si el compuesto sirve contra E. coli, no contra una cepa puntual.

La cepa sí se utiliza para resolver las contradicciones, y este es el dato que justifica el criterio: de 1.174 claves repetidas, 224 figuraban como activas en una fila e inactivas en otra, y el 62% de esas tenía cepas distintas de cada lado. Eso no constituye un desacuerdo entre laboratorios: es variabilidad biológica que la clave estaba borrando. La regla quedó entonces definida en dos niveles: conservadora dentro de una misma cepa, y activa contra la especie si alguna cepa fue inhibida.

### 10. Un GLM son tres piezas  ·  ~1,5 min

Un modelo lineal generalizado se compone de tres elementos: el aleatorio indica de qué familia proviene la respuesta, el sistemático es el predictor lineal habitual, y el enlace es la función que conecta la media de la respuesta con ese predictor.

La familia es la exponencial de dispersión, que es la expresión en pantalla. Lo relevante no es la fórmula en sí, sino que cualquier distribución que admita esa forma hereda su esperanza y su varianza de dos derivadas de b. Por eso el GLM constituye un marco y no una colección de modelos sueltos: una demostración realizada una sola vez vale luego para la normal, la Bernoulli, la Poisson y la Gamma.

Queda justificar por qué no alcanzaba con una regresión lineal, siendo la respuesta binaria. Por dos motivos: una recta no está acotada y puede predecir una probabilidad de 1,3, y la regresión lineal supone varianza constante, mientras que en una variable binaria la varianza depende de la media.

### 11. La regresión logística es un GLM  ·  ~1,5 min

Aquí lo verificamos. Se toma la densidad de una Bernoulli, se la reescribe como exponencial del logaritmo y se obtiene exactamente la forma de la familia anterior, con el logit de pi como parámetro natural. Esto responde una pregunta que nos planteamos varias veces en el grupo: la regresión logística no se asemeja a un GLM, es un GLM, y esta derivación lo demuestra.

De allí se obtiene también que el enlace canónico es el logit, que es el que utilizamos, y de sus tres consecuencias nos interesa una: la log-verosimilitud resulta cóncava. Si es cóncava existe un único máximo, de modo que si el máximo existe, se lo encuentra. Ese "si existe" será importante dos diapositivas más adelante.

### 12. Se estima con IRLS  ·  ~1 min

Aquí no existe una fórmula cerrada que despeje beta, porque las ecuaciones de verosimilitud son no lineales. Es necesario iterar.

El algoritmo se denomina mínimos cuadrados ponderados iterados, y procede de la siguiente manera: cada paso resuelve una regresión lineal ponderada común, con pesos recalculados a partir de la estimación anterior, hasta que los coeficientes dejan de modificarse. Con enlace canónico coincide con el scoring de Fisher.

En nuestros datos converge en cuatro iteraciones.

### 13. Qué aporta el GLM y un bosque no  ·  ~1,5 min

Aquí está lo que aporta el GLM y que un modelo de caja negra no puede aportar.

En primer lugar, cada coeficiente admite interpretación: e elevado a beta es el odds ratio, el factor por el que se multiplica la chance de que el péptido sea activo cuando ese descriptor aumenta una unidad. Para un proyecto que busca entender qué propiedades gobiernan la actividad, eso no es accesorio: es el objetivo.

En segundo lugar, de la teoría asintótica general de la familia se obtiene que el estimador es asintóticamente normal, y de allí se desprenden los errores estándar, los intervalos de confianza, los test de Wald y la devianza.

Para comparar utilizamos un Random Forest, que es el segundo modelo del trabajo y que presentamos unas diapositivas más adelante. Predice mejor, acierta el 82% frente al 69% de la logística, y sin embargo no puede decir nada de lo anterior: no tiene coeficientes que interpretar ni distribución asintótica de la cual obtener un intervalo. Esa es la diferencia entre un modelo estadístico y un predictor.

### 14. Cuando el máximo no existe: separación  ·  ~2 min

Esta es la parte del trabajo que más nos enseñó.

Señalamos que la log-verosimilitud es cóncava, de modo que si el máximo existe es único. El problema reside en ese "si existe", y se aprecia mejor con un caso concreto.

Considérese una bacteria que aparece en una sola fila de la tabla, y que en esa fila el péptido resultó activo. Como la especie ingresa al modelo como variable, es necesario estimarle un coeficiente. Obsérvese la escala en pantalla: con 1 predice 0,80 y acierta, con 5 predice 0,98 y acierta más, con 20 predice prácticamente 1 y acierta todavía más. Nada lo detiene, porque no existe ninguna otra fila de esa bacteria que haya resultado inactiva y que penalice la exageración: el coeficiente crece sin límite.

Eso se denomina separación, está caracterizado por Albert y Anderson en 1984, y su consecuencia es fuerte: el estimador de máxima verosimilitud no existe. No es que el algoritmo falle; es que la pregunta por el efecto de esa bacteria no tiene respuesta en esos datos.

### 15. Con 151 especies el GLM no se podía estimar  ·  ~1,5 min

Y no se trata de un ejemplo de manual: nos ocurrió.

Nuestra primera versión utilizaba las 151 especies de la base, cada una como categoría, y el GLM no se pudo estimar. Los síntomas son los de la tabla: 93 coeficientes superaron 10 en valor absoluto, que en escala logit equivale a un odds ratio de 22.000, y 306 probabilidades ajustadas quedaron pegadas a cero o a uno. La causa está en las dos primeras filas, y es la separación de la diapositiva anterior: 46 especies aparecían una sola vez y 93 tenían una sola clase observada.

Recortamos entonces al panel de nueve bacterias, que son las de la tabla 1 del manuscrito y las que efectivamente se utilizan para decidir sobre un candidato. Con ese recorte todas las columnas de síntomas pasaron a cero: el modelo converge en cuatro iteraciones y el coeficiente mayor es 4,15, ya interpretable.

### 16. El bosque ajustó las 151 sin avisar nada  ·  ~1,5 min

Y aquí está la conclusión de la primera parte.

Con esas mismas 151 especies, el Random Forest ajustó sin producir ningún error ni ninguna advertencia. Devolvió valores de apariencia normal, construidos sobre la misma información insuficiente, solo que ahora el problema quedaba invisible.

La lectura es la siguiente: los datos no estaban mal, el diseño era demasiado ambicioso para los datos disponibles. Preguntar por el efecto de 46 especies medidas una sola vez no constituye una pregunta contestable para ningún método.

Pero de los dos modelos, el único que lo advirtió fue el GLM. Su fragilidad funcionó como diagnóstico del diseño: al no poder estimarse, nos obligó a revisar qué le estábamos pidiendo. El Random Forest nos habría permitido continuar sin advertirlo.

### 17. Todo se corrió con los dos modelos  ·  ~1,5 min

Esta diapositiva establece algo que rige para todo lo que sigue: utilizamos dos modelos, y la totalidad de los resultados está calculada dos veces, una con cada uno.

El primero es la regresión logística, el GLM del que veníamos hablando. El segundo, un Random Forest de 300 árboles, sin ajuste de hiperparámetros. En el escenario más benigno de la tercera parte, el que parte las filas al azar, la logística acierta el 69% y el Random Forest el 82%.

El motivo de utilizar dos es el siguiente: a la predicción conforme le resulta indistinto cuál de los dos se le provea, admite cualquier puntaje y la garantía se sostiene igual. Esa es precisamente la propiedad que se quiere poner a prueba, y la única manera de hacerlo es proveerle un modelo de buen desempeño y uno de desempeño menor y verificar si con ambos cumple. Por ese motivo incluimos deliberadamente al menos preciso de los dos.

Y respecto de los hiperparámetros, que no ajustamos: medida con validación anidada, la búsqueda desplaza el AUC en dos milésimas; medida sin anidar, aparentaba una ganancia de dos puntos. Esa diferencia es el primero de los tres sesgos de selección que se tratan en la tercera parte.

---

## La predicción conforme

*Diapositivas 19 a 30 · unos 17 minutos.*

### 19. “El modelo dice 0,9” no es “hay 90% de chance”  ·  ~1 min

Comenzamos la segunda parte retomando la pregunta inicial, ahora con números propios.

La regresión logística, si se adopta la etiqueta más probable, acierta el 69% de las veces. Sus probabilidades, en cambio, sugieren bastante más: asigna valores como 0,9 y 0,95 con mucha frecuencia. Si esas probabilidades fueran literales, debería acertar mucho más seguido de lo que acierta.

Esa es la brecha. "El modelo informa 0,9" y "hay 90% de probabilidad de que sea activo" son dos afirmaciones distintas, y ninguna implica la otra: un modelo puede ordenar correctamente los candidatos, es decir ubicar arriba a los buenos, y tener al mismo tiempo las probabilidades mal calibradas.

La predicción conforme aborda exactamente ese problema, y lo hace sin modificar el modelo. Opera sobre las probabilidades que el modelo ya produjo.

### 20. La idea: un conjunto, no una etiqueta  ·  ~1,5 min

El cambio de perspectiva es el siguiente: en lugar de devolver una etiqueta, el método devuelve un conjunto de etiquetas.

Siendo dos las etiquetas, hay tres resultados posibles. Si el conjunto contiene una sola, el método se compromete con esa respuesta. Si contiene las dos, está declarando que no dispone de evidencia suficiente para descartar ninguna: es un "no sé" explícito. Y si resulta vacío, afirma algo más fuerte todavía, que el caso no se asemeja a nada de lo observado.

Lo relevante del diseño es dónde queda alojada la incertidumbre. No se comunica mediante un número adicional, que puede atenderse o no, sino mediante el tamaño del conjunto, que constituye la respuesta misma. Cuando el método no dispone de información suficiente, no tiene otra alternativa que ampliar el conjunto, y eso resulta visible.

Y la promesa es sobre el conjunto: la etiqueta verdadera cae dentro el 90% de las veces. Esa proporción es lo que denominamos cobertura, y es lo que se mide en toda la tercera parte.

### 21. Intercambiabilidad: el único supuesto  ·  ~2 min

Este es el supuesto, y es el único que el método exige.

Intercambiable significa que si se permuta el orden de los datos, la distribución conjunta no cambia. Dicho de otro modo, ninguna observación ocupa un lugar privilegiado ni proviene de un origen distinto del de las demás.

Dos precisiones. La primera, que no equivale a independencia y es estrictamente más débil: todo conjunto independiente e idénticamente distribuido es intercambiable, pero la recíproca no vale. Los datos pueden estar correlacionados y ser igualmente intercambiables, siempre que ninguno sea especial. Es decir que el método exige menos que la estadística habitual.

La segunda, que conviene enumerar lo que no exige: no exige normalidad, no exige un tamaño mínimo de muestra y, sobre todo, no exige que el modelo esté bien especificado. El modelo puede ser deficiente y la garantía se sostiene igual. Esa afirmación resulta difícil de aceptar sin evidencia, de modo que en la tercera parte la medimos.

### 22. El puntaje de disconformidad  ·  ~1,5 min

La pieza siguiente es el puntaje de disconformidad, que cuantifica cuán atípico resulta para el modelo un par formado por un caso y una etiqueta.

Existen múltiples formas de definirlo; empleamos la más simple, la que figura en pantalla: uno menos la probabilidad que el modelo asignó a la etiqueta verdadera. Si el modelo informó activo con 0,95 y el caso era activo, el puntaje resulta 0,05, muy bajo, porque acertó con confianza. Si informó activo con 0,20 y el caso era activo, resulta 0,80, porque el error es considerable. Un puntaje alto indica, entonces, que al modelo ese caso le resultó atípico.

Cabe notar que el puntaje emplea la etiqueta verdadera, de modo que solo puede calcularse donde esa etiqueta se conoce. Esa es la razón por la cual el método requerirá un conjunto de datos aparte con etiquetas conocidas: el conjunto de calibración.

Y un punto importante: la elección del puntaje no afecta la validez de la garantía, cualquier función resulta admisible. Lo que sí se modifica es el tamaño de los conjuntos, es decir, la utilidad del resultado.

### 23. La vara: se ordenan los puntajes y se corta  ·  ~2 min

Corresponde ahora establecer qué etiquetas ingresan al conjunto. Se requiere un umbral, y a ese umbral lo denominamos la vara.

El procedimiento es el del esquema: se calculan los puntajes de todos los casos de calibración, se los ordena de menor a mayor y se toma el que ocupa la posición k. Ese valor es la vara, y queda por encima del 90% de los puntajes, es decir, por encima de todos salvo los más atípicos.

El detalle más fino reside en esa k: no es n por 0,90, sino n más uno por 0,90. Ese más uno corresponde al caso nuevo, al que todavía no se ha observado. El razonamiento es que no se dispone de n puntajes sino de n más uno: los n de calibración más el del caso que se está por clasificar, que existe aunque no se lo conozca.

Y eso es lo que hace que la garantía valga con la muestra disponible y no únicamente en el límite. Sin el más uno se tendría el cuantil empírico habitual y la cobertura sería asintótica, válida solo cuando n tiende a infinito. Es una corrección mínima que modifica la naturaleza del teorema.

Trae además un piso, que es la otra tarjeta: con menos de nueve puntos de calibración, la posición k que correspondería elegir supera al último puntaje disponible y no existe ninguna vara válida. Esto, que parece una curiosidad, reaparecerá más adelante.

### 24. Por qué funciona: contar posiciones  ·  ~2 min

Este es el teorema, y lo llamativo es que la demostración resulta simple. No hace falta la fórmula para seguirla: alcanza con el esquema.

Si los n más uno puntajes son intercambiables, al ordenarlos de menor a mayor el puntaje del caso nuevo tiene la misma probabilidad de ocupar cualquiera de las n más uno posiciones. Y eso es precisamente lo que afirma la intercambiabilidad: como ninguna observación es especial, no hay razón para que el caso nuevo prefiera una posición sobre otra.

De allí se desprende todo. Si se elige k de manera que arriba quede el 10% de las posiciones, la probabilidad de que el caso nuevo quede por encima de la vara es a lo sumo ese 10%. Y quedar por encima de la vara equivale, por la forma en que se construye el conjunto, a que la etiqueta verdadera quede fuera. Por lo tanto la etiqueta verdadera queda fuera a lo sumo el 10% de las veces, que es la cobertura del 90% prometida.

Existe además una cota superior: el método no sobrecubre, entrega aproximadamente lo solicitado y no más. Con nuestros 717 casos de calibración, la cobertura queda entre 0,900 y 0,901.

Lo que conviene retener es que la demostración es combinatoria: consiste en contar posiciones. No interviene ninguna distribución, y por eso la garantía vale cualquiera sea la de los datos.

### 25. La vara sobre nuestros datos: q = 0,683  ·  ~1,5 min

Aquí está el método aplicado a nuestros datos, con los valores a la vista.

En esta partición el conjunto de calibración tiene 717 casos, de modo que hay 717 puntajes. La k se calcula como se indicó, 718 por 0,90 redondeado hacia arriba, y resulta 647. Se ordenan los 717 puntajes y se observa cuál quedó en la posición 647: 0,683. Esa es la vara.

Como el puntaje era uno menos la probabilidad de la etiqueta verdadera, la vara se traduce de inmediato a un umbral de probabilidad: uno menos 0,683 da 0,317.

Y con ello la regla de decisión resulta muy simple, que es la ventaja del método: toda etiqueta a la que el modelo asigne probabilidad mayor o igual a 0,317 ingresa al conjunto.

Una observación sobre la tira superior: los puntajes en torno a la posición 647 se encuentran muy próximos entre sí, entre 0,670 y 0,691. El cuantil es estable, es decir que si la partición hubiera resultado algo distinta la vara habría dado casi lo mismo.

### 26. Una etiqueta entra si supera 0,317  ·  ~1,5 min

Así se aplica esa regla, caso por caso. La tabla presenta cuatro ejemplos.

Los dos primeros son los directos: el modelo está muy seguro, 0,917 contra 0,083, de modo que una sola etiqueta supera el umbral y el conjunto contiene una sola. Allí el método se compromete, igual que lo haría el modelo por sí solo.

El tercero es el interesante, y explica de dónde proviene el precio del método. El modelo asigna 0,678 a activo; si se siguiera únicamente al modelo, la respuesta sería activo. Pero la probabilidad de inactivo es 0,322 y el umbral es 0,317: por cinco milésimas, inactivo también ingresa. Y el cuarto es el mismo fenómeno sin sutileza: 0,513 contra 0,487, el modelo prácticamente no se pronuncia, y las dos etiquetas superan el umbral holgadamente.

Esos dos últimos son los casos de "no sé", y todos tienen esa forma: el modelo tenía una opinión, pero no lo bastante firme como para que la vara le permitiera descartar la otra etiqueta. Con qué frecuencia ocurre depende del modelo y del escenario, y es lo que se mide en la tercera parte: va desde el 20% de los casos hasta casi el 70%.

### 27. Cuidado con qué quiere decir ese 90%  ·  ~2 min

Esta diapositiva señala el error de comunicación más fácil de cometer con este método, y que nosotros cometimos en la primera versión del trabajo.

La garantía es marginal: significa que, al repetir el procedimiento sobre muchos casos nuevos, en promedio el 90% de los conjuntos contendrá la etiqueta verdadera. Es una afirmación sobre la frecuencia a lo largo de muchos casos.

Lo que no significa es que para este péptido en particular exista un 90% de probabilidad de que la respuesta sea la que indica el conjunto. Esa sería una afirmación sobre un caso individual, y el método no la formula. La distinción importa porque en el laboratorio se observa un candidato por vez, no un promedio.

Teníamos esa segunda lectura escrita en las tablas y la eliminamos. Un conjunto que contiene solo activo no equivale a "activo con 90% de confianza": equivale a "este caso quedó del lado en que el método se compromete". Es una afirmación más modesta, y es la que efectivamente puede sostenerse.

### 28. La cobertura condicional es imposible  ·  ~2 min

Aquí está el límite teórico del método, que conviene conocer para no exigirle lo que no puede ofrecer.

Lo deseable sería cobertura condicional: que el 90% se cumpla para cada péptido concreto y no en promedio. Es decir, observar un candidato y saber que para él, específicamente, la garantía rige.

Y resulta ser imposible. Existe una serie de resultados —Vovk en 2012, Lei y Wasserman en 2014, Foygel Barber y coautores en 2021— que muestran que, sin suponer nada sobre la distribución, cualquier método con cobertura condicional válida debe producir intervalos de longitud infinita, es decir, inútiles. No se trata de una limitación de la predicción conforme ni de algo que se resuelva con un método mejor: es un resultado de imposibilidad sobre el problema.

Lo que sí puede obtenerse es algo intermedio: cobertura condicional a grupos, con la condición de que los grupos se definan de antemano y no después de observar los datos. Esa es la idea de Mondrian, que se trata a continuación.

Y es también el motivo por el cual la tercera pregunta del trabajo resulta legítima y no una trivialidad: nada garantiza de antemano que la cobertura se cumpla dentro del subgrupo de los mejores candidatos.

### 29. Mondrian: una vara por clase  ·  ~1,5 min

Mondrian es la variante que distribuye la garantía por grupos. Nosotros adoptamos como grupo la clase, activo por un lado e inactivo por el otro.

El procedimiento es el mismo, con una iteración adicional: en lugar de una vara calculada con todos los casos de calibración, para cada clase se filtran los casos de calibración de esa clase, se calcula el cuantil únicamente con ellos y se obtiene una vara propia. Luego, al clasificar, a cada etiqueta candidata se le aplica la vara de su clase.

Lo que se gana es una garantía más fuerte: 90% dentro de cada clase, en lugar de 90% en promedio. Es más fuerte porque ya no puede ocurrir que una clase compense a la otra.

Y existe un caso límite donde reaparece el piso de los nueve puntos: si una clase no dispone de suficientes datos de calibración, no hay vara posible para ella y esa etiqueta ingresa siempre. Esa es la decisión correcta, porque dejarla fuera equivaldría a afirmar algo que los datos no permiten sostener.

### 30. La vara única era injusta con los inactivos  ·  ~2 min

Aquí se observa el mecanismo completo, en dos valores.

Con Mondrian, la vara de los activos resulta 0,545 y la de los inactivos 0,778. La de los inactivos es mayor porque se calcula únicamente con los casos inactivos de calibración, en los que el modelo se equivoca más y los puntajes son más altos. Es decir que cada vara mide la dificultad real de su propia clase.

Llevado a umbrales de probabilidad, que es la tabla, y comparado contra la vara única de 0,317: para que ingrese la etiqueta activo, Mondrian exige 0,455, más estricto; para que ingrese inactivo, exige apenas 0,222, bastante más permisivo.

Esto explica qué ocurría con una sola vara: ese 0,317 resultaba demasiado estricto para los inactivos, que quedaban fuera del conjunto cuando debían haber ingresado, y demasiado laxo para los activos, que ingresaban en exceso. El promedio resultaba correcto porque una clase compensaba lo que la otra perdía.

Mondrian ubica cada vara donde corresponde. En la tercera parte se observa el efecto medido.

---

## ¿Se cumple la garantía?

*Diapositivas 32 a 44 · unos 20 minutos.*

### 32. Se parte en tres, no en dos  ·  ~1,5 min

La predicción conforme requiere tres conjuntos de datos, no dos: el de entrenamiento, donde el modelo aprende; el de calibración, del cual se obtiene la vara; y el de prueba, donde se verifica si la promesa se cumple.

El motivo por el cual se necesita el conjunto intermedio es el siguiente. La vara mide cuánto se equivoca el modelo, y si se la calculara con los mismos datos con los que fue entrenado, el modelo ya los conoce y se equivoca poco: los puntajes resultarían artificialmente bajos, la vara demasiado corta, los conjuntos demasiado pequeños y la garantía no se cumpliría. La vara debe medirse sobre datos que el modelo no observó.

Ese es el costo estructural del método: es necesario resignar una porción de los datos que podría haberse empleado para entrenar.

Y sobre esa partición en tres construimos cuatro escenarios, cada uno más exigente que el anterior. Los denominamos la escalera de validación, y constituyen el esqueleto de toda esta parte.

### 33. La escalera: cuatro peldaños  ·  ~1 min

Esta es la escalera, y conviene retener los cuatro peldaños porque todas las tablas que siguen están organizadas de este modo, de izquierda a derecha.

El primero parte las filas al azar, y responde si el método funciona con otra fila de esta misma tabla. Es el escenario más benigno, y aquel en que la intercambiabilidad se cumple por construcción, dado que partir al azar es precisamente lo que la define.

El segundo aparta compuestos enteros: todas las filas de un péptido quedan del mismo lado. Responde si funciona con un péptido que el modelo nunca observó.

El tercero aparta publicaciones enteras, y responde si funciona con un péptido proveniente de otro laboratorio, con otro medio de cultivo y otras cepas, que es la situación real de aplicación.

Y el cuarto hace lo mismo, pero además aparta publicaciones para calibrar. Esa diferencia parece un detalle y resultó ser el hallazgo principal del trabajo.

Respecto de la escala del cómputo: los cuatro peldaños se corrieron con los dos modelos y con los tres métodos, y cada combinación se repitió con 25 particiones. Son 600 resultados, y todas las cifras que siguen son promedios sobre esas 25 particiones.

### 34. Cada peldaño hace lo que promete  ·  ~2,5 min

Esta tabla contabiliza, para cada peldaño, cuántos compuestos y cuántas publicaciones quedan de ambos lados simultáneamente. Muestra medido que cada peldaño hace efectivamente lo que declara, en lugar de que lo afirmemos nosotros.

Primera columna: en el peldaño al azar hay 444 compuestos de ambos lados, es decir que el modelo entrena con un péptido y luego se lo evalúa con ese mismo péptido contra otra bacteria. Es la fuga anticipada en la primera parte. El segundo peldaño aparta compuestos y esa columna pasa a cero; el tercero aparta publicaciones y la columna de publicaciones pasa a cero también.

Corresponde ahora atender a la última columna, que es la que modificó el trabajo: cuántas publicaciones comparten el entrenamiento y la calibración. En los tres primeros peldaños son entre 92 y 121. Nos esforzábamos en separar la prueba mientras calibrábamos con publicaciones que el modelo prácticamente conocía, y la vara proviene precisamente de allí.

El cuarto peldaño lleva esa columna a cero. Lo incorporamos después de una revisión interna del grupo, y fue el cambio más importante que realizamos.

### 35. Cubrir el 90% es trivial si se responde siempre “no sé”  ·  ~1,5 min

Antes de los resultados, la advertencia metodológica más importante del trabajo, porque define cómo deben leerse todas las tablas que siguen.

Medimos dos cantidades, y van siempre juntas. La cobertura: la proporción de casos en que la etiqueta verdadera quedó dentro del conjunto, que es la promesa, con objetivo 0,90. Y el tamaño del conjunto, que aquí se resume en la proporción de casos en que el conjunto contuvo las dos etiquetas, es decir la proporción de "no sé". Ese es el precio.

Van juntas porque la cobertura por sí sola no permite evaluar nada. Un método que responda siempre el conjunto con las dos etiquetas alcanza cobertura 100%: cumple la promesa a la perfección y carece por completo de utilidad, porque nunca se pronuncia. La cobertura resulta fácil de alcanzar si el precio es indiferente.

Y medimos otras dos coberturas, que responden las preguntas dos y tres de la hipótesis: la de dentro de cada clase, y la del 10% mejor ranqueado, que es lo que denominamos el decil superior.

### 36. El modelo malo también llega al 90%  ·  ~2 min

Primer resultado, y es el que confirma la teoría.

Estamos en el peldaño al azar, donde la intercambiabilidad se cumple por construcción, de modo que aquí el método debería funcionar con exactitud. Y así ocurre: la cobertura resulta 0,902 con la logística y 0,903 con el Random Forest, frente a un objetivo de 0,90. Con ambos modelos, exacto.

Las barras azules corresponden a los modelos por sí solos, sin conforme: 0,691 la logística y 0,822 el Random Forest. Esos son sus porcentajes de acierto, muy por debajo del 90% que sus probabilidades sugerían, y esa distancia es la brecha mencionada antes.

El punto central es el siguiente: el modelo de menor desempeño también alcanza el 90%. La logística, que acierta 69 de cada 100, con conforme cubre 90 de cada 100. Y conviene subrayar qué no fue necesario hacer para conseguirlo: no mejoramos el modelo, no lo reentrenamos, no modificamos ningún hiperparámetro. Las probabilidades que ingresan son exactamente las mismas; lo único que cambió es cómo se las convierte en una decisión.

En consecuencia, la predicción conforme no requiere un buen modelo. Requiere un modelo honesto, y honesto significa aquí calibrado contra datos que no observó.

### 37. Un modelo peor paga su error en ambigüedad  ·  ~2 min

El resultado anterior, sin esta diapositiva, quedaría incompleto: ambos modelos alcanzaron el 90%, pero no al mismo precio.

Aquí está la proporción de "no sé" a lo largo de los cuatro peldaños. En el peldaño al azar la logística debe responder "no sé" en el 56% de los casos; el Random Forest, en el 20%. Igual cumplimiento de la promesa, casi el triple de precio.

Esa es la formulación que resume el resultado: un modelo de menor desempeño no pierde validez, paga su error en ambigüedad. La predicción conforme no corrige al modelo deficiente, lo obliga a explicitar esa deficiencia, y se la hace explicitar en forma de conjuntos más amplios.

Obsérvese además cómo crece la proporción de "no sé" al avanzar hacia la derecha, con ambos modelos. Cuanto más exigente el escenario, más ambiguo debe volverse el método para sostener la misma promesa, hasta el 69% de la logística en el último peldaño.

Eso, enunciado en general, es la conclusión del trabajo: la garantía no es gratuita, y su precio se paga en ambigüedad.

### 38. El promedio esconde a la clase minoritaria  ·  ~2,5 min

Segundo resultado, y es el que estuvo a punto de pasar inadvertido.

Atendiendo únicamente a la cobertura global, Mondrian parecía no aportar nada: en el peldaño al azar resulta 0,902 frente a 0,903 del conforme común, una milésima de diferencia. Parecía una complicación sin justificación y estuvimos a punto de retirarlo del trabajo. Hasta que medimos la cobertura dentro de cada clase, que es lo que muestra el gráfico.

Obsérvese el panel izquierdo, conforme con una sola vara, en el peldaño por publicación: cubre el 93% de los activos y el 71% de los inactivos. El promedio de ambos da 0,837 y parece razonable, pero dentro hay una clase a la que el método le falla por veinte puntos.

Lo que ocurría es que, con una sola vara, el método alcanza el promedio apoyándose en la clase mayoritaria: los activos constituyen el 58% de los datos y son los casos más fáciles, el método los cubre en exceso y eso compensa lo que pierde con los inactivos. En el panel derecho, Mondrian empareja: 87,2 y 83,6, y la brecha entre clases pasa de 22 puntos a menos de 4.

Y la lección excede este trabajo: una métrica agregada puede cumplirse mientras dentro hay un subgrupo al que el sistema le falla de manera sistemática. Si no se desagrega, no se detecta.

### 39. La cobertura se cae de 0,903 a 0,837  ·  ~2 min

Tercer resultado, y es el central del trabajo.

Aquí está la cobertura del método conforme a lo largo de los cuatro peldaños, con ambos modelos: la logística en coral, el Random Forest en azul, y la línea punteada es el objetivo de 0,90.

Siguiendo la línea del Random Forest: parte exactamente en 0,903 en el peldaño al azar, desciende levemente por compuesto, a 0,884, y cae a 0,837 al apartar publicaciones enteras. La logística hace lo propio de manera más suave: desciende hasta 0,877.

La lectura inmediata, y la que realizamos nosotros en un primer momento, era la siguiente: cuando el péptido proviene de otro laboratorio, con otro medio de cultivo y otras cepas, la intercambiabilidad se rompe, y rota la intercambiabilidad se pierde la garantía.

Corresponde señalar algo sobre la forma de la caída: desciende a 0,837, no a 0,50. El método se degrada de manera gradual, no abrupta. Es un hallazgo empírico, y resulta relevante porque la teoría allí no promete nada: rota la intercambiabilidad, la cobertura podría haber tomado cualquier valor.

Pero el cuarto punto de ambas líneas, el que vuelve a ascender, nos obligó a revisar la explicación.

### 40. El desvío venía de la calibración  ·  ~3 min

Esta es la diapositiva que concentra el hallazgo principal del trabajo.

Al incorporar el cuarto peldaño —el que aparta publicaciones también para calibrar— la cobertura retornó de 0,837 a 0,901. Retornó por completo, al valor nominal.

La tabla explica el motivo, y conviene leer con detenimiento los dos primeros renglones, que son el error medio del modelo en calibración y en prueba.

En el peldaño 3, el modelo se equivoca 0,257 en calibración y 0,387 en prueba: un 50% menos de error en calibración. La razón es la última columna de la tabla anterior: la calibración estaba compuesta por filas sorteadas de publicaciones que el modelo ya había observado durante el entrenamiento, es decir, casos fáciles para él. La vara se calcula sobre esos casos y resulta 0,618; luego se la aplica al conjunto de prueba, donde el modelo se equivoca mucho más, y la etiqueta verdadera queda fuera con mayor frecuencia de la que correspondería.

En el peldaño 4 ambos errores son 0,393 y 0,390, prácticamente iguales. Eso es lo que significa calibrar correctamente: que el conjunto de calibración represente al de prueba en dificultad. La vara resulta 0,700 y la cobertura 0,901.

La conclusión cambia, entonces: el peldaño 3 no fallaba porque los péptidos provinieran de otro laboratorio, fallaba porque medíamos el error del modelo con los casos en los que menos se equivoca. Y el precio corresponde señalarlo: la proporción de "no sé" asciende del 32% al 53%.

### 41. En el decil superior no está garantizada  ·  ~2,5 min

Cuarto y último resultado, y es el que debimos matizar después de la revisión interna.

La pregunta era la tercera de la hipótesis: la garantía es un promedio sobre todos los candidatos, pero en el laboratorio se sintetizan los mejores. Aquí comparamos, para el Random Forest, la cobertura sobre todos los casos frente a la del 10% mejor ranqueado.

Nuestra primera redacción afirmaba que la cobertura del decil queda por debajo del objetivo, y eso estaba sobreafirmado. Obsérvense las barras verdes de los dos primeros escenarios: 0,967 y 0,956, por encima del 90%. En los casos fáciles el decil superior está mejor cubierto que el promedio, porque son aquellos en los que el modelo está más seguro. Pero en los otros dos resulta 0,882 y 0,878, por debajo. Y la logística, que no figura en este gráfico, no alcanza el objetivo en ninguno de los cuatro: su decil se ubica alrededor de 0,70.

La conclusión correcta, y nos parece mejor que la anterior, es la siguiente: el problema no es que la cobertura del subgrupo sea baja, es que no está garantizada. Con el mismo método, en unos escenarios resulta 0,967 y en otros 0,878, y no hay manera de anticipar en cuál de los dos se está.

Y eso es lo que predice el resultado de imposibilidad de la segunda parte: la garantía marginal no se hereda a los subgrupos.

### 42. El mismo sesgo de selección, tres veces  ·  ~2 min

Esta diapositiva otorga unidad al trabajo, porque los tres hallazgos son en realidad el mismo: tres fugas, en tres lugares distintos del procedimiento, y las tres responden al mismo mecanismo.

La primera no es nuestra: proviene del proyecto doctoral del que surgen los datos. Una búsqueda de hiperparámetros que, medida sin anidar, aparentaba una ganancia de dos puntos de AUC; medida correctamente, no aportaba nada. Esos dos puntos eran el premio por haber elegido los hiperparámetros observando los mismos datos con los que luego se los evaluaba.

La segunda la detectó una revisión interna del grupo. Estandarizábamos los descriptores con la media y el desvío de la tabla completa, antes de partir en entrenamiento y prueba, lo que filtra información del conjunto de prueba hacia el ajuste. La corregimos y medimos el efecto: aparece en el tercer decimal. Pequeño, pero real.

La tercera es la que acabamos de ver, y es la que modificó la conclusión principal.

Las tres presentan la misma forma: una parte del procedimiento observa datos que luego se emplean para evaluarlo, y el resultado mejora de manera artificial. Que es, en definitiva, el mismo problema que la predicción conforme resuelve en el nivel de la predicción individual.

### 43. El 97% de la variabilidad viene de cómo se parte  ·  ~2 min

Una nota metodológica que vale la pena, porque pocos trabajos la incluyen y a nosotros nos modificó una conclusión.

Cada escenario se corrió 25 veces, con particiones distintas. Una sola corrida no alcanza, porque una partición es un sorteo: qué filas quedan en entrenamiento, cuáles en calibración y cuáles en prueba modifica el resultado.

Obsérvense los rangos de la tabla. El peldaño por publicación va de 0,769 a 0,889 según la partición; el cuarto, de 0,830 a 0,951. Y se superponen: una sola corrida del peldaño 3 puede dar 0,889 y una del 4 puede dar 0,830, y con esas dos corridas se habría concluido exactamente lo contrario de lo correcto. Y no es hipotético: la primera partición que corrimos del cuarto peldaño dio 0,830.

Medimos también de dónde proviene esa variabilidad, porque intervienen dos fuentes de azar: cómo se parten los datos y el azar interno del Random Forest. Fijando la partición y variando únicamente la semilla del bosque, la cobertura se desplaza dos puntos; variando la partición, se desplaza doce. En términos de varianza, la partición explica el 97%. De allí la consecuencia práctica: conviene invertir el cómputo en más particiones.

### 44. Qué nos llevamos  ·  ~2 min

Cerramos con cuatro conclusiones.

La primera es que la garantía se verifica. Donde la intercambiabilidad vale, la cobertura observada fue 0,903 frente a un objetivo nominal de 0,90. No es una aproximación razonable: es el valor esperado. Y vale sin suponer ninguna distribución y con la muestra disponible.

La segunda es la que más nos sorprendió: la predicción conforme no requiere un buen modelo. El que acierta 69 de cada 100 alcanza la misma cobertura que el que acierta 82. Lo que requiere es un modelo honesto, calibrado contra datos que no observó.

La tercera es el precio, la contracara de la segunda. Cada garantía adicional cuesta conjuntos más amplios: pasar de cobertura en promedio a cobertura por clase incrementa la proporción de "no sé". No existe forma de obtener una garantía más fuerte sin pagarla, y el trabajo lo muestra medido en cada paso.

Y la cuarta es la lección más transferible. En tres ocasiones atribuimos a las características del problema un desvío que provenía de nuestro procedimiento de evaluación. El supuesto del método es exigente, pero bastante menos exigente que la disciplina necesaria para verificarlo sin sesgar el resultado de manera inadvertida.
