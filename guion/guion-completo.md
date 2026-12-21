# Guion completo

*40 diapositivas · 8517 palabras · unos 66 minutos hablados a 130 palabras por minuto.*

Esto es lo que se dice encima de cada diapositiva. No hace falta leerlo literal: es el punteo de lo que tiene que quedar dicho, en orden.

---

## Apertura

*Diapositivas 2 a 4 · unos 6 minutos.*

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

---

## El problema y el enfoque GLM

*Diapositivas 6 a 17 · unos 18 minutos.*

### 6. Los datos: 8.193 ensayos de DBAASP  ·  ~1,5 min

Los datos salen de DBAASP, que es la base pública de péptidos antimicrobianos, en su versión 4. De ahí leemos una vista ya construida que trae 8.193 ensayos crudos.

Cada fila trae la secuencia del péptido, su estructura química completa en formato SMILES, la bacteria contra la que se lo probó, la cepa, el medio de cultivo, la publicación de donde salió el dato y el resultado, que es el MIC medido.

El MIC es la concentración mínima que inhibe el crecimiento de la bacteria. Cuanto más bajo el MIC, más potente el péptido, porque hace falta menos cantidad para frenarla.

De ahí sale la etiqueta, y sale con un umbral: consideramos activo al péptido que inhibe a 32 microgramos por mililitro o menos, que es el umbral habitual en la literatura del área. Es decir que el problema queda planteado como una clasificación binaria, activo o inactivo, y esas son las dos etiquetas que van a aparecer en todo el resto del trabajo.

### 7. Así es uno de los candidatos: RRRR con cola C14  ·  ~1 min

Para que no quede en abstracto, este es un compuesto real de la base, y sirve para ver en concreto las dos propiedades que mencioné al principio.

Es un tetrapéptido de cuatro argininas. A la izquierda está la cola lipídica de catorce carbonos: esa es la parte hidrofóbica, la que se inserta entre los lípidos de la membrana. Las cuatro ramas con nitrógenos en azul son los grupos guanidinio de las argininas, que a pH fisiológico están cargados positivamente: esa es la parte cargada, la que lo atrae hacia la membrana bacteriana, que es negativa. Una cara hidrofóbica y una cara positiva, que es exactamente el diseño que describí recién. El extremo C está amidado, lo que le suma media carga positiva más.

Pesa 852 y tiene sesenta átomos pesados. En la base figura como activo contra Staphylococcus epidermidis.

Esto importa para entender qué mira el modelo, porque los catorce descriptores que usamos son justamente medidas de estas propiedades: cuánta carga positiva tiene, cuán larga es la cola, cuán hidrofóbico es en conjunto.

### 8. Una fila es un ensayo, no un péptido  ·  ~1,5 min

Hay acá un detalle que parece menor y que termina explicando buena parte del trabajo.

Una fila no es un péptido: es un ensayo. Un péptido probado contra una bacteria, en una cepa, reportado en una publicación. Y como un mismo péptido se prueba contra varias bacterias, el mismo péptido aparece en varias filas.

Al final de la limpieza quedan 3.185 filas y solo 790 compuestos distintos. O sea que cada compuesto aparece, en promedio, cuatro veces.

Esto importa por lo siguiente. Para validar un modelo uno parte los datos en dos y evalúa con la parte que el modelo no vio. Pero si se parten estas filas al azar, el mismo péptido cae de los dos lados: el modelo entrena con él contra una bacteria y después se lo evalúa con el mismo péptido contra otra. No es un dato nuevo, es casi el mismo dato, y eso infla cualquier medición de desempeño.

Y es exactamente lo que pone en duda el supuesto de la predicción conforme, por razones que van a quedar claras en la segunda parte. Conviene retener los dos números: 3.185 filas, 790 compuestos.

### 9. De 8.193 a 3.185: se va el 61%  ·  ~2 min

Este es el embudo de la preparación de los datos. Está resuelto en un único script de Python y queda registrado en un reporte, etapa por etapa, con cuántas filas entran y cuántas salen de cada una.

De las ocho etapas, las dos que más filas descartan son los duplicados y lo que llamamos el panel de bacterias, que es quedarnos solo con nueve especies; el porqué de ese recorte es el tema de dos diapositivas más adelante.

Los duplicados se llevan el 28%, y ahí hubo que tomar una decisión de criterio. Dos filas cuentan como la misma medición si coinciden en secuencia, especie y terminales, pero deliberadamente no les exigimos coincidir en la cepa, porque la decisión que se quiere tomar es si el compuesto sirve contra E. coli, no contra una cepa puntual de E. coli.

La cepa sí la usamos para resolver las contradicciones. De 1.174 claves repetidas, 224 tenían etiquetas contradictorias, es decir, la misma clave aparecía como activa en una fila y como inactiva en otra. Y el 62% de esas tenía cepas distintas de cada lado. Eso no es desacuerdo entre laboratorios: es variabilidad biológica real, y la clave la estaba borrando.

Entonces la regla quedó en dos niveles: conservadora adentro de una misma cepa, y activa contra la especie si alguna cepa fue inhibida. Vale aclarar con qué comparamos esto: antes la contradicción se resolvía según el orden en que la base devolvía las filas, o sea, de manera arbitraria.

### 10. Un GLM son tres piezas  ·  ~1,5 min

Un modelo lineal generalizado se arma con tres componentes. El aleatorio dice de qué familia de distribuciones viene la respuesta; el sistemático es el predictor lineal de siempre, los betas por las equis; y el enlace es la función que conecta la media de la respuesta con ese predictor.

La familia es la exponencial de dispersión, que es la expresión que está en pantalla. Lo que importa no es la fórmula en sí, sino que cualquier distribución que se pueda escribir de esa forma hereda dos resultados: la esperanza es la derivada primera de b, y la varianza es el parámetro de dispersión multiplicado por la derivada segunda. Es decir que la varianza queda escrita como una escala por una función de la media.

Por eso el GLM es un marco y no una colección de modelos sueltos: una demostración hecha una sola vez sobre esa forma vale después para la normal, la Bernoulli, la Poisson y la Gamma.

Queda contestar por qué no alcanzaba con una regresión lineal común, dado que nuestra respuesta es binaria. Por dos motivos. Uno, que una recta no está acotada y puede predecir una probabilidad de 1,3, que no significa nada. Y dos, que la regresión lineal supone varianza constante, y en una variable binaria la varianza es p por uno menos p, o sea que depende de la media: es máxima cerca de 0,5 y chica cerca de los extremos.

### 11. La regresión logística es un GLM  ·  ~1,5 min

Acá lo verificamos para nuestro caso. Se toma la densidad de una Bernoulli, se la reescribe como exponencial del logaritmo, y lo que queda es exactamente la forma de la familia que vimos en la diapositiva anterior. Identificando término por término: el parámetro natural resulta ser el logit de pi, la función b es el logaritmo de uno más e a la theta, y el parámetro de dispersión vale uno.

Esto contesta una pregunta que nos hicimos varias veces en el grupo. La regresión logística no se parece a un GLM ni es un caso análogo: es un GLM, y esta derivación es la que lo demuestra.

De paso sale que el enlace canónico es el logit, que es el que usamos. Canónico quiere decir que el enlace coincide con el parámetro natural, y usarlo trae tres consecuencias: el producto x traspuesta por y es un estadístico suficiente para beta, la información observada coincide con la esperada, y la log-verosimilitud resulta cóncava. Esa última es la que nos va a importar: si es cóncava hay un único máximo, sin óptimos locales, y por lo tanto si el máximo existe, se lo encuentra. Ese "si existe" va a ser importante dos diapositivas más adelante.

### 12. Se estima con IRLS  ·  ~1 min

A diferencia de la regresión lineal, acá no hay solución cerrada: no existe una fórmula que despeje beta, porque las ecuaciones de verosimilitud son no lineales en beta. Hay que resolverlas iterando.

El algoritmo se llama mínimos cuadrados ponderados iterados, y la idea es simple: en cada paso resuelve una regresión lineal ponderada común, con unos pesos y una respuesta de trabajo que se recalculan a partir de la estimación del paso anterior. Se repite hasta que los coeficientes dejan de moverse.

Formalmente es Newton-Raphson aplicado a este problema y, cuando el enlace es el canónico, coincide con el scoring de Fisher, precisamente porque la información observada es igual a la esperada, que era una de las tres consecuencias que vimos recién.

En nuestros datos converge en cuatro iteraciones.

### 13. Qué te da el GLM que un bosque no  ·  ~1,5 min

Acá está lo que aporta el GLM y un modelo de caja negra no puede aportar.

Primero, cada coeficiente se interpreta: e elevado a beta es el odds ratio, o sea el factor por el que se multiplica la chance de que el péptido sea activo cuando ese descriptor sube una unidad. Para un proyecto que busca entender qué propiedades fisicoquímicas gobiernan la actividad, eso no es un extra: es el objetivo del proyecto.

Y segundo, de la teoría asintótica general de la familia exponencial, no de algo propio de la logística, sale que el estimador es asintóticamente normal. De ahí se desprende toda la inferencia: los errores estándar, los intervalos de confianza, los test de Wald y la devianza.

Para comparar usamos un Random Forest, que es el segundo modelo del trabajo y que presentamos con detalle en unas diapositivas. Predice bastante mejor que la logística en nuestros datos, acierta el 82% de las veces contra el 69%, y sin embargo no puede decir nada de todo lo anterior: no tiene coeficientes que interpretar ni distribución asintótica de la cual sacar un intervalo. Esa es, en una frase, la diferencia entre un modelo estadístico y un predictor.

### 14. Cuando el máximo no existe: separación  ·  ~2 min

Esta es la parte del trabajo que más nos enseñó.

Dijimos que la log-verosimilitud es cóncava, así que si el máximo existe es único. El problema está en ese "si existe", y conviene verlo con un caso concreto.

Supongan una bacteria que aparece en una sola fila de la tabla, y que en esa fila el péptido resultó activo. Como la especie entra al modelo como variable, el modelo tiene que estimarle un coeficiente. Si le pone 1, predice 0,80 para ese caso y acierta. Si le pone 5, predice 0,98 y acierta más. Si le pone 20, predice prácticamente 1 y acierta todavía más.

Y nada lo detiene, porque no hay ninguna otra fila de esa bacteria que haya dado inactiva y que penalice la exageración. La verosimilitud sigue mejorando a medida que el coeficiente crece, así que el coeficiente crece sin límite.

Eso se llama separación, está caracterizado por Albert y Anderson en 1984, y la consecuencia es fuerte: el estimador de máxima verosimilitud no existe. No es que el algoritmo falle ni que converja mal; es que la pregunta por el efecto de esa bacteria no tiene respuesta dentro de esos datos.

### 15. Con 151 especies el GLM no se podía estimar  ·  ~1,5 min

Y esto no es un ejemplo de manual: nos pasó.

Nuestra primera versión usaba las 151 especies de bacterias que trae la base, cada una como categoría, y el GLM no se pudo estimar. Los síntomas son los de la tabla: 93 coeficientes pasaron de 10 en valor absoluto, que en escala logit equivale a un odds ratio de 22.000, un número sin sentido biológico. Y 306 probabilidades ajustadas quedaron pegadas a cero o a uno.

La causa está en las dos primeras filas de la tabla, y es la separación de la diapositiva anterior: 46 especies aparecían una sola vez, y 93 tenían una sola clase observada, es decir, todas sus filas activas o todas inactivas.

Lo que hicimos fue recortar al panel de nueve bacterias, que son las de la tabla 1 del manuscrito y las que efectivamente se usan para decidir si un candidato sirve. Con ese recorte todas las columnas de síntomas pasaron a cero: el modelo converge en cuatro iteraciones y el coeficiente más grande es 4,15, que ya es un valor interpretable.

### 16. El bosque ajustó las 151 sin avisar nada  ·  ~1,5 min

Y acá está la conclusión de la primera parte, que para nosotros fue lo más interesante.

Con esas mismas 151 especies, el Random Forest ajustó sin producir ningún error ni ninguna advertencia. Devolvió números de apariencia perfectamente normal, construidos sobre la misma información insuficiente, solo que ahora el problema quedaba invisible.

La lectura es esta: los datos no estaban mal. El diseño era demasiado ambicioso para los datos que teníamos. Preguntar por el efecto de 46 especies medidas una sola vez no es una pregunta contestable, y no lo es para ningún método.

Pero de los dos modelos, el único que lo avisó fue el GLM. La fragilidad del modelo paramétrico funcionó como diagnóstico del diseño: al no poder estimarse, nos obligó a mirar qué le estábamos pidiendo. El bosque nos habría dejado seguir adelante sin enterarnos.

### 17. Todo se corrió con los dos modelos  ·  ~1,5 min

Antes de pasar a la segunda parte, esta diapositiva fija algo que vale para todo lo que sigue: usamos dos modelos, y absolutamente todos los resultados están calculados dos veces, una con cada uno.

El primero es la regresión logística, que es el GLM del que veníamos hablando: Bernoulli con enlace logit. El segundo es un Random Forest de 300 árboles, sin ajuste de hiperparámetros. En el escenario más benigno de los que veremos en la tercera parte, el que parte las filas al azar, la logística acierta el 69% de las veces y el bosque el 82%.

Y por qué dos. Por dos razones.

La primera es que a la predicción conforme le da lo mismo cuál de los dos se le pase: toma cualquier puntaje que salga de cualquier modelo y la garantía se sostiene igual. Esa es justamente la propiedad que queremos poner a prueba, y la única manera de ponerla a prueba es darle un modelo bueno y uno malo y ver si con los dos cumple. Por eso incluimos a propósito al menos preciso de los dos: la gracia es que la logística, que acierta 69 de cada 100, llegue a la misma garantía que el bosque.

La segunda es sobre los hiperparámetros, que no ajustamos, y no fue por comodidad. Medida correctamente, con validación anidada, la búsqueda de hiperparámetros mueve el AUC dos milésimas. Medida sin anidar, parecía ganar dos puntos. Esa diferencia entre lo que parecía ganar y lo que ganaba es el primero de los tres sesgos de selección que aparecen en la tercera parte.

---

## La predicción conforme

*Diapositivas 19 a 30 · unos 19 minutos.*

### 19. “El modelo dice 0,9” no es “hay 90% de chance”  ·  ~1 min

Arrancamos la segunda parte volviendo a la pregunta del principio, ahora con números nuestros.

La regresión logística, si uno se queda con la etiqueta más probable, acierta el 69% de las veces. Pero sus probabilidades sugieren bastante más que eso: el modelo reparte valores como 0,9 y 0,95 con mucha frecuencia. Si esas probabilidades fueran literales, debería acertar mucho más seguido de lo que acierta.

Esa es la brecha que hay que tener presente. "El modelo dice 0,9" y "hay 90% de probabilidad de que sea activo" son dos afirmaciones distintas, y ninguna de las dos implica la otra. Un modelo puede ordenar bien los candidatos, es decir, poner a los buenos arriba, y al mismo tiempo tener las probabilidades mal calibradas.

La predicción conforme ataca exactamente ese problema, y lo hace sin tocar el modelo: no lo reentrena ni le cambia nada. Trabaja con las probabilidades que el modelo ya produjo.

### 20. La idea: un conjunto, no una etiqueta  ·  ~1,5 min

El cambio de perspectiva del método es este: en lugar de devolver una etiqueta, devuelve un conjunto de etiquetas.

Como nuestras etiquetas son dos, hay tres resultados posibles. Si el conjunto trae una sola etiqueta, el método se está comprometiendo con esa respuesta. Si trae las dos, está diciendo que no tiene evidencia suficiente para descartar ninguna de las dos: es un "no sé" explícito. Y si vuelve vacío, está diciendo algo más fuerte todavía, que es que el caso no se parece a nada de lo que vio.

Lo interesante del diseño es dónde queda la incertidumbre. No se comunica con un número al costado, que uno puede mirar o no mirar, sino con el tamaño del conjunto, que es la respuesta misma. Cuando el método no tiene información suficiente, no le queda otra que agrandar el conjunto, y eso se ve.

Y la promesa es sobre el conjunto, no sobre la etiqueta: la etiqueta verdadera cae adentro del conjunto el 90% de las veces. Esa proporción es lo que llamamos cobertura, y es lo que vamos a medir en toda la tercera parte.

### 21. Intercambiabilidad: el único supuesto  ·  ~2 min

Este es el supuesto del método, y es el único que pide.

Intercambiable quiere decir lo siguiente: si uno permuta el orden de los datos, la distribución conjunta no cambia. Dicho de otro modo, ninguna observación ocupa un lugar privilegiado; no hay una que sea "la primera" ni una que venga de un lugar distinto de las demás.

Dos precisiones sobre esto.

La primera es que no es lo mismo que independencia, y es estrictamente más débil. Todo conjunto de datos independientes e idénticamente distribuidos es intercambiable, pero al revés no vale: los datos pueden estar correlacionados entre sí y seguir siendo intercambiables, siempre que ninguno sea especial. Es decir que el método pide menos de lo que pide la estadística habitual.

La segunda es que es el único supuesto, y conviene enumerar lo que no pide. No pide normalidad, no pide un tamaño mínimo de muestra y, sobre todo, no pide que el modelo esté bien especificado. El modelo puede ser malo y la garantía se sostiene igual. Eso suena demasiado bueno para ser cierto, así que en la tercera parte lo medimos.

### 22. El puntaje de disconformidad  ·  ~1,5 min

La pieza que sigue es el puntaje de disconformidad, que es una medida de cuán raro le resulta al modelo un par formado por un caso y una etiqueta.

Hay muchas formas de definirlo; nosotros usamos la más simple, que está en pantalla: uno menos la probabilidad que el modelo le asignó a la etiqueta verdadera. Dos ejemplos. Si el modelo dijo activo con 0,95 y el caso era efectivamente activo, el puntaje da 0,05, muy bajo, porque el modelo acertó con confianza. Si dijo activo con 0,20 y el caso era activo, el puntaje da 0,80, muy alto, porque el modelo se equivocó feo. Puntaje alto significa, entonces, que al modelo ese caso le resultó raro.

Hay que notar una cosa: el puntaje usa la etiqueta verdadera, así que solo se puede calcular donde la etiqueta se conoce. Esa es la razón por la que el método va a necesitar un conjunto de datos aparte, con etiquetas conocidas, que es el conjunto de calibración.

Y un punto importante: la elección del puntaje no afecta la validez de la garantía. Cualquier función sirve, y la cobertura del 90% se cumple igual. Lo que sí cambia según el puntaje es la eficiencia, o sea cuán chicos salen los conjuntos, que es otra manera de decir cuán útil es el resultado.

### 23. La vara: ordenás los puntajes y cortás  ·  ~2 min

Ahora, cómo se decide qué etiquetas entran al conjunto. Hace falta un umbral, y a ese umbral lo venimos llamando la vara.

El procedimiento es el del dibujo: se calculan los puntajes de todos los casos de calibración, se los ordena de menor a mayor, y se toma el que está en la posición k. Ese valor es la vara. La idea es que la vara queda por encima del 90% de los puntajes de calibración, es decir, por encima de casi todos los casos salvo los más raros.

El detalle más fino del método está en esa k, y es lo que está marcado en la diapositiva: no es n por 0,90, sino n más uno por 0,90.

Ese más uno corresponde al caso nuevo, al que todavía no vimos. El razonamiento es que en realidad no tenemos n puntajes sino n más uno: los n de calibración más el del caso que estamos por clasificar, que existe aunque no lo conozcamos. El cuantil se toma sobre esa población de n más uno.

Eso es lo que hace que la garantía valga con la muestra que uno tiene y no solo en el límite. Sin el más uno tendríamos el cuantil empírico de siempre, y la cobertura sería asintótica, es decir, cierta solo cuando n tiende a infinito. Con el más uno vale para cualquier n. Es una corrección mínima que cambia la naturaleza del teorema.

Y trae un piso aritmético, que es la otra tarjeta: si hay menos de nueve puntos de calibración, la posición k que habría que elegir se pasa del último puntaje disponible y no existe ninguna vara válida. Con un 90% pedido hacen falta al menos nueve puntos. Esto, que parece una curiosidad, nos va a aparecer más adelante.

### 24. Por qué funciona: contar posiciones  ·  ~2 min

Este es el teorema, y lo sorprendente es que la demostración es simple. No hace falta la fórmula para seguirla; el dibujo alcanza.

Si los n más uno puntajes son intercambiables, entonces al ordenarlos de menor a mayor el puntaje del caso nuevo tiene la misma probabilidad de caer en cualquiera de las n más uno posiciones. Y eso es exactamente lo que dice la intercambiabilidad: como ninguna observación es especial, no hay razón para que el caso nuevo prefiera una posición sobre otra. Cada posición tiene probabilidad uno sobre n más uno.

De ahí sale todo. Si elegimos k de manera que arriba queden el 10% de las posiciones, la probabilidad de que el caso nuevo caiga por encima de la vara es a lo sumo ese 10%. Y caer por encima de la vara es, por cómo armamos el conjunto, exactamente lo mismo que la etiqueta verdadera quede afuera. Entonces la verdad queda afuera a lo sumo el 10% de las veces, que es la cobertura del 90% que prometíamos.

Hay además una cota por arriba: si no hay empates entre los puntajes, la cobertura tampoco se pasa de uno menos alfa más uno sobre n más uno. O sea que el método no sobrecubre: da aproximadamente lo que uno le pidió, no de más. Con nuestros 717 casos de calibración, eso significa que la cobertura queda entre 0,900 y 0,901.

Lo que conviene llevarse es que esta demostración es combinatoria: consiste en contar posiciones. No aparece ninguna distribución en ningún lado, y por eso la garantía vale sea cual sea la distribución de los datos.

### 25. La vara sobre nuestros datos: q = 0,683  ·  ~1,5 min

Acá está el método aplicado a nuestros datos, con los números a la vista, para que no quede en abstracto.

En esta partición el conjunto de calibración tiene 717 casos, así que tenemos 717 puntajes. La k se calcula como dijimos, 718 por 0,90 redondeado para arriba, y da 647. Entonces se ordenan los 717 puntajes de menor a mayor y se mira cuál quedó en la posición 647. Ese valor es 0,683, y esa es la vara.

Como el puntaje era uno menos la probabilidad de la etiqueta verdadera, la vara se traduce enseguida a un umbral de probabilidad: uno menos 0,683 da 0,317.

Y con eso la regla de decisión queda muy simple, que es la ventaja del método: toda etiqueta a la que el modelo le asigne probabilidad mayor o igual a 0,317 entra al conjunto.

Una observación sobre la tira de números de arriba: los puntajes alrededor de la posición 647 están muy juntos entre sí, entre 0,670 y 0,691. Eso quiere decir que el cuantil es estable, es decir, que si la partición hubiera caído un poco distinta la vara habría dado casi lo mismo.

### 26. Una etiqueta entra si supera 0,317  ·  ~1,5 min

Así se aplica esa regla, caso por caso. La tabla tiene cuatro ejemplos.

Los dos primeros son los fáciles: el modelo está muy seguro, le da 0,917 a una etiqueta y 0,083 a la otra, así que una sola supera el umbral y el conjunto trae una sola etiqueta. Ahí el método se compromete, igual que haría el modelo solo.

El tercero es el interesante, y explica de dónde sale el precio del método. El modelo le da 0,678 a activo. Si uno siguiera solo al modelo, la respuesta sería activo y listo. Pero la probabilidad de inactivo es 0,322, y el umbral es 0,317: por cinco milésimas, inactivo también entra. El conjunto trae las dos etiquetas.

El cuarto es el mismo fenómeno pero sin sutileza: el modelo da 0,513 contra 0,487, casi no opina, y las dos etiquetas entran cómodamente.

Esos dos últimos son los casos de "no sé". Y todos los "no sé" del método tienen esa forma: el modelo tenía una opinión, pero no lo bastante firme como para que la vara le permitiera descartar la otra etiqueta. Cuán seguido pasa esto depende del modelo y del escenario, y es justamente lo que vamos a medir en la tercera parte: va desde el 20% de los casos hasta casi el 70%.

### 27. Cuidado con qué quiere decir ese 90%  ·  ~2 min

Esta diapositiva está por una razón concreta: señala el error de comunicación más fácil de cometer con este método, y nosotros lo cometimos en la primera versión del trabajo.

La garantía es marginal. Quiere decir que si uno repite el procedimiento sobre muchos casos nuevos, en promedio el 90% de los conjuntos va a contener la etiqueta verdadera. Es una afirmación sobre la frecuencia a lo largo de muchos casos.

Lo que no quiere decir es que para este péptido en particular haya un 90% de probabilidad de que la respuesta sea la que indica el conjunto. Esa sería una afirmación sobre un caso individual, y el método no la hace. La diferencia importa porque en el laboratorio uno mira un candidato por vez, no un promedio.

Nosotros teníamos esa segunda lectura escrita en las tablas y la sacamos. Un conjunto que trae solo activo no significa "activo con 90% de confianza"; significa "este caso cayó del lado en que el método se compromete". Es una afirmación más modesta, y es la que realmente se puede sostener.

### 28. La cobertura condicional es imposible  ·  ~2 min

Acá está el límite teórico del método, que conviene conocer para no pedirle lo que no puede dar.

Lo que uno querría es cobertura condicional: que el 90% se cumpla para cada péptido concreto, no en promedio. Es decir, mirar un candidato y saber que para él, específicamente, la garantía rige. Eso sería muchísimo más útil.

Y resulta que es imposible. Hay una serie de resultados —Vovk en 2012, Lei y Wasserman en 2014, Foygel Barber y coautores en 2021— que muestran que, sin suponer nada sobre la distribución, cualquier método que tenga cobertura condicional válida tiene que producir intervalos de longitud infinita, o sea, inútiles. No es una limitación de la predicción conforme ni algo que se vaya a resolver con un método mejor: es un resultado de imposibilidad sobre el problema.

Lo que sí se puede conseguir es algo intermedio: cobertura condicional a grupos. Es decir, garantizar el 90% adentro de cada grupo, con una condición, que los grupos se definan de antemano y no después de mirar los datos. Esa es la idea de Mondrian, que viene en la diapositiva siguiente.

Y es también el motivo por el que la tercera pregunta del trabajo, la de los mejores candidatos, es una pregunta legítima y no una trivialidad: nada garantiza de entrada que la cobertura se cumpla ahí adentro.

### 29. Mondrian: una vara por clase  ·  ~1,5 min

Mondrian es la variante del método que reparte la garantía por grupos. Nosotros usamos como grupo la clase, es decir, activo por un lado e inactivo por el otro.

El procedimiento es el mismo de antes, con una vuelta más: en vez de calcular una vara con todos los casos de calibración, para cada clase se filtran los casos de calibración de esa clase, se calcula el cuantil solo con ellos, y queda una vara propia por clase. Después, al clasificar, a cada etiqueta candidata se le aplica la vara de su clase.

Lo que se gana es una garantía más fuerte: 90% adentro de cada clase, en lugar de 90% en promedio. Es más fuerte porque ya no puede pasar que una clase compense a la otra.

Y hay un caso límite que conviene mencionar, que es donde reaparece el piso de los nueve puntos. Si una clase no tiene suficientes datos de calibración —menos de nueve— no hay vara posible para ella, y entonces esa etiqueta entra siempre al conjunto. Que es la decisión correcta: lo contrario, dejarla afuera, sería afirmar algo que los datos no permiten sostener.

### 30. La vara única era injusta con los inactivos  ·  ~2 min

Acá se ve el mecanismo completo, y se ve con dos números.

Con Mondrian, la vara de los activos da 0,545 y la de los inactivos 0,778. La de los inactivos es más alta porque se calcula solo con los casos inactivos de calibración, y en esos casos el modelo se equivoca más, así que sus puntajes son más altos. Es decir que cada vara mide la dificultad real de su propia clase.

Llevado a umbrales de probabilidad, que es la tabla, y comparando contra la vara única de 0,317: para que entre la etiqueta activo, Mondrian exige 0,455, bastante más exigente. Para que entre inactivo, exige apenas 0,222, bastante más permisivo.

Y ahí se entiende qué pasaba con una sola vara: ese 0,317 era demasiado exigente para los inactivos, que entonces se quedaban afuera del conjunto cuando deberían haber entrado, y demasiado laxo para los activos, que entraban de más. El promedio daba bien porque una clase compensaba exactamente lo que la otra perdía.

Mondrian pone cada vara donde corresponde. En la tercera parte vemos cuánto cambia eso, medido.

---

## ¿Se cumple la garantía?

*Diapositivas 32 a 44 · unos 22 minutos.*

### 32. Se parte en tres, no en dos  ·  ~1,5 min

Lo primero de la tercera parte es una consecuencia práctica del método: la predicción conforme necesita tres conjuntos de datos, no dos. El de entrenamiento, donde el modelo aprende; el de calibración, de donde sale la vara; y el de prueba, donde se verifica si la promesa se cumple.

Por qué hace falta el del medio. Porque la vara mide cuánto se equivoca el modelo, y si se la calculara con los mismos datos con los que se entrenó, el modelo ya los conoce y se equivoca poco. Los puntajes saldrían artificialmente bajos, la vara saldría demasiado corta, los conjuntos demasiado chicos, y la garantía no se cumpliría. La vara tiene que medirse sobre datos que el modelo no vio.

Ese es el costo estructural del método: hay que resignar una porción de los datos que podría haberse usado para entrenar. En nuestro caso, un 20% del total.

Y sobre esa partición en tres armamos cuatro escenarios, cada uno más exigente que el anterior. Les decimos la escalera de validación, y es el esqueleto de toda esta parte.

### 33. La escalera: cuatro peldaños  ·  ~1 min

Esta es la escalera, y conviene retener los cuatro peldaños porque todas las tablas que siguen están organizadas así, de izquierda a derecha.

El primer peldaño parte las filas al azar, y contesta si el método funciona con otra fila de esta misma tabla. Es el escenario más benigno, y es donde la intercambiabilidad se cumple por construcción, porque partir al azar es justamente lo que la define.

El segundo aparta compuestos enteros: todas las filas de un péptido van al mismo lado. Contesta si funciona con un péptido que el modelo nunca vio.

El tercero aparta publicaciones enteras. Contesta si funciona con un péptido que viene de otro laboratorio, medido con otro medio de cultivo y contra otras cepas, que es la situación real cuando uno quiere usar el modelo.

Y el cuarto hace lo mismo que el tercero pero además aparta publicaciones para calibrar. La diferencia entre el tercero y el cuarto parece un detalle y resultó ser el hallazgo principal del trabajo.

Dos cosas sobre la escala del cómputo. Los cuatro peldaños se corrieron con los dos modelos y con los tres métodos —el modelo solo, conforme y Mondrian—, y cada combinación se repitió con 25 particiones distintas. Son 600 resultados, y todas las cifras que siguen son promedios sobre esas 25 particiones.

### 34. Cada peldaño hace lo que promete  ·  ~2,5 min

Esta tabla cuenta, para cada peldaño, cuántos compuestos y cuántas publicaciones quedan de los dos lados a la vez. Es de las más informativas del trabajo, porque muestra medido que cada peldaño hace efectivamente lo que dice hacer, en lugar de que lo digamos nosotros.

Primera columna. En el peldaño al azar hay 444 compuestos que están de los dos lados: el modelo entrena con un péptido y después se lo evalúa con ese mismo péptido contra otra bacteria. Es la fuga que anticipamos en la primera parte.

El segundo peldaño aparta compuestos, y esa columna pasa a cero, como corresponde. El tercero aparta publicaciones, y la columna de publicaciones pasa a cero también.

Ahora, la última columna, que es la que cambió el trabajo. Mide cuántas publicaciones comparten el entrenamiento y la calibración. En los tres primeros peldaños son entre 92 y 121: nos esforzábamos en separar la prueba, mientras calibrábamos con datos de publicaciones que el modelo prácticamente conocía. Y la vara sale justamente de ahí, del conjunto de calibración.

El cuarto peldaño lleva esa columna a cero. Lo agregamos después de una revisión interna del grupo, y fue el cambio más importante que hicimos.

### 35. Cubrir el 90% es trivial si contestás siempre “no sé”  ·  ~1,5 min

Antes de los resultados, la advertencia metodológica más importante del trabajo, porque define cómo hay que leer todas las tablas que siguen.

Medimos dos cosas, y van siempre juntas. La primera es la cobertura: la proporción de casos en que la etiqueta verdadera quedó adentro del conjunto. Esa es la promesa, y el objetivo es 0,90. La segunda es el tamaño del conjunto, que en nuestro caso se resume en la proporción de casos en que el conjunto trajo las dos etiquetas, o sea la proporción de "no sé". Ese es el precio.

Hay que leerlas juntas siempre, porque la cobertura sola no permite evaluar nada. Un método que conteste siempre el conjunto con las dos etiquetas tiene cobertura 100%: cumple la promesa a la perfección y no sirve para nada, porque nunca dice nada. La cobertura es fácil de conseguir si a uno no le importa el precio.

Por eso en todas nuestras tablas la cobertura y la proporción de "no sé" aparecen una al lado de la otra. Un 0,90 sin el tamaño al lado es media información.

Y medimos además otras dos coberturas, que son las que contestan las preguntas dos y tres de la hipótesis: la cobertura adentro de cada clase, y la cobertura adentro del 10% mejor ranqueado, que es lo que llamamos el decil superior.

### 36. El modelo malo también llega al 90%  ·  ~2 min

Primer resultado, y es el que confirma la teoría.

Estamos en el peldaño al azar, donde la intercambiabilidad se cumple por construcción, así que acá el método debería funcionar exactamente. Y funciona: la predicción conforme da 0,902 con la logística y 0,903 con el bosque, contra un objetivo de 0,90. Con los dos modelos, exacto.

Las barras azules son los modelos solos, sin conforme: 0,691 la logística y 0,822 el bosque. Esos son sus porcentajes de acierto, y están muy por debajo del 90% que sus probabilidades sugerían. Esa distancia entre la barra azul y la verde es la brecha de la que hablábamos en la segunda parte.

El punto fuerte es este: el modelo malo también llega al 90%. La logística, que acierta 69 de cada 100, con conforme cubre 90 de cada 100. Y hay que subrayar qué no hicimos para conseguirlo: no mejoramos el modelo, no lo reentrenamos, no le cambiamos un solo hiperparámetro. Las probabilidades que entran son exactamente las mismas. Lo único que cambió es cómo se las convierte en una decisión.

Entonces la predicción conforme no necesita un buen modelo. Necesita un modelo honesto, y honesto acá quiere decir calibrado contra datos que no vio.

### 37. Un modelo peor paga su error en ambigüedad  ·  ~2 min

Pero el resultado anterior solo, sin esta diapositiva, estaría incompleto. Porque los dos modelos llegaron al 90%, sí, pero no al mismo precio.

Acá está la proporción de "no sé", o sea de casos en que el conjunto trajo las dos etiquetas, a lo largo de los cuatro peldaños. En el peldaño al azar la logística tiene que contestar "no sé" en el 56% de los casos; el bosque, en el 20%. Mismo cumplimiento de la promesa, casi el triple de precio.

Esa es la frase que resume el resultado: un modelo peor no pierde validez, paga su error en ambigüedad. La predicción conforme no arregla al modelo malo, lo obliga a confesar que es malo, y se lo hace confesar en forma de conjuntos más grandes.

Miren además cómo crece la proporción de "no sé" al avanzar hacia la derecha, es decir, al hacer el escenario más exigente. Con los dos modelos. Cuanto más difícil el escenario, más ambiguo tiene que volverse el método para sostener la misma promesa, hasta llegar al 69% de la logística en el último peldaño.

Eso, dicho en general, es la conclusión del trabajo: la garantía no es gratis, y el precio se paga en ambigüedad.

### 38. El promedio esconde a la clase minoritaria  ·  ~2,5 min

Segundo resultado, y es el que casi se nos pasa por alto.

Mirando solo la cobertura global, Mondrian parecía no aportar nada. En el peldaño al azar da 0,902 contra 0,903 del conforme común: una milésima de diferencia. Parecía una complicación sin sentido, y estuvimos por sacarlo del trabajo.

Hasta que medimos la cobertura adentro de cada clase, que es lo que está en el gráfico.

Miren el panel de la izquierda, que es conforme con una sola vara, en el peldaño por publicación. Cubre el 93% de los activos y el 71% de los inactivos. El promedio de las dos da 0,837 y parece razonable. Pero adentro hay una clase a la que el método le está fallando por veinte puntos.

Lo que pasaba es que, con una sola vara, el método alcanza el promedio apoyándose en la clase mayoritaria. Los activos son el 58% de los datos y son los casos más fáciles; el método los cubre de más, y eso le compensa lo que pierde con los inactivos.

En el panel de la derecha, Mondrian empareja: 87,2 y 83,6. La brecha entre las dos clases pasa de 22 puntos a menos de 4.

Y la lección excede este trabajo: una métrica agregada puede cumplirse mientras adentro hay un subgrupo al que el sistema le falla de manera sistemática. Si no se desagrega, no se ve.

### 39. La cobertura se cae de 0,903 a 0,837  ·  ~2 min

Tercer resultado, y es el central del trabajo.

Acá está la cobertura del método conforme a lo largo de los cuatro peldaños, con los dos modelos: la logística en coral, el bosque en azul, y la línea punteada es el objetivo de 0,90.

Sigan la línea del bosque. Arranca exactamente en 0,903 en el peldaño al azar, baja un poco por compuesto, a 0,884, y se cae a 0,837 cuando apartamos publicaciones enteras. La logística hace lo mismo de manera más suave: baja hasta 0,877.

La lectura inmediata, y es la que hicimos nosotros al principio, era esta: cuando el péptido viene de otro laboratorio, con otro medio de cultivo y otras cepas, la intercambiabilidad se rompe, y rota la intercambiabilidad se pierde la garantía. Suena perfectamente coherente con la teoría.

Hay algo que vale la pena señalar en la forma de la caída: baja a 0,837, no a 0,50. El método se degrada de a poco, no se desarma. Es un hallazgo empírico, y es interesante porque la teoría ahí no promete nada: una vez rota la intercambiabilidad, la cobertura podría haber dado cualquier cosa.

Pero el cuarto punto de las dos líneas, el que sube de nuevo, nos obligó a revisar toda la explicación.

### 40. El desvío venía de la calibración  ·  ~3 min

Esta es la diapositiva que concentra el hallazgo principal del trabajo.

Al agregar el cuarto peldaño —el que aparta publicaciones también para calibrar— la cobertura volvió de 0,837 a 0,901. Volvió entera, al valor nominal.

La tabla explica por qué, y conviene leer despacio los dos primeros renglones, que son el error medio del modelo en calibración y en prueba.

En el peldaño 3, el modelo se equivoca 0,257 en calibración y 0,387 en prueba: un 50% menos de error en calibración. La razón es la última columna de la tabla de los peldaños: la calibración estaba armada con filas sorteadas de publicaciones que el modelo ya había visto entrenando, o sea, casos fáciles para él. La vara se calcula sobre esos casos fáciles y da 0,618. Después esa vara corta se aplica al conjunto de prueba, donde el modelo se equivoca mucho más, y la etiqueta verdadera queda afuera más seguido de lo que debería.

En el peldaño 4 los dos errores son 0,393 y 0,390, prácticamente iguales. Eso es lo que significa calibrar bien: que el conjunto de calibración se parezca al de prueba en dificultad. La vara da 0,700, más larga porque está medida sobre la dificultad real, y la cobertura da 0,901.

Entonces la conclusión cambia. El peldaño 3 no fallaba porque los péptidos vinieran de otro laboratorio: fallaba porque estábamos midiendo el error del modelo justamente con los casos en los que menos se equivoca. La vara salía 0,082 más corta de lo que correspondía, y esos 0,082 de vara son los que faltaban para cubrir.

El precio, que hay que decirlo: la proporción de "no sé" sube del 32% al 53%.

### 41. En el decil superior no está garantizada  ·  ~2,5 min

Cuarto y último resultado, y es el que tuvimos que matizar después de la revisión interna.

La pregunta era la tercera de la hipótesis: la garantía es un promedio sobre todos los candidatos, pero en el laboratorio no se sintetizan todos, se sintetizan los mejores. Entonces, ¿vale la garantía adentro de ese grupo? Acá comparamos, para el bosque, la cobertura sobre todos los casos contra la cobertura sobre el 10% mejor ranqueado.

Nuestra primera redacción decía que no, que la cobertura del decil queda por debajo del objetivo. Y eso estaba sobreafirmado. Miren las barras verdes de los dos primeros escenarios: 0,967 y 0,956. Está por encima del 90%, no por debajo. En los casos fáciles el decil superior está mejor cubierto que el promedio, porque son justamente los casos en los que el modelo está más seguro.

Pero en los otros dos escenarios da 0,882 y 0,878, por debajo. Y la logística, que no está en este gráfico, no alcanza el objetivo en ninguno de los cuatro: su decil queda alrededor de 0,70.

Entonces la conclusión correcta, y nos parece mejor que la anterior, es esta: el problema no es que la cobertura del subgrupo sea baja, es que no está garantizada. Con el mismo método, en unos escenarios da 0,967 y en otros 0,878, y no hay forma de saber de antemano en cuál de los dos estamos parados.

Y eso no es una particularidad de nuestros datos: es exactamente lo que predice el resultado de imposibilidad que vimos en la segunda parte. La garantía marginal no se hereda a los subgrupos.

### 42. El mismo sesgo de selección, tres veces  ·  ~2 min

Esta diapositiva es la que le da unidad al trabajo, porque las tres cosas que encontramos son en realidad la misma.

Encontramos tres fugas, en tres lugares distintos del procedimiento, y las tres responden al mismo mecanismo.

La primera no es nuestra: viene del proyecto doctoral de donde salen los datos. Una búsqueda de hiperparámetros que, medida sin anidar, parecía ganar dos puntos de AUC. Medida correctamente, no ganaba nada: esos dos puntos eran optimismo de selección, el premio por haber elegido los hiperparámetros mirando los mismos datos con los que después se los evaluaba.

La segunda la encontró una revisión interna del grupo. Estandarizábamos los descriptores usando la media y el desvío de la tabla completa, antes de partir en entrenamiento y prueba, y eso filtra información de la prueba hacia el ajuste. La corregimos y medimos cuánto cambiaba: aparece en el tercer decimal. Chico, pero real, y lo dejamos documentado.

La tercera es la que acabamos de ver, y es la que cambió la conclusión principal del trabajo.

Las tres tienen exactamente la misma forma: una parte del procedimiento mira datos que después se usan para medirlo, y el resultado mejora de mentira. Que es, en el fondo, el mismo problema que la predicción conforme resuelve en el nivel de la predicción individual: la vara tiene que salir de datos que el modelo no vio.

### 43. El 97% de la variabilidad viene de cómo se parte  ·  ~2 min

Una nota metodológica que vale la pena, porque pocos trabajos la incluyen y a nosotros nos cambió una conclusión.

Cada escenario lo corrimos 25 veces, con particiones distintas. Una sola corrida no alcanza, porque una partición es un sorteo: qué filas caen en entrenamiento, cuáles en calibración y cuáles en prueba cambia el resultado.

Miren los rangos de la tabla. El peldaño por publicación va de 0,769 a 0,889 según la partición; el cuarto, de 0,830 a 0,951. Y los rangos se pisan. Es decir: una sola corrida del peldaño 3 puede dar 0,889, y una sola del peldaño 4 puede dar 0,830. Con esas dos corridas uno habría concluido exactamente lo contrario de lo correcto. Y no es hipotético: nos pasó, la primera partición que corrimos del cuarto peldaño dio 0,830.

Medimos también de dónde viene esa variabilidad, porque hay dos fuentes de azar: cómo se parten los datos y el azar interno del bosque, que elige al azar filas y variables para cada árbol. Fijando la partición y variando solo la semilla del bosque, la cobertura se mueve dos puntos. Variando la partición, se mueve doce. En términos de varianza, la partición explica el 97%.

Y eso tiene una consecuencia práctica concreta: si uno va a gastar cómputo, conviene gastarlo en más particiones antes que en más corridas del modelo sobre la misma partición. Verificamos además con 100 particiones que ningún resultado se corre más de tres milésimas.

### 44. Qué nos llevamos  ·  ~2 min

Cerramos con cuatro conclusiones.

La primera es que la garantía se verifica. Donde la intercambiabilidad vale, la cobertura observada fue 0,903 contra un objetivo nominal de 0,90. No es una aproximación razonable: es el valor esperado. Y vale sin suponer ninguna distribución y con la muestra que teníamos, lo cual, para cualquiera que venga de la estadística clásica, no es poco.

La segunda es la que más nos sorprendió: la predicción conforme no necesita un buen modelo. El modelo que acierta 69 de cada 100 llega a la misma cobertura del 90% que el que acierta 82. Lo que necesita es un modelo honesto, es decir, calibrado contra datos que no vio. Un modelo peor no pierde validez: paga su error en ambigüedad.

La tercera es el precio, y es la contracara de la segunda. Cada garantía adicional cuesta conjuntos más grandes: pasar de cobertura en promedio a cobertura por clase sube la proporción de "no sé". No hay forma de obtener una garantía más fuerte sin pagarla, y el trabajo lo muestra medido en cada paso.

Y la cuarta es la lección más transferible, que excede este trabajo. En tres ocasiones atribuimos a las características del problema un desvío que en realidad venía de nuestro procedimiento de evaluación. El supuesto del método es exigente, pero bastante menos exigente que la disciplina que hace falta para verificarlo sin sesgar el resultado sin darse cuenta.
