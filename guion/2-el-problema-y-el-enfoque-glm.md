# El problema y el enfoque GLM

*12 diapositivas · 2313 palabras · unos 18 minutos hablados a 130 palabras por minuto.*

Esto es lo que se dice encima de cada diapositiva. No hace falta leerlo literal: es el punteo de lo que tiene que quedar dicho, en orden.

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
