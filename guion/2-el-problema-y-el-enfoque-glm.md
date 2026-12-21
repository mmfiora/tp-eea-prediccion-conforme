# El problema y el enfoque GLM

*12 diapositivas · 1744 palabras · unos 13 minutos hablados a 130 palabras por minuto.*

Esto es lo que se dice encima de cada diapositiva. No hace falta leerlo literal: es el punteo de lo que tiene que quedar dicho, en orden.

### 6. Los datos: 8.193 ensayos de DBAASP  ·  ~1 min

Los datos provienen de DBAASP, la base pública de péptidos antimicrobianos, en su versión 4: 8.193 ensayos crudos.

Cada fila contiene la secuencia del péptido, su estructura en formato SMILES, la bacteria, la cepa, el medio de cultivo, la publicación de origen y el MIC medido, que es la concentración mínima que inhibe el crecimiento: cuanto más bajo, más potente.

De allí se deriva la etiqueta mediante un umbral: activo es el péptido que inhibe a 32 microgramos por mililitro o menos, el umbral habitual en la literatura del área. El problema queda planteado como una clasificación binaria, y activo e inactivo son las dos etiquetas de todo el resto del trabajo.

### 7. Así es uno de los candidatos: RRRR con cola C14  ·  ~1 min

Este es un compuesto real de la base, y corresponde al tipo de péptido anfifílico descrito al comienzo, con sus dos regiones a la vista.

A la izquierda la cola: catorce carbonos, la región hidrofóbica, la que se inserta entre los lípidos de la membrana. A la derecha la cabeza: cuatro argininas. Las cuatro ramas verticales con nitrógenos en azul son sus grupos guanidinio, que a pH fisiológico están protonados y aportan una carga positiva cada uno. Y no hay ninguna carga negativa que las compense: el extremo C está amidado, de modo que no presenta carboxilato, y el extremo N está ocupado por la cola. La carga neta resulta de cuatro.

Pesa 852, tiene sesenta átomos pesados y figura como activo contra Staphylococcus epidermidis.

Esto importa para entender qué información usa el modelo: los catorce descriptores que empleamos miden estas mismas propiedades, la carga positiva, el largo de la cola y la hidrofobicidad del conjunto.

### 8. Una fila es un ensayo, no un péptido  ·  ~1 min

Hay un detalle que parece menor y explica buena parte del trabajo.

Una fila no es un péptido: es un ensayo. Un péptido contra una bacteria, en una cepa, reportado en una publicación. Como un mismo péptido se ensaya contra varias bacterias, aparece en varias filas: al final de la limpieza quedan 3.185 filas y solo 790 compuestos distintos, cuatro filas por compuesto en promedio.

Por qué importa: si para validar se parten estas filas al azar, el mismo péptido queda de los dos lados; el modelo entrena con él contra una bacteria y se lo evalúa con el mismo péptido contra otra. No es un dato nuevo sino casi el mismo dato, y eso infla cualquier medición de desempeño.

Y es exactamente lo que pondrá en duda el supuesto de la predicción conforme. Conviene retener los dos números: 3.185 filas, 790 compuestos.

### 9. De 8.193 a 3.185: se va el 61%  ·  ~1,5 min

Este es el embudo de la preparación de los datos, resuelto en un único script y registrado etapa por etapa. Las dos etapas que más filas descartan son los duplicados y el panel de bacterias, que consiste en restringirse a nueve especies; el motivo de ese recorte se trata dos diapositivas más adelante.

Los duplicados se llevan el 28%, y allí hubo que adoptar un criterio. Dos filas son la misma medición si coinciden en secuencia, especie y terminales, pero deliberadamente no se les exige coincidir en la cepa, porque la decisión que se busca tomar es si el compuesto sirve contra E. coli, no contra una cepa puntual.

La cepa sí se usa para resolver las contradicciones, y este es el dato que justifica el criterio: de 1.174 claves repetidas, 224 figuraban como activas en una fila e inactivas en otra, y el 62% de esas tenía cepas distintas de cada lado. Eso no es desacuerdo entre laboratorios: es variabilidad biológica que la clave estaba borrando. La regla quedó en dos niveles: conservadora dentro de una misma cepa, y activa contra la especie si alguna cepa fue inhibida.

### 10. Un GLM son tres piezas  ·  ~1 min

Un modelo lineal generalizado se compone de tres elementos: el aleatorio indica de qué familia proviene la respuesta, el sistemático es el predictor lineal habitual, y el enlace es la función que conecta la media de la respuesta con ese predictor.

La familia es la exponencial de dispersión, que es la expresión en pantalla. Lo relevante no es la fórmula en sí, sino que cualquier distribución que admita esa forma hereda su esperanza y su varianza de dos derivadas de b. Por eso el GLM constituye un marco y no una colección de modelos sueltos: una demostración realizada una sola vez vale luego para la normal, la Bernoulli, la Poisson y la Gamma.

Queda justificar por qué no alcanzaba con una regresión lineal, siendo la respuesta binaria. Por dos motivos: una recta no está acotada y puede predecir una probabilidad de 1,3, y la regresión lineal supone varianza constante, mientras que en una variable binaria la varianza depende de la media.

### 11. La regresión logística es un GLM  ·  ~1 min

Aquí lo verificamos. Se toma la densidad de una Bernoulli, se la reescribe como exponencial del logaritmo y se obtiene exactamente la forma de la familia anterior, con el logit de pi como parámetro natural. Esto responde una pregunta que nos planteamos varias veces en el grupo: la regresión logística no se asemeja a un GLM, es un GLM, y esta derivación lo demuestra.

De allí se obtiene también que el enlace canónico es el logit, que es el que utilizamos, y de sus tres consecuencias nos interesa una: la log-verosimilitud resulta cóncava. Si es cóncava existe un único máximo, de modo que si el máximo existe, se lo encuentra. Ese "si existe" será importante dos diapositivas más adelante.

### 12. Se estima con IRLS  ·  ~0,5 min

Aquí no existe una fórmula cerrada que despeje beta, porque las ecuaciones de verosimilitud son no lineales. Es necesario iterar.

El algoritmo se denomina mínimos cuadrados ponderados iterados, y procede de la siguiente manera: cada paso resuelve una regresión lineal ponderada común, con pesos recalculados a partir de la estimación anterior, hasta que los coeficientes dejan de modificarse. Con enlace canónico coincide con el scoring de Fisher.

En nuestros datos converge en cuatro iteraciones.

### 13. Qué aporta el GLM y un bosque no  ·  ~1,5 min

Aquí está lo que aporta el GLM y que un modelo de caja negra no puede aportar.

En primer lugar, cada coeficiente admite interpretación: e elevado a beta es el odds ratio, el factor por el que se multiplica la chance de que el péptido sea activo cuando ese descriptor aumenta una unidad. Para un proyecto que busca entender qué propiedades gobiernan la actividad, eso no es accesorio: es el objetivo.

En segundo lugar, de la teoría asintótica general de la familia se obtiene que el estimador es asintóticamente normal, y de allí se desprenden los errores estándar, los intervalos de confianza, los test de Wald y la devianza.

Para comparar utilizamos un Random Forest, que es el segundo modelo del trabajo y que presentamos unas diapositivas más adelante. Predice mejor, acierta el 82% frente al 69% de la logística, y sin embargo no puede decir nada de lo anterior: no tiene coeficientes que interpretar ni distribución asintótica de la cual obtener un intervalo. Esa es la diferencia entre un modelo estadístico y un predictor.

### 14. Cuando el máximo no existe: separación  ·  ~1,5 min

Esta es la parte del trabajo que más nos enseñó.

Señalamos que la log-verosimilitud es cóncava, de modo que si el máximo existe es único. El problema está en ese "si existe", y se aprecia con un caso concreto.

Considérese una bacteria que aparece en una sola fila, y que en esa fila el péptido resultó activo. Como la especie entra al modelo como variable, hay que estimarle un coeficiente. Obsérvese la escala en pantalla: con 1 predice 0,80 y acierta, con 5 predice 0,98 y acierta más, con 20 predice prácticamente 1 y acierta todavía más. Nada lo detiene, porque no existe ninguna otra fila de esa bacteria que haya resultado inactiva y penalice la exageración: el coeficiente crece sin límite.

Eso se llama separación, está caracterizado por Albert y Anderson en 1984, y su consecuencia es fuerte: el estimador de máxima verosimilitud no existe. No es que el algoritmo falle; es que la pregunta por el efecto de esa bacteria no tiene respuesta en esos datos.

### 15. Con 151 especies el GLM no se podía estimar  ·  ~1 min

Y no es un ejemplo de manual: nos ocurrió.

Nuestra primera versión usaba las 151 especies de la base, cada una como categoría, y el GLM no se pudo estimar. Los síntomas son los de la tabla: 93 coeficientes superaron 10 en valor absoluto, que en escala logit equivale a un odds ratio de 22.000, y 306 probabilidades ajustadas quedaron pegadas a cero o a uno. La causa está en las dos primeras filas, y es la separación de la diapositiva anterior: 46 especies aparecían una sola vez y 93 tenían una sola clase observada.

Recortamos al panel de nueve bacterias, que son las de la tabla 1 del manuscrito y las que efectivamente se usan para decidir sobre un candidato. Con ese recorte todas las columnas de síntomas pasaron a cero: el modelo converge en cuatro iteraciones y el coeficiente mayor es 4,15, ya interpretable.

### 16. El bosque ajustó las 151 sin avisar nada  ·  ~1 min

Y aquí está la conclusión de la primera parte.

Con esas mismas 151 especies, el Random Forest ajustó sin producir ningún error ni ninguna advertencia. Devolvió valores de apariencia normal, construidos sobre la misma información insuficiente, solo que ahora el problema quedaba invisible.

La lectura es la siguiente: los datos no estaban mal, el diseño era demasiado ambicioso para los datos disponibles. Preguntar por el efecto de 46 especies medidas una sola vez no es una pregunta contestable para ningún método.

Pero de los dos modelos, el único que lo advirtió fue el GLM. Su fragilidad funcionó como diagnóstico del diseño: al no poder estimarse, nos obligó a revisar qué le estábamos pidiendo.

### 17. Todo se corrió con los dos modelos  ·  ~1,5 min

Esta diapositiva establece algo que rige para todo lo que sigue: usamos dos modelos, y la totalidad de los resultados está calculada dos veces, una con cada uno.

El primero es la regresión logística, el GLM del que veníamos hablando. El segundo, un Random Forest de 300 árboles, sin ajuste de hiperparámetros. En el escenario más benigno de la tercera parte, el que parte las filas al azar, la logística acierta el 69% y el Random Forest el 82%.

El motivo de usar dos es el siguiente: a la predicción conforme le resulta indistinto cuál se le provea, admite cualquier puntaje y la garantía se sostiene igual. Esa es precisamente la propiedad que queremos poner a prueba, y la única manera de hacerlo es proveerle un modelo de buen desempeño y uno de desempeño menor, y verificar si con ambos cumple.

Y respecto de los hiperparámetros, que no ajustamos: medida con validación anidada, la búsqueda desplaza el AUC en dos milésimas; medida sin anidar, aparentaba una ganancia de dos puntos. Esa diferencia es el primero de los tres sesgos de selección que se tratan en la tercera parte.
