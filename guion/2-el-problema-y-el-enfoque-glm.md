# El problema y el enfoque GLM

*12 diapositivas · 1650 palabras · unos 13 minutos hablados a 130 palabras por minuto.*

Esto es lo que se dice encima de cada diapositiva. No hace falta leerlo literal: es el punteo de lo que tiene que quedar dicho, en orden.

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
