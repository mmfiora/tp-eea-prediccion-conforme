# Guion completo

*40 diapositivas · 7045 palabras · unos 54 minutos hablados a 130 palabras por minuto.*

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

Conviene aclarar a qué nivel se compara, porque no comparamos dos modelos: comparamos dos marcos. Los dos contestan de dónde sale la incertidumbre, y lo hacen de maneras opuestas.

El GLM entrega mucho: errores estándar, intervalos de confianza y test sobre cada coeficiente. Pero todo eso vale bajo una condición, que el modelo esté bien especificado, es decir que la familia y el enlace que elegimos sean los que generaron los datos. Si no se cumple, los intervalos y los test dejan de ser lo que dicen ser. Supuestos fuertes, conclusiones fuertes.

La predicción conforme hace lo contrario: pide un solo supuesto, la intercambiabilidad, y no pide que el modelo esté bien especificado. A cambio entrega una sola cosa, la frecuencia con la que acierta, pero la entrega con la muestra que uno tiene y sin suponer ninguna distribución.

Por eso no compiten: el GLM contesta qué propiedades fisicoquímicas gobiernan la actividad; la predicción conforme, cuánta confianza merece un candidato puntual.

### 4. La hipótesis, en tres preguntas  ·  ~1 min

Esta diapositiva plantea la hipótesis del trabajo, que no es nuestra: es la promesa que hace el método, y está escrita arriba en una sola frase.

La predicción conforme, en lugar de devolver una etiqueta, devuelve un conjunto de etiquetas posibles. En nuestro caso las etiquetas son dos, activo e inactivo, así que el conjunto puede traer una sola, las dos o ninguna. Y la promesa es esta: la etiqueta verdadera cae adentro de ese conjunto el 90% de las veces. El 90% no es algo que encontramos, es un número que elegimos de antemano. A esa proporción de veces en que la verdad cae adentro la llamamos cobertura, y es lo que medimos durante todo el trabajo.

Ahora, esa frase dice menos de lo que parece, y por eso la abrimos en tres preguntas, que son las tres partes de los resultados.

La primera es la directa: si la frase se cumple, o sea si al correr el procedimiento sobre muchos casos nuevos la verdad cae adentro en el 90% de ellos. Porque ese 90% es un promedio sobre todos los casos nuevos, y la pregunta es si el promedio se alcanza.

La segunda aparece justamente porque es un promedio. Nuestros datos tienen dos clases, y un promedio del 90% se puede conseguir cubriendo el 97% de una clase y el 80% de la otra. La pregunta es si el 90% también se cumple adentro de cada clase, o si una está compensando a la otra.

Y la tercera es la que importa en la práctica: la promesa es un promedio sobre todos los candidatos, pero en el laboratorio se sintetizan los veinte mejor ranqueados. La pregunta es si la garantía vale adentro de ese grupo, que es el único que uno mira.

Adelanto las respuestas: la primera da que sí, la segunda que no, y la tercera que a veces.

---

## El problema y el enfoque GLM

*Diapositivas 6 a 17 · unos 13 minutos.*

### 6. Los datos: 8.193 ensayos de DBAASP  ·  ~1,5 min

Los datos salen de DBAASP, la base pública de péptidos antimicrobianos, versión 4: 8.193 ensayos crudos.

Cada fila trae la secuencia del péptido, su estructura química en formato SMILES, la bacteria contra la que se lo probó, la cepa, el medio de cultivo, la publicación de origen y el MIC medido, que es la concentración mínima que inhibe el crecimiento: cuanto más bajo, más potente el péptido.

De ahí sale la etiqueta, con un umbral: activo es el que inhibe a 32 microgramos por mililitro o menos, el umbral habitual del área. Queda entonces una clasificación binaria, y activo e inactivo son las dos etiquetas de todo el resto del trabajo.

### 7. Así es uno de los candidatos: RRRR con cola C14  ·  ~1 min

Este es un compuesto real de la base, y muestra en concreto las dos propiedades que mencioné al principio.

Es un tetrapéptido de cuatro argininas. A la izquierda, la cola lipídica de catorce carbonos: la parte hidrofóbica, la que se mete entre los lípidos. Las cuatro ramas con nitrógenos en azul son los grupos guanidinio de las argininas, positivos a pH fisiológico: la parte que lo atrae hacia la membrana bacteriana, que es negativa. Una cara hidrofóbica y una cara positiva, el diseño que describí recién. El extremo C está amidado, lo que suma media carga más.

Pesa 852, sesenta átomos pesados, activo contra Staphylococcus epidermidis.

Y esto importa para entender qué mira el modelo: los catorce descriptores que usamos son medidas de estas propiedades, cuánta carga tiene, cuán larga es la cola, cuán hidrofóbico es.

### 8. Una fila es un ensayo, no un péptido  ·  ~1,5 min

Hay acá un detalle que parece menor y explica buena parte del trabajo.

Una fila no es un péptido: es un ensayo. Un péptido probado contra una bacteria, en una cepa, reportado en una publicación. Como un mismo péptido se prueba contra varias bacterias, aparece en varias filas: al final de la limpieza quedan 3.185 filas y solo 790 compuestos distintos, cuatro filas por compuesto en promedio.

Por qué importa: si para validar se parten estas filas al azar, el mismo péptido cae de los dos lados, el modelo entrena con él contra una bacteria y se lo evalúa con el mismo péptido contra otra. No es un dato nuevo, es casi el mismo dato, y eso infla cualquier medición de desempeño.

Y es exactamente lo que va a poner en duda el supuesto de la predicción conforme. Retengan los dos números: 3.185 filas, 790 compuestos.

### 9. De 8.193 a 3.185: se va el 61%  ·  ~2 min

Este es el embudo de la preparación, resuelto en un único script y registrado etapa por etapa. Las dos que más descartan son los duplicados y el panel de bacterias, que es quedarnos con nueve especies; el porqué de ese recorte viene en dos diapositivas.

Los duplicados se llevan el 28%, y ahí hubo que decidir un criterio. Dos filas cuentan como la misma medición si coinciden en secuencia, especie y terminales, pero deliberadamente no en la cepa, porque lo que se quiere decidir es si el compuesto sirve contra E. coli, no contra una cepa puntual.

La cepa sí la usamos para resolver contradicciones, y acá está el dato que justifica el criterio: de 1.174 claves repetidas, 224 aparecían activas en una fila e inactivas en otra, y el 62% de esas tenía cepas distintas de cada lado. Eso no es desacuerdo entre laboratorios, es variabilidad biológica que la clave estaba borrando. La regla quedó en dos niveles: conservadora dentro de una cepa, y activa contra la especie si alguna cepa fue inhibida.

### 10. Un GLM son tres piezas  ·  ~1,5 min

Un GLM se arma con tres componentes: el aleatorio dice de qué familia viene la respuesta, el sistemático es el predictor lineal de siempre, y el enlace conecta la media de la respuesta con ese predictor.

La familia es la exponencial de dispersión, la expresión en pantalla. Lo que importa no es la fórmula, sino que cualquier distribución que se escriba de esa forma hereda su esperanza y su varianza de dos derivadas de b. Por eso el GLM es un marco y no una colección de modelos sueltos: una demostración hecha una vez vale para la normal, la Bernoulli, la Poisson y la Gamma.

Y por qué no alcanzaba una regresión lineal, siendo la respuesta binaria: porque una recta no está acotada y puede predecir una probabilidad de 1,3, y porque supone varianza constante cuando en una binaria la varianza depende de la media.

### 11. La regresión logística es un GLM  ·  ~1,5 min

Acá lo verificamos. Se toma la densidad de una Bernoulli, se la reescribe como exponencial del logaritmo, y queda exactamente la forma de la familia anterior, con el logit de pi como parámetro natural. Esto contesta una pregunta que nos hicimos varias veces en el grupo: la regresión logística no se parece a un GLM, es un GLM, y esta derivación lo demuestra.

De paso sale que el enlace canónico es el logit, que es el que usamos, y de sus tres consecuencias nos interesa una: la log-verosimilitud resulta cóncava. Si es cóncava hay un único máximo, así que si el máximo existe, se lo encuentra. Ese "si existe" va a importar dos diapositivas más adelante.

### 12. Se estima con IRLS  ·  ~1 min

Acá no hay fórmula que despeje beta: las ecuaciones de verosimilitud son no lineales, así que hay que iterar.

El algoritmo son mínimos cuadrados ponderados iterados, y la idea es simple: cada paso resuelve una regresión lineal ponderada común, con pesos recalculados a partir del paso anterior, hasta que los coeficientes dejan de moverse. Con enlace canónico coincide con el scoring de Fisher.

En nuestros datos converge en cuatro iteraciones.

### 13. Qué te da el GLM que un bosque no  ·  ~1,5 min

Acá está lo que aporta el GLM y un modelo de caja negra no.

Primero, cada coeficiente se interpreta: e elevado a beta es el odds ratio, el factor por el que se multiplica la chance de ser activo cuando ese descriptor sube una unidad. Para un proyecto que busca entender qué propiedades gobiernan la actividad, eso no es un extra: es el objetivo.

Segundo, de la teoría asintótica general de la familia sale que el estimador es asintóticamente normal, y de ahí los errores estándar, los intervalos, los test de Wald y la devianza.

Para comparar usamos un Random Forest, el segundo modelo del trabajo, que presentamos en unas diapositivas. Predice mejor, 82% contra 69%, y no puede decir nada de lo anterior: no tiene coeficientes que interpretar ni distribución asintótica de donde sacar un intervalo. Esa es la diferencia entre un modelo estadístico y un predictor.

### 14. Cuando el máximo no existe: separación  ·  ~2 min

Esta es la parte del trabajo que más nos enseñó.

Dijimos que la log-verosimilitud es cóncava, así que si el máximo existe es único. El problema está en ese "si existe", y se ve mejor con un caso concreto.

Supongan una bacteria que aparece en una sola fila, y que en esa fila el péptido resultó activo. Como la especie entra al modelo como variable, hay que estimarle un coeficiente. Y miren la escala de la pantalla: con 1 predice 0,80 y acierta, con 5 predice 0,98 y acierta más, con 20 predice prácticamente 1 y acierta todavía más. Nada lo detiene, porque no hay ninguna otra fila de esa bacteria que haya dado inactiva y penalice la exageración: el coeficiente crece sin límite.

Eso se llama separación, está caracterizado por Albert y Anderson en 1984, y la consecuencia es fuerte: el estimador de máxima verosimilitud no existe. No es que el algoritmo falle; es que la pregunta por el efecto de esa bacteria no tiene respuesta en esos datos.

### 15. Con 151 especies el GLM no se podía estimar  ·  ~1,5 min

Y esto no es un ejemplo de manual: nos pasó.

Nuestra primera versión usaba las 151 especies de la base, cada una como categoría, y el GLM no se pudo estimar. Los síntomas están en la tabla: 93 coeficientes pasaron de 10 en valor absoluto, que en escala logit es un odds ratio de 22.000, y 306 probabilidades ajustadas quedaron pegadas a cero o a uno. La causa son las dos primeras filas, y es la separación de recién: 46 especies aparecían una sola vez y 93 tenían una sola clase observada.

Recortamos entonces al panel de nueve bacterias, que son las de la tabla 1 del manuscrito y las que se usan para decidir si un candidato sirve. Todas las columnas de síntomas pasaron a cero: converge en cuatro iteraciones y el coeficiente más grande es 4,15, ya interpretable.

### 16. El bosque ajustó las 151 sin avisar nada  ·  ~1,5 min

Y acá está la conclusión de la primera parte.

Con esas mismas 151 especies, el Random Forest ajustó sin producir ningún error ni ninguna advertencia. Devolvió números de apariencia normal, construidos sobre la misma información insuficiente, solo que ahora invisible.

Los datos no estaban mal: el diseño era demasiado ambicioso para los datos que teníamos. Preguntar por el efecto de 46 especies medidas una sola vez no es una pregunta contestable para ningún método.

Pero de los dos modelos, el único que lo avisó fue el GLM. Su fragilidad funcionó como diagnóstico del diseño: al no poder estimarse, nos obligó a mirar qué le estábamos pidiendo. El bosque nos habría dejado seguir sin enterarnos.

### 17. Todo se corrió con los dos modelos  ·  ~1,5 min

Esta diapositiva fija algo que vale para todo lo que sigue: usamos dos modelos, y todos los resultados están calculados dos veces, una con cada uno.

El primero es la regresión logística, el GLM del que veníamos hablando. El segundo, un Random Forest de 300 árboles sin ajustar hiperparámetros. En el escenario más benigno de la tercera parte, el que parte las filas al azar, la logística acierta el 69% y el bosque el 82%.

Y por qué dos: porque a la predicción conforme le da lo mismo cuál se le pase, toma cualquier puntaje de cualquier modelo y la garantía se sostiene igual. Esa es la propiedad que queremos poner a prueba, y la única manera de probarla es darle un modelo bueno y uno malo y ver si con los dos cumple. Por eso incluimos a propósito al menos preciso.

Y los hiperparámetros no los ajustamos: medida con validación anidada, la búsqueda mueve el AUC dos milésimas; sin anidar, parecía ganar dos puntos. Esa diferencia es el primero de los tres sesgos de selección de la tercera parte.

---

## La predicción conforme

*Diapositivas 19 a 30 · unos 16 minutos.*

### 19. “El modelo dice 0,9” no es “hay 90% de chance”  ·  ~1 min

Arrancamos la segunda parte volviendo a la pregunta del principio, con números nuestros.

La regresión logística, quedándose con la etiqueta más probable, acierta el 69% de las veces. Pero sus probabilidades sugieren bastante más: reparte valores como 0,9 y 0,95 con mucha frecuencia. Si fueran literales, debería acertar mucho más seguido de lo que acierta.

Esa es la brecha. "El modelo dice 0,9" y "hay 90% de probabilidad de que sea activo" son dos afirmaciones distintas, y ninguna implica la otra: un modelo puede ordenar bien los candidatos, o sea poner a los buenos arriba, y tener las probabilidades mal calibradas.

La predicción conforme ataca ese problema, y lo hace sin tocar el modelo. Trabaja con las probabilidades que el modelo ya produjo.

### 20. La idea: un conjunto, no una etiqueta  ·  ~1,5 min

El cambio de perspectiva es este: en lugar de devolver una etiqueta, el método devuelve un conjunto de etiquetas.

Como las nuestras son dos, hay tres resultados posibles. Si el conjunto trae una sola, el método se compromete con esa respuesta. Si trae las dos, está diciendo que no tiene evidencia para descartar ninguna: es un "no sé" explícito. Y si vuelve vacío, dice algo más fuerte, que el caso no se parece a nada de lo que vio.

Lo interesante es dónde queda la incertidumbre. No se comunica con un número al costado, que uno puede mirar o no, sino con el tamaño del conjunto, que es la respuesta misma. Cuando el método no tiene información suficiente, no le queda otra que agrandar el conjunto, y eso se ve.

Y la promesa es sobre el conjunto: la etiqueta verdadera cae adentro el 90% de las veces. Esa proporción es lo que llamamos cobertura, y es lo que vamos a medir en toda la tercera parte.

### 21. Intercambiabilidad: el único supuesto  ·  ~2 min

Este es el supuesto, y es el único que el método pide.

Intercambiable quiere decir que si uno permuta el orden de los datos, la distribución conjunta no cambia. Dicho de otro modo: ninguna observación ocupa un lugar privilegiado, ninguna viene de un lugar distinto de las demás.

Dos precisiones. La primera, que no es lo mismo que independencia, y es estrictamente más débil: todo conjunto independiente e idénticamente distribuido es intercambiable, pero al revés no vale. Los datos pueden estar correlacionados y seguir siendo intercambiables, siempre que ninguno sea especial. Es decir que el método pide menos que la estadística habitual.

La segunda, que conviene enumerar lo que no pide: no pide normalidad, no pide un tamaño mínimo de muestra y, sobre todo, no pide que el modelo esté bien especificado. El modelo puede ser malo y la garantía se sostiene igual. Eso suena demasiado bueno, así que en la tercera parte lo medimos.

### 22. El puntaje de disconformidad  ·  ~1,5 min

La pieza que sigue es el puntaje de disconformidad, que mide cuán raro le resulta al modelo un par formado por un caso y una etiqueta.

Hay muchas formas de definirlo; usamos la más simple, la de la pantalla: uno menos la probabilidad que el modelo le asignó a la etiqueta verdadera. Si dijo activo con 0,95 y el caso era activo, el puntaje da 0,05, muy bajo, porque acertó con confianza. Si dijo activo con 0,20 y el caso era activo, da 0,80, porque se equivocó feo. Puntaje alto quiere decir que al modelo ese caso le resultó raro.

Noten que el puntaje usa la etiqueta verdadera, así que solo se puede calcular donde la etiqueta se conoce. Esa es la razón por la que el método va a necesitar un conjunto de datos aparte con etiquetas conocidas: el conjunto de calibración.

Y un punto importante: qué puntaje se elija no afecta la validez de la garantía, cualquier función sirve. Lo que cambia es cuán chicos salen los conjuntos, o sea cuán útil es el resultado.

### 23. La vara: ordenás los puntajes y cortás  ·  ~2 min

Ahora, cómo se decide qué etiquetas entran al conjunto. Hace falta un umbral, y a ese umbral lo venimos llamando la vara.

El procedimiento es el del dibujo: se calculan los puntajes de todos los casos de calibración, se los ordena de menor a mayor y se toma el que está en la posición k. Ese valor es la vara, y queda por encima del 90% de los puntajes, o sea por encima de todos salvo los más raros.

El detalle más fino está en esa k: no es n por 0,90, sino n más uno por 0,90. Ese más uno corresponde al caso nuevo, al que todavía no vimos. El razonamiento es que no tenemos n puntajes sino n más uno: los n de calibración más el del caso que estamos por clasificar, que existe aunque no lo conozcamos.

Y eso es lo que hace que la garantía valga con la muestra que uno tiene y no solo en el límite. Sin el más uno tendríamos el cuantil empírico de siempre y la cobertura sería asintótica, cierta solo cuando n tiende a infinito. Es una corrección mínima que cambia la naturaleza del teorema.

Y trae un piso, que es la otra tarjeta: con menos de nueve puntos de calibración, la posición k que habría que elegir se pasa del último puntaje disponible y no existe vara válida. Esto, que parece una curiosidad, nos va a aparecer más adelante.

### 24. Por qué funciona: contar posiciones  ·  ~2 min

Este es el teorema, y lo sorprendente es que la demostración es simple. No hace falta la fórmula para seguirla: alcanza con el dibujo.

Si los n más uno puntajes son intercambiables, al ordenarlos de menor a mayor el puntaje del caso nuevo tiene la misma probabilidad de caer en cualquiera de las n más uno posiciones. Y eso es exactamente lo que dice la intercambiabilidad: como ninguna observación es especial, no hay razón para que el caso nuevo prefiera una posición sobre otra.

De ahí sale todo. Si elegimos k de manera que arriba quede el 10% de las posiciones, la probabilidad de que el caso nuevo caiga por encima de la vara es a lo sumo ese 10%. Y caer por encima de la vara es, por cómo armamos el conjunto, lo mismo que la etiqueta verdadera quede afuera. Entonces la verdad queda afuera a lo sumo el 10% de las veces, que es la cobertura del 90% que prometíamos.

Hay además una cota por arriba: el método no sobrecubre, da aproximadamente lo que uno pidió y no de más. Con nuestros 717 casos de calibración, la cobertura queda entre 0,900 y 0,901.

Lo que conviene llevarse es que la demostración es combinatoria: consiste en contar posiciones. No aparece ninguna distribución, y por eso la garantía vale sea cual sea la de los datos.

### 25. La vara sobre nuestros datos: q = 0,683  ·  ~1,5 min

Acá está el método aplicado a nuestros datos, con los números a la vista.

En esta partición el conjunto de calibración tiene 717 casos, así que hay 717 puntajes. La k se calcula como dijimos, 718 por 0,90 redondeado para arriba, y da 647. Se ordenan los 717 puntajes y se mira cuál quedó en la posición 647: 0,683. Esa es la vara.

Como el puntaje era uno menos la probabilidad de la etiqueta verdadera, la vara se traduce enseguida a un umbral de probabilidad: uno menos 0,683 da 0,317.

Y la regla de decisión queda muy simple, que es la ventaja del método: toda etiqueta a la que el modelo le asigne probabilidad mayor o igual a 0,317 entra al conjunto.

Una observación sobre la tira de arriba: los puntajes alrededor de la posición 647 están muy juntos, entre 0,670 y 0,691. El cuantil es estable, es decir que si la partición hubiera caído un poco distinta la vara habría dado casi lo mismo.

### 26. Una etiqueta entra si supera 0,317  ·  ~1,5 min

Así se aplica esa regla, caso por caso. La tabla tiene cuatro ejemplos.

Los dos primeros son los fáciles: el modelo está muy seguro, 0,917 contra 0,083, así que una sola etiqueta supera el umbral y el conjunto trae una sola. Ahí el método se compromete, igual que haría el modelo solo.

El tercero es el interesante, y explica de dónde sale el precio del método. El modelo le da 0,678 a activo; si uno siguiera solo al modelo, la respuesta sería activo y listo. Pero la probabilidad de inactivo es 0,322 y el umbral es 0,317: por cinco milésimas, inactivo también entra. Y el cuarto es lo mismo sin sutileza: 0,513 contra 0,487, casi no opina, y las dos entran cómodas.

Esos dos últimos son los casos de "no sé", y todos tienen esa forma: el modelo tenía una opinión, pero no lo bastante firme como para que la vara le permitiera descartar la otra etiqueta. Cuán seguido pasa depende del modelo y del escenario, y es lo que vamos a medir en la tercera parte: va del 20% de los casos hasta casi el 70%.

### 27. Cuidado con qué quiere decir ese 90%  ·  ~2 min

Esta diapositiva señala el error de comunicación más fácil de cometer con este método, y nosotros lo cometimos en la primera versión del trabajo.

La garantía es marginal: quiere decir que si uno repite el procedimiento sobre muchos casos nuevos, en promedio el 90% de los conjuntos va a contener la etiqueta verdadera. Es una afirmación sobre la frecuencia a lo largo de muchos casos.

Lo que no quiere decir es que para este péptido en particular haya un 90% de probabilidad de que la respuesta sea la que indica el conjunto. Esa sería una afirmación sobre un caso individual, y el método no la hace. La diferencia importa porque en el laboratorio uno mira un candidato por vez, no un promedio.

Nosotros teníamos esa segunda lectura escrita en las tablas y la sacamos. Un conjunto que trae solo activo no significa "activo con 90% de confianza", significa "este caso cayó del lado en que el método se compromete". Es más modesto, y es lo que realmente se puede sostener.

### 28. La cobertura condicional es imposible  ·  ~2 min

Acá está el límite teórico del método, que conviene conocer para no pedirle lo que no puede dar.

Lo que uno querría es cobertura condicional: que el 90% se cumpla para cada péptido concreto y no en promedio. Es decir, mirar un candidato y saber que para él, específicamente, la garantía rige.

Y resulta que es imposible. Hay una serie de resultados —Vovk en 2012, Lei y Wasserman en 2014, Foygel Barber y coautores en 2021— que muestran que, sin suponer nada sobre la distribución, cualquier método con cobertura condicional válida tiene que producir intervalos de longitud infinita, o sea inútiles. No es una limitación de la predicción conforme ni algo que se resuelva con un método mejor: es un resultado de imposibilidad sobre el problema.

Lo que sí se consigue es algo intermedio: cobertura por grupos, con la condición de que los grupos se definan de antemano y no después de mirar los datos. Esa es la idea de Mondrian, que viene ahora.

Y es también el motivo por el que la tercera pregunta del trabajo es legítima y no una trivialidad: nada garantiza de entrada que la cobertura se cumpla adentro de los mejores candidatos.

### 29. Mondrian: una vara por clase  ·  ~1,5 min

Mondrian es la variante que reparte la garantía por grupos. Nosotros usamos como grupo la clase, activo por un lado e inactivo por el otro.

El procedimiento es el mismo, con una vuelta más: en vez de una vara con todos los casos de calibración, para cada clase se filtran los casos de calibración de esa clase, se calcula el cuantil solo con ellos y queda una vara propia. Después, al clasificar, a cada etiqueta candidata se le aplica la vara de su clase.

Lo que se gana es una garantía más fuerte: 90% adentro de cada clase en lugar de 90% en promedio. Más fuerte porque ya no puede pasar que una clase compense a la otra.

Y hay un caso límite donde reaparece el piso de los nueve puntos: si una clase no tiene suficientes datos de calibración, no hay vara posible para ella y esa etiqueta entra siempre. Que es la decisión correcta, porque dejarla afuera sería afirmar algo que los datos no permiten sostener.

### 30. La vara única era injusta con los inactivos  ·  ~2 min

Acá se ve el mecanismo completo, en dos números.

Con Mondrian, la vara de los activos da 0,545 y la de los inactivos 0,778. La de los inactivos es más alta porque se calcula solo con los casos inactivos de calibración, donde el modelo se equivoca más y los puntajes son más altos. Cada vara mide la dificultad real de su propia clase.

Llevado a umbrales, que es la tabla, y comparando contra la vara única de 0,317: para que entre activo, Mondrian exige 0,455, más exigente; para que entre inactivo, exige apenas 0,222, bastante más permisivo.

Y ahí se entiende qué pasaba con una sola vara: ese 0,317 era demasiado exigente para los inactivos, que se quedaban afuera cuando deberían haber entrado, y demasiado laxo para los activos, que entraban de más. El promedio daba bien porque una clase compensaba lo que la otra perdía.

Mondrian pone cada vara donde corresponde. En la tercera parte vemos cuánto cambia eso, medido.

---

## ¿Se cumple la garantía?

*Diapositivas 32 a 44 · unos 19 minutos.*

### 32. Se parte en tres, no en dos  ·  ~1,5 min

La predicción conforme necesita tres conjuntos de datos, no dos: el de entrenamiento, donde el modelo aprende; el de calibración, de donde sale la vara; y el de prueba, donde se verifica si la promesa se cumple.

Por qué hace falta el del medio. Porque la vara mide cuánto se equivoca el modelo, y si se la calculara con los datos con los que se entrenó, el modelo ya los conoce y se equivoca poco: los puntajes saldrían artificialmente bajos, la vara demasiado corta, los conjuntos demasiado chicos y la garantía no se cumpliría. La vara tiene que medirse sobre datos que el modelo no vio.

Ese es el costo estructural del método: hay que resignar una porción de los datos que podría haberse usado para entrenar.

Y sobre esa partición en tres armamos cuatro escenarios, cada uno más exigente que el anterior. Les decimos la escalera de validación, y es el esqueleto de toda esta parte.

### 33. La escalera: cuatro peldaños  ·  ~1 min

Esta es la escalera, y conviene retener los cuatro peldaños porque todas las tablas que siguen están organizadas así, de izquierda a derecha.

El primero parte las filas al azar, y contesta si el método funciona con otra fila de esta misma tabla. Es el escenario más benigno, y donde la intercambiabilidad se cumple por construcción, porque partir al azar es justamente lo que la define.

El segundo aparta compuestos enteros: todas las filas de un péptido van al mismo lado. Contesta si funciona con un péptido que el modelo nunca vio.

El tercero aparta publicaciones enteras, y contesta si funciona con un péptido de otro laboratorio, con otro medio de cultivo y otras cepas, que es la situación real.

Y el cuarto hace lo mismo pero además aparta publicaciones para calibrar. Esa diferencia parece un detalle y resultó ser el hallazgo principal del trabajo.

Sobre la escala del cómputo: los cuatro peldaños se corrieron con los dos modelos y con los tres métodos, y cada combinación se repitió con 25 particiones. Son 600 resultados, y todas las cifras que siguen son promedios sobre esas 25 particiones.

### 34. Cada peldaño hace lo que promete  ·  ~2,5 min

Esta tabla cuenta, para cada peldaño, cuántos compuestos y cuántas publicaciones quedan de los dos lados a la vez. Muestra medido que cada peldaño hace lo que dice hacer, en lugar de que lo digamos nosotros.

Primera columna: en el peldaño al azar hay 444 compuestos de los dos lados, o sea que el modelo entrena con un péptido y se lo evalúa con ese mismo péptido contra otra bacteria. Es la fuga que anticipamos en la primera parte. El segundo peldaño aparta compuestos y esa columna pasa a cero; el tercero aparta publicaciones y la de publicaciones pasa a cero también.

Ahora la última columna, que es la que cambió el trabajo: cuántas publicaciones comparten el entrenamiento y la calibración. En los tres primeros peldaños son entre 92 y 121. Nos esforzábamos en separar la prueba mientras calibrábamos con publicaciones que el modelo prácticamente conocía, y la vara sale justamente de ahí.

El cuarto peldaño lleva esa columna a cero. Lo agregamos después de una revisión interna del grupo, y fue el cambio más importante que hicimos.

### 35. Cubrir el 90% es trivial si contestás siempre “no sé”  ·  ~1,5 min

Antes de los resultados, la advertencia metodológica más importante del trabajo, porque define cómo hay que leer todas las tablas que siguen.

Medimos dos cosas, y van siempre juntas. La cobertura: la proporción de casos en que la etiqueta verdadera quedó adentro del conjunto, que es la promesa, con objetivo 0,90. Y el tamaño del conjunto, que acá se resume en la proporción de casos en que el conjunto trajo las dos etiquetas, o sea la proporción de "no sé". Ese es el precio.

Van juntas porque la cobertura sola no permite evaluar nada. Un método que conteste siempre el conjunto con las dos etiquetas tiene cobertura 100%: cumple la promesa a la perfección y no sirve para nada, porque nunca dice nada. La cobertura es fácil si a uno no le importa el precio.

Y medimos otras dos coberturas, que contestan las preguntas dos y tres de la hipótesis: la de adentro de cada clase, y la del 10% mejor ranqueado, que es lo que llamamos el decil superior.

### 36. El modelo malo también llega al 90%  ·  ~2 min

Primer resultado, y es el que confirma la teoría.

Estamos en el peldaño al azar, donde la intercambiabilidad se cumple por construcción, así que acá el método debería funcionar exactamente. Y funciona: da 0,902 con la logística y 0,903 con el bosque, contra un objetivo de 0,90. Con los dos modelos, exacto.

Las barras azules son los modelos solos, sin conforme: 0,691 la logística y 0,822 el bosque. Esos son sus porcentajes de acierto, muy por debajo del 90% que sus probabilidades sugerían, y esa distancia es la brecha de la que hablábamos.

El punto fuerte es este: el modelo malo también llega al 90%. La logística, que acierta 69 de cada 100, con conforme cubre 90 de cada 100. Y conviene subrayar qué no hicimos para conseguirlo: no mejoramos el modelo, no lo reentrenamos, no le tocamos un hiperparámetro. Las probabilidades que entran son las mismas; lo único que cambió es cómo se las convierte en una decisión.

Entonces la predicción conforme no necesita un buen modelo. Necesita un modelo honesto, y honesto acá quiere decir calibrado contra datos que no vio.

### 37. Un modelo peor paga su error en ambigüedad  ·  ~2 min

El resultado anterior, sin esta diapositiva, estaría incompleto: los dos modelos llegaron al 90%, sí, pero no al mismo precio.

Acá está la proporción de "no sé" a lo largo de los cuatro peldaños. En el peldaño al azar la logística tiene que contestar "no sé" en el 56% de los casos; el bosque, en el 20%. Mismo cumplimiento de la promesa, casi el triple de precio.

Esa es la frase que resume el resultado: un modelo peor no pierde validez, paga su error en ambigüedad. La predicción conforme no arregla al modelo malo, lo obliga a confesar que es malo, y se lo hace confesar en forma de conjuntos más grandes.

Miren además cómo crece la proporción de "no sé" al avanzar hacia la derecha, con los dos modelos. Cuanto más exigente el escenario, más ambiguo tiene que volverse el método para sostener la misma promesa, hasta el 69% de la logística en el último peldaño.

Eso, dicho en general, es la conclusión del trabajo: la garantía no es gratis, y el precio se paga en ambigüedad.

### 38. El promedio esconde a la clase minoritaria  ·  ~2,5 min

Segundo resultado, y es el que casi se nos pasa por alto.

Mirando solo la cobertura global, Mondrian parecía no aportar nada: en el peldaño al azar da 0,902 contra 0,903 del conforme común, una milésima. Parecía una complicación sin sentido y estuvimos por sacarlo del trabajo. Hasta que medimos la cobertura adentro de cada clase, que es el gráfico.

Miren el panel izquierdo, conforme con una sola vara, en el peldaño por publicación: cubre el 93% de los activos y el 71% de los inactivos. El promedio de los dos da 0,837 y parece razonable, pero adentro hay una clase a la que el método le falla por veinte puntos.

Lo que pasaba es que, con una sola vara, el método alcanza el promedio apoyándose en la clase mayoritaria: los activos son el 58% de los datos y son los casos más fáciles, el método los cubre de más y eso le compensa lo que pierde con los inactivos. En el panel derecho, Mondrian empareja: 87,2 y 83,6, y la brecha pasa de 22 puntos a menos de 4.

Y la lección excede este trabajo: una métrica agregada puede cumplirse mientras adentro hay un subgrupo al que el sistema le falla sistemáticamente. Si no se desagrega, no se ve.

### 39. La cobertura se cae de 0,903 a 0,837  ·  ~2 min

Tercer resultado, y es el central del trabajo.

Acá está la cobertura del método conforme a lo largo de los cuatro peldaños, con los dos modelos: la logística en coral, el bosque en azul, y la línea punteada es el objetivo de 0,90.

Sigan la línea del bosque. Arranca exactamente en 0,903 en el peldaño al azar, baja un poco por compuesto, a 0,884, y se cae a 0,837 cuando apartamos publicaciones enteras. La logística hace lo mismo más suave: baja hasta 0,877.

La lectura inmediata, y la que hicimos nosotros al principio, era esta: cuando el péptido viene de otro laboratorio, con otro medio de cultivo y otras cepas, la intercambiabilidad se rompe, y rota la intercambiabilidad se pierde la garantía.

Hay algo que vale la pena señalar en la forma de la caída: baja a 0,837, no a 0,50. El método se degrada de a poco, no se desarma. Es un hallazgo empírico, y es interesante porque la teoría ahí no promete nada: rota la intercambiabilidad, la cobertura podría haber dado cualquier cosa.

Pero el cuarto punto de las dos líneas, el que vuelve a subir, nos obligó a revisar la explicación.

### 40. El desvío venía de la calibración  ·  ~3 min

Esta es la diapositiva que concentra el hallazgo principal del trabajo.

Al agregar el cuarto peldaño —el que aparta publicaciones también para calibrar— la cobertura volvió de 0,837 a 0,901. Volvió entera, al valor nominal.

La tabla explica por qué, y conviene leer despacio los dos primeros renglones, que son el error medio del modelo en calibración y en prueba.

En el peldaño 3, el modelo se equivoca 0,257 en calibración y 0,387 en prueba: un 50% menos de error en calibración. La razón es la última columna de la tabla anterior: la calibración estaba armada con filas sorteadas de publicaciones que el modelo ya había visto entrenando, o sea casos fáciles. La vara se calcula sobre esos casos fáciles y da 0,618; después se aplica a la prueba, donde el modelo se equivoca mucho más, y la etiqueta verdadera queda afuera más seguido de lo que debería.

En el peldaño 4 los dos errores son 0,393 y 0,390, prácticamente iguales. Eso es calibrar bien: que el conjunto de calibración se parezca al de prueba en dificultad. La vara da 0,700 y la cobertura 0,901.

Entonces la conclusión cambia: el peldaño 3 no fallaba porque los péptidos vinieran de otro laboratorio, fallaba porque medíamos el error del modelo con los casos en los que menos se equivoca. Y el precio hay que decirlo: la proporción de "no sé" sube del 32% al 53%.

### 41. En el decil superior no está garantizada  ·  ~2,5 min

Cuarto y último resultado, y es el que tuvimos que matizar después de la revisión interna.

La pregunta era la tercera de la hipótesis: la garantía es un promedio sobre todos los candidatos, pero en el laboratorio se sintetizan los mejores. Acá comparamos, para el bosque, la cobertura sobre todos los casos contra la del 10% mejor ranqueado.

Nuestra primera redacción decía que la cobertura del decil queda por debajo del objetivo, y eso estaba sobreafirmado. Miren las barras verdes de los dos primeros escenarios: 0,967 y 0,956, por encima del 90%. En los casos fáciles el decil está mejor cubierto que el promedio, porque son los casos en los que el modelo está más seguro. Pero en los otros dos da 0,882 y 0,878, por debajo. Y la logística, que no está en este gráfico, no alcanza el objetivo en ninguno: su decil queda alrededor de 0,70.

Entonces la conclusión correcta, y nos parece mejor que la anterior, es esta: el problema no es que la cobertura del subgrupo sea baja, es que no está garantizada. Con el mismo método, en unos escenarios da 0,967 y en otros 0,878, y no hay forma de saber de antemano en cuál estamos.

Y eso es lo que predice el resultado de imposibilidad de la segunda parte: la garantía marginal no se hereda a los subgrupos.

### 42. El mismo sesgo de selección, tres veces  ·  ~2 min

Esta diapositiva le da unidad al trabajo, porque las tres cosas que encontramos son en realidad la misma: tres fugas, en tres lugares distintos, y las tres responden al mismo mecanismo.

La primera no es nuestra: viene del proyecto doctoral de donde salen los datos. Una búsqueda de hiperparámetros que, medida sin anidar, parecía ganar dos puntos de AUC; medida correctamente, no ganaba nada. Esos dos puntos eran el premio por haber elegido los hiperparámetros mirando los mismos datos con los que después se los evaluaba.

La segunda la encontró una revisión interna del grupo. Estandarizábamos los descriptores con la media y el desvío de la tabla completa, antes de partir en entrenamiento y prueba, y eso filtra información de la prueba hacia el ajuste. La corregimos y medimos cuánto cambiaba: aparece en el tercer decimal. Chico, pero real.

La tercera es la que acabamos de ver, y es la que cambió la conclusión principal.

Las tres tienen la misma forma: una parte del procedimiento mira datos que después se usan para medirlo, y el resultado mejora de mentira. Que es, en el fondo, el mismo problema que la predicción conforme resuelve en el nivel de la predicción individual.

### 43. El 97% de la variabilidad viene de cómo se parte  ·  ~2 min

Una nota metodológica que vale la pena, porque pocos trabajos la incluyen y a nosotros nos cambió una conclusión.

Cada escenario lo corrimos 25 veces, con particiones distintas. Una sola corrida no alcanza porque una partición es un sorteo: qué filas caen en entrenamiento, cuáles en calibración y cuáles en prueba cambia el resultado.

Miren los rangos de la tabla. El peldaño por publicación va de 0,769 a 0,889 según la partición; el cuarto, de 0,830 a 0,951. Y se pisan: una sola corrida del peldaño 3 puede dar 0,889 y una del 4 puede dar 0,830, y con esas dos uno habría concluido exactamente lo contrario de lo correcto. No es hipotético: la primera partición que corrimos del cuarto peldaño dio 0,830.

Medimos también de dónde viene esa variabilidad, porque hay dos fuentes de azar: cómo se parten los datos y el azar interno del bosque. Fijando la partición y variando solo la semilla del bosque, la cobertura se mueve dos puntos; variando la partición, se mueve doce. En varianza, la partición explica el 97%. Y de ahí la consecuencia práctica: si uno va a gastar cómputo, conviene gastarlo en más particiones.

### 44. Qué nos llevamos  ·  ~2 min

Cerramos con cuatro conclusiones.

La primera es que la garantía se verifica. Donde la intercambiabilidad vale, la cobertura observada fue 0,903 contra un objetivo nominal de 0,90. No es una aproximación razonable: es el valor esperado. Y vale sin suponer ninguna distribución y con la muestra que teníamos.

La segunda es la que más nos sorprendió: la predicción conforme no necesita un buen modelo. El que acierta 69 de cada 100 llega a la misma cobertura que el que acierta 82. Lo que necesita es un modelo honesto, calibrado contra datos que no vio.

La tercera es el precio, la contracara de la segunda. Cada garantía adicional cuesta conjuntos más grandes: pasar de cobertura en promedio a cobertura por clase sube la proporción de "no sé". No hay forma de obtener una garantía más fuerte sin pagarla, y el trabajo lo muestra medido en cada paso.

Y la cuarta es la lección más transferible. En tres ocasiones atribuimos a las características del problema un desvío que venía de nuestro procedimiento de evaluación. El supuesto del método es exigente, pero bastante menos exigente que la disciplina que hace falta para verificarlo sin sesgar el resultado sin darse cuenta.
