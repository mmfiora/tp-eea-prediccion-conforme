# El problema y el enfoque GLM

*12 diapositivas · 1630 palabras · unos 13 minutos hablados a 130 palabras por minuto.*

Esto es lo que se dice encima de cada diapositiva. No hace falta leerlo literal: es el punteo de lo que tiene que quedar dicho, en orden.

### 6. Los datos: 8.193 ensayos de DBAASP  ·  ~1,5 min

Los datos salen de DBAASP, la base pública de péptidos antimicrobianos, versión 4. De ahí
leemos una vista ya armada que trae 8.193 ensayos crudos.

Cada fila trae la secuencia del péptido, su estructura química completa en formato SMILES,
contra qué bacteria lo probaron, qué cepa, en qué medio de cultivo, de qué paper salió, y el
resultado: el MIC medido.

El MIC es la concentración mínima que inhibe el crecimiento de la bacteria. Cuanto más bajo,
más potente el péptido.

Y la etiqueta sale de ahí con un umbral: un péptido es activo si inhibe a 32 microgramos por
mililitro o menos, que es el umbral que se usa en la literatura del área.

### 7. Así es uno de los candidatos: RRRR con cola C14  ·  ~1 min

Para que no quede abstracto: esto es un compuesto real de la base, de los que la hipótesis va
a clasificar.

Es un tetrapéptido de cuatro argininas. A la izquierda ven la cola lipídica de catorce
carbonos, que es lo que le permite insertarse en la membrana bacteriana. Las cuatro ramas con
nitrógenos en azul son los grupos guanidinio de las argininas, que a pH fisiológico están
cargados positivamente: esa carga es la que lo atrae a la membrana bacteriana, que es
negativa. Y el extremo de abajo a la izquierda está amidado.

Peso molecular 852, sesenta átomos. Activo contra Staphylococcus epidermidis.

Los catorce descriptores que usa el modelo son justamente medidas de esto: cuánta carga
positiva tiene, qué largo es la cola, cuán hidrofóbico es.

### 8. Una fila es un ensayo, no un péptido  ·  ~1,5 min

Y acá hay un detalle que parece menor y explica la mitad del trabajo.

Una fila no es un péptido: es un ensayo. Un péptido probado contra una bacteria, en una cepa,
reportado en una publicación. Entonces el mismo péptido aparece en varias filas.

Al final de la limpieza nos quedan 3.185 filas pero solo 790 compuestos distintos. Cada
compuesto aparece en promedio cuatro veces.

¿Por qué importa? Porque si partís los datos al azar para validar, el mismo péptido queda de
los dos lados: el modelo entrena con él y después lo evaluás con él, contra otra bacteria. Eso
infla cualquier medición de performance.

Y es exactamente lo que pone en duda el supuesto de la predicción conforme. Guárdense el
número: 3.185 filas, 790 compuestos.

### 9. De 8.193 a 3.185: se va el 61%  ·  ~2 min

Este es el embudo de la preparación. Todo está en un solo script de Python y queda registrado
en un reporte, etapa por etapa.

Las dos etapas grandes son los duplicados y el panel de bacterias.

Los duplicados se llevan el 28%, y ahí hubo que tomar una decisión interesante. Dos filas son
"la misma medición" si coinciden en secuencia, especie y terminales, pero deliberadamente NO
en la cepa, porque la unidad de la decisión es "¿este compuesto sirve contra E. coli?", no
contra una cepa puntual.

Pero la cepa sí se usa para resolver contradicciones. De 1.174 claves repetidas, 224 tenían
etiquetas que se contradecían, y el 62% de esas tenía cepas distintas a los dos lados. Eso no
es desacuerdo entre laboratorios: es biología real que la clave estaba borrando.

Así que la regla es de dos niveles: conservadora adentro de una cepa, y activa contra la
especie si alguna cepa fue inhibida. Antes esto se resolvía por el orden en que la base
devolvía las filas, o sea al azar.

### 10. Un GLM son tres piezas  ·  ~1,5 min

Un modelo lineal generalizado tiene tres componentes. El aleatorio dice de qué familia viene la
respuesta, el sistemático es el predictor lineal de siempre, y el enlace es la función que
conecta la media de la respuesta con ese predictor.

La familia es la exponencial de dispersión, que es la fórmula que ven acá. Lo que importa no es
la fórmula en sí: es que de esa forma salen dos resultados que valen para cualquier miembro. La
esperanza es la derivada primera de b, y la varianza es el parámetro de dispersión por la
derivada segunda. O sea, la varianza queda escrita como una escala por una función de la media.

Por eso el GLM es un marco y no una lista de modelos sueltos: demostrás algo una vez y vale para
la normal, la Bernoulli, la Poisson y la Gamma.

¿Y por qué no alcanza una regresión lineal común con respuesta binaria? Por dos razones: una
recta puede predecir una probabilidad de 1,3, y la regresión lineal supone varianza constante
cuando en una binaria la varianza depende de la media.

### 11. La regresión logística es un GLM  ·  ~1,5 min

Acá lo verificamos. Tomás la densidad de una Bernoulli, la escribís como exponencial del
logaritmo, y lo que queda es exactamente la forma de la familia. El parámetro natural resulta
ser el logit de pi, la función b es el logaritmo de uno más e a la theta, y el parámetro de
dispersión da uno.

Esto contesta una pregunta que nos hicimos varias veces en el grupo: la regresión logística no
se parece a un GLM, es un GLM, y esta cuenta lo demuestra.

De ahí sale también que el enlace canónico es el logit. Usarlo tiene tres consecuencias: el
producto x traspuesta por y es suficiente para beta, la información observada coincide con la
esperada, y la log-verosimilitud queda cóncava. Esa última es la que nos importa: hay un solo
máximo, no hay óptimos locales. Si el máximo existe, lo encontrás. Y ese "si existe" va a ser
importante en dos diapositivas.

### 12. Se estima con IRLS  ·  ~1 min

A diferencia de la regresión lineal, acá no hay fórmula cerrada: las ecuaciones de verosimilitud
son no lineales en beta. Se resuelven iterando, con el algoritmo de mínimos cuadrados ponderados
iterados, que en cada paso resuelve una regresión lineal ponderada con pesos y respuesta de
trabajo recalculados a partir de la estimación anterior.

Es Newton-Raphson aplicado a este problema, y con enlace canónico coincide con el scoring de
Fisher, justamente porque la información observada es la esperada.

En nuestros datos converge en cuatro iteraciones.

### 13. Qué te da el GLM que un bosque no  ·  ~1,5 min

Acá está lo que el GLM aporta y un bosque no.

Cada coeficiente se interpreta como un odds ratio: e elevado al beta es por cuánto se
multiplica la chance de ser activo cuando ese descriptor sube una unidad. Para un proyecto que
quiere entender qué propiedades fisicoquímicas manejan la actividad, eso no es decoración: es
el objetivo.

Y además, de la teoría asintótica general de la familia —no de algo especial de la logística—
sale que el estimador es asintóticamente normal. De ahí salen los errores estándar, los
intervalos, los test de Wald y la devianza.

El random forest predice mejor que la logística en nuestros datos, 82% contra 69%. Y no puede
decir absolutamente nada de esto. Esa es la diferencia entre un modelo estadístico y un
predictor.

### 14. Cuando el máximo no existe: separación  ·  ~2 min

Esta es la parte que más nos enseñó del trabajo.

Dijimos que la log-verosimilitud es cóncava, así que si el máximo existe es único. El problema
es ese "si existe".

Imaginen una bacteria que aparece en una sola fila, y en esa fila el péptido dio activo. El
modelo tiene que estimar un coeficiente para esa bacteria. Si le pone 1, predice 0,80 y
acierta. Si le pone 5, predice 0,98: mejor. Si le pone 20, predice casi exactamente 1: mejor
todavía.

¿Qué lo frena? Nada. No hay ninguna otra fila de esa bacteria que haya salido inactiva y que
lo castigue por exagerar. Entonces el coeficiente crece sin límite.

Eso se llama separación, está caracterizado por Albert y Anderson en el 84, y lo que significa
es fuerte: el estimador de máxima verosimilitud no existe. No es que el algoritmo ande mal: es
que la pregunta "cuál es el efecto de esta bacteria" no tiene respuesta en esos datos.

### 15. Con 151 especies el GLM no se podía estimar  ·  ~1,5 min

Esto no es un ejemplo de libro: nos pasó.

Nuestra primera versión usaba las 151 especies que traía la base. Y el GLM se rompió: 93
coeficientes se fueron arriba de 10 en valor absoluto, que en escala logit es un odds ratio de
22.000. Trescientas seis probabilidades ajustadas quedaron pegadas a cero o a uno.

La causa está en las dos primeras filas: 46 especies aparecían una sola vez, y 93 tenían una
sola clase observada.

Recortamos al panel de nueve bacterias, que son las de la tabla 1 del manuscrito y las que se
usan de verdad para decidir un candidato. Todas esas columnas se fueron a cero: el modelo
converge en cuatro iteraciones y el coeficiente más grande es 4,15.

### 16. El bosque ajustó las 151 sin avisar nada  ·  ~1,5 min

Y acá está la moraleja, que para mí es la mejor de la primera parte.

El random forest ajustó las 151 especies sin chistar. Ningún error, ningún aviso. Te devolvía
números que parecían perfectamente normales, construidos sobre la misma información
insuficiente, solo que ahora invisible.

Entonces: los datos no estaban rotos. El diseño era demasiado ambicioso para los datos que
teníamos. Preguntarle a 46 especies medidas una sola vez cuál es su efecto no es una pregunta
contestable.

Y de los dos modelos, el único que avisó fue el GLM. La fragilidad del modelo paramétrico
funcionó como diagnóstico del diseño. El bosque nos habría dejado seguir adelante, contentos,
sin enterarnos nunca.

### 17. Todo se corrió con los dos modelos  ·  ~1,5 min

Usamos dos modelos, y todo lo que viene está corrido con los dos.

La regresión logística, que es el GLM del que veníamos hablando: Bernoulli con enlace logit. Y un
Random Forest de 300 árboles, sin ajustar hiperparámetros. En el peldaño al azar el GLM acierta
el 69% de las veces y el bosque el 82%.

Dos aclaraciones. La primera: a la predicción conforme no le importa cuál de los dos le den. Le
pasás cualquier puntaje y la garantía sale igual, y esa es justamente la propiedad que queremos
poner a prueba. Por eso incluimos al peor de los dos a propósito.

La segunda: no ajustamos hiperparámetros, y no es por comodidad. Medida con anidamiento, la
búsqueda mueve el AUC dos milésimas, mientras que medida sin anidar parecía ganar dos puntos.
Ese es el primero de los tres sesgos de selección que aparecen en la tercera parte.
