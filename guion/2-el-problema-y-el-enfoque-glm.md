# El problema y el enfoque GLM

*12 diapositivas · 1630 palabras · unos 13 minutos hablados a 130 palabras por minuto.*

Esto es lo que se dice encima de cada diapositiva. No hace falta leerlo literal: es el punteo de lo que tiene que quedar dicho, en orden.

### 6. Los datos: 8.193 ensayos de DBAASP  ·  ~1,5 min

Los datos provienen de DBAASP, la base pública de péptidos antimicrobianos, versión 4. De allí
leemos una vista ya construida que trae 8.193 ensayos crudos.

Cada fila contiene la secuencia del péptido, su estructura química completa en formato SMILES,
la bacteria contra la que se probó, la cepa, el medio de cultivo, la publicación de origen y el
resultado: el MIC medido.

El MIC es la concentración mínima que inhibe el crecimiento de la bacteria. Cuanto más bajo,
más potente es el péptido.

La etiqueta se deriva de ahí con un umbral: un péptido se considera activo si inhibe a 32
microgramos por mililitro o menos, que es el umbral habitual en la literatura del área.

### 7. Así es uno de los candidatos: RRRR con cola C14  ·  ~1 min

Para que no quede en abstracto, este es un compuesto real de la base, del tipo que la hipótesis
clasifica.

Es un tetrapéptido de cuatro argininas. A la izquierda está la cola lipídica de catorce
carbonos, que es lo que le permite insertarse en la membrana bacteriana. Las cuatro ramas con
nitrógenos en azul son los grupos guanidinio de las argininas, que a pH fisiológico están
cargados positivamente: esa carga es la que lo atrae hacia la membrana bacteriana, que es
negativa. El extremo C está amidado.

Peso molecular 852, sesenta átomos pesados. Activo contra Staphylococcus epidermidis.

Los catorce descriptores que usa el modelo son justamente medidas de estas propiedades: la
carga positiva, el largo de la cola, la hidrofobicidad.

### 8. Una fila es un ensayo, no un péptido  ·  ~1,5 min

Hay acá un detalle que parece menor y que explica buena parte del trabajo.

Una fila no es un péptido: es un ensayo. Un péptido probado contra una bacteria, en una cepa,
reportado en una publicación. En consecuencia, el mismo péptido aparece en varias filas.

Al final de la limpieza quedan 3.185 filas y solo 790 compuestos distintos. Cada compuesto
aparece, en promedio, cuatro veces.

Esto importa porque, si se parten los datos al azar para validar, el mismo péptido queda de
ambos lados: el modelo entrena con él y después se lo evalúa con él, contra otra bacteria. Eso
infla cualquier medición de desempeño.

Y es exactamente lo que pone en duda el supuesto de la predicción conforme. Conviene retener
los dos números: 3.185 filas, 790 compuestos.

### 9. De 8.193 a 3.185: se va el 61%  ·  ~2 min

Este es el embudo de la preparación. Está resuelto en un único script de Python y queda
registrado en un reporte, etapa por etapa.

Las dos etapas que más filas descartan son los duplicados y el panel de bacterias.

Los duplicados se llevan el 28%, y ahí hubo que tomar una decisión de criterio. Dos filas se
consideran la misma medición si coinciden en secuencia, especie y terminales, pero
deliberadamente no en la cepa, porque la unidad de la decisión es si el compuesto sirve contra
E. coli, no contra una cepa puntual.

La cepa sí se usa para resolver contradicciones. De 1.174 claves repetidas, 224 tenían etiquetas
contradictorias, y el 62% de esas tenía cepas distintas de cada lado. Eso no es desacuerdo entre
laboratorios: es variabilidad biológica real que la clave estaba borrando.

La regla quedó entonces en dos niveles: conservadora dentro de una cepa, y activa contra la
especie si alguna cepa fue inhibida. Antes esto se resolvía según el orden en que la base
devolvía las filas, es decir, de manera arbitraria.

### 10. Un GLM son tres piezas  ·  ~1,5 min

Un modelo lineal generalizado tiene tres componentes. El aleatorio indica de qué familia
proviene la respuesta; el sistemático es el predictor lineal habitual; y el enlace es la función
que conecta la media de la respuesta con ese predictor.

La familia es la exponencial de dispersión, que es la expresión que aparece en pantalla. Lo
relevante no es la fórmula en sí, sino que de esa forma se derivan dos resultados válidos para
cualquier miembro: la esperanza es la derivada primera de b, y la varianza es el parámetro de
dispersión por la derivada segunda. Es decir, la varianza queda escrita como una escala por una
función de la media.

Por eso el GLM es un marco y no una colección de modelos sueltos: una demostración hecha una vez
vale para la normal, la Bernoulli, la Poisson y la Gamma.

Queda por explicar por qué no alcanza una regresión lineal con respuesta binaria. Por dos
motivos: una recta puede predecir una probabilidad de 1,3, y la regresión lineal supone varianza
constante cuando en una variable binaria la varianza depende de la media.

### 11. La regresión logística es un GLM  ·  ~1,5 min

Acá lo verificamos. Se toma la densidad de una Bernoulli, se la escribe como exponencial del
logaritmo, y lo que queda es exactamente la forma de la familia. El parámetro natural resulta
ser el logit de pi, la función b es el logaritmo de uno más e a la theta, y el parámetro de
dispersión vale uno.

Esto responde una pregunta que nos hicimos varias veces en el grupo: la regresión logística no
se asemeja a un GLM, es un GLM, y esta derivación lo demuestra.

De ahí se obtiene también que el enlace canónico es el logit. Usarlo tiene tres consecuencias:
el producto x traspuesta por y es suficiente para beta, la información observada coincide con la
esperada, y la log-verosimilitud resulta cóncava. Esta última es la que nos interesa: hay un
único máximo y no hay óptimos locales. Si el máximo existe, se lo encuentra. Ese "si existe"
será importante dos diapositivas más adelante.

### 12. Se estima con IRLS  ·  ~1 min

A diferencia de la regresión lineal, acá no hay solución cerrada: las ecuaciones de
verosimilitud son no lineales en beta. Se resuelven iterando, mediante el algoritmo de mínimos
cuadrados ponderados iterados, que en cada paso resuelve una regresión lineal ponderada con
pesos y respuesta de trabajo recalculados a partir de la estimación anterior.

Es Newton-Raphson aplicado a este problema y, con enlace canónico, coincide con el scoring de
Fisher, precisamente porque la información observada es igual a la esperada.

En nuestros datos converge en cuatro iteraciones.

### 13. Qué te da el GLM que un bosque no  ·  ~1,5 min

Acá está lo que aporta el GLM y un bosque no puede aportar.

Cada coeficiente se interpreta como un odds ratio: e elevado a beta es el factor por el que se
multiplica la chance de ser activo cuando ese descriptor aumenta una unidad. Para un proyecto
que busca entender qué propiedades fisicoquímicas gobiernan la actividad, eso no es accesorio:
es el objetivo.

Además, de la teoría asintótica general de la familia —no de algo particular de la logística—
se obtiene que el estimador es asintóticamente normal. De ahí salen los errores estándar, los
intervalos, los test de Wald y la devianza.

El Random Forest predice mejor que la logística en nuestros datos, 82% contra 69%, y no puede
decir nada de todo esto. Esa es la diferencia entre un modelo estadístico y un predictor.

### 14. Cuando el máximo no existe: separación  ·  ~2 min

Esta es la parte del trabajo que más nos enseñó.

Dijimos que la log-verosimilitud es cóncava, de modo que si el máximo existe es único. El
problema está en ese "si existe".

Consideren una bacteria que aparece en una sola fila, y que en esa fila el péptido resultó
activo. El modelo debe estimar un coeficiente para esa bacteria. Si le asigna 1, predice 0,80 y
acierta. Si le asigna 5, predice 0,98, y acierta más. Si le asigna 20, predice prácticamente 1,
y acierta todavía más.

Nada lo detiene. No hay ninguna otra fila de esa bacteria que haya resultado inactiva y penalice
la exageración. El coeficiente crece sin límite.

Eso se denomina separación, está caracterizado por Albert y Anderson en 1984, y su consecuencia
es fuerte: el estimador de máxima verosimilitud no existe. No es que el algoritmo falle; es que
la pregunta por el efecto de esa bacteria no tiene respuesta en esos datos.

### 15. Con 151 especies el GLM no se podía estimar  ·  ~1,5 min

Esto no es un ejemplo de manual: nos ocurrió.

Nuestra primera versión usaba las 151 especies que trae la base, y el GLM no se pudo estimar: 93
coeficientes superaron 10 en valor absoluto, que en escala logit equivale a un odds ratio de
22.000. Trescientas seis probabilidades ajustadas quedaron pegadas a cero o a uno.

La causa está en las dos primeras filas de la tabla: 46 especies aparecían una sola vez, y 93
tenían una sola clase observada.

Recortamos al panel de nueve bacterias, que son las de la tabla 1 del manuscrito y las que
efectivamente se usan para decidir sobre un candidato. Todas esas columnas pasaron a cero: el
modelo converge en cuatro iteraciones y el coeficiente mayor es 4,15.

### 16. El bosque ajustó las 151 sin avisar nada  ·  ~1,5 min

Y acá está la conclusión de la primera parte.

El Random Forest ajustó las 151 especies sin producir ningún error ni advertencia. Devolvía
números de apariencia normal, construidos sobre la misma información insuficiente, solo que
ahora invisible.

Es decir: los datos no estaban mal. El diseño era demasiado ambicioso para los datos
disponibles. Preguntar por el efecto de 46 especies medidas una sola vez no es una pregunta
contestable.

Y de los dos modelos, el único que lo advirtió fue el GLM. La fragilidad del modelo paramétrico
funcionó como diagnóstico del diseño. El bosque nos habría permitido seguir adelante sin
enterarnos.

### 17. Todo se corrió con los dos modelos  ·  ~1,5 min

Usamos dos modelos, y todo lo que sigue está corrido con ambos.

La regresión logística, que es el GLM del que veníamos hablando: Bernoulli con enlace logit. Y
un Random Forest de 300 árboles, sin ajuste de hiperparámetros. En el peldaño al azar, el GLM
acierta el 69% de las veces y el bosque el 82%.

Dos aclaraciones. La primera: a la predicción conforme le resulta indistinto cuál de los dos se
le provea. Admite cualquier puntaje y la garantía se sostiene igual. Esa es justamente la
propiedad que queremos poner a prueba, y por eso incluimos deliberadamente al menos preciso de
los dos.

La segunda: no ajustamos hiperparámetros, y no es por comodidad. Medida con anidamiento, la
búsqueda mueve el AUC dos milésimas, mientras que medida sin anidar parecía ganar dos puntos.
Ese es el primero de los tres sesgos de selección que aparecen en la tercera parte.
