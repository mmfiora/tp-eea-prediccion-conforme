# Guion completo

*40 diapositivas · 5740 palabras · unos 44 minutos hablados a 130 palabras por minuto.*

Esto es lo que se dice encima de cada diapositiva. No hace falta leerlo literal: es el punteo de lo que tiene que quedar dicho, en orden.

---

## Apertura

*Diapositivas 2 a 4 · unos 3 minutos.*

### 2. El problema  ·  ~1 min

Arrancamos con el problema concreto, que no es abstracto: viene de un proyecto real de
búsqueda de péptidos antimicrobianos.

Tenés un modelo que te dice "este péptido es activo contra E. coli con probabilidad 0,87". Y
con eso tenés que decidir si lo mandás a sintetizar, que cuesta tiempo y plata.

La pregunta que nos hicimos es la más básica de todas: ¿qué significa ese 0,87? Uno esperaría
que si el modelo dice 0,87 mil veces, acierte unas 870. Y resulta que casi nunca es así. Ese
número sale de un modelo ajustado a datos, no de ninguna garantía.

Todo el trabajo sale de esa pregunta.

### 3. No compiten: contestan preguntas distintas  ·  ~1,5 min

El tema que elegimos de la lista de la cátedra es la comparación entre el enfoque GLM y la
predicción conforme.

Lo primero que hay que aclarar es a qué nivel se compara. No comparamos dos modelos:
comparamos dos marcos, y los dos contestan la misma pregunta —de dónde sale la
incertidumbre— de maneras opuestas.

El GLM te da una garantía que depende de que el modelo esté bien especificado. A cambio te da
mucho: errores estándar, intervalos de confianza, test sobre los coeficientes. Supuestos
fuertes, conclusiones fuertes.

La predicción conforme casi no pide nada: un solo supuesto, la intercambiabilidad. A cambio
te da una sola cosa, pero te la da con muestra finita y sin suponer ninguna distribución.
Supuestos débiles, conclusiones débiles.

La conclusión del trabajo es que no compiten. El GLM contesta "qué maneja la actividad"; el
conforme contesta "cuánta confianza le tengo a este péptido".

### 4. La hipótesis, en tres preguntas  ·  ~1 min

La hipótesis del trabajo es la promesa del método, y la desarmamos en tres preguntas que son
las tres partes de los resultados.

La primera es la obvia: ¿se cumple ese promedio? La respuesta va a ser que sí, y clavado,
cuando el supuesto se cumple.

La segunda es más fina: ese 90% es un promedio sobre todo. ¿Se cumple también adentro de cada
clase, o hay una clase que se está llevando puesta a la otra?

Y la tercera es la que importa en la práctica: uno no sintetiza todos los candidatos,
sintetiza los diez o veinte mejores. ¿La garantía vale ahí?

Spoiler: la primera da que sí, la segunda da que no, y la tercera da que a veces.

---

## El problema y el enfoque GLM

*Diapositivas 6 a 17 · unos 13 minutos.*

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

---

## La predicción conforme

*Diapositivas 19 a 30 · unos 12 minutos.*

### 19. “El modelo dice 0,9” no es “hay 90% de chance”  ·  ~1 min

Volvemos a la pregunta del principio, ahora con un número.

La regresión logística, quedándose con la etiqueta más probable, acierta el 69% de las veces.
Pero sus probabilidades sugieren bastante más: el modelo reparte números como 0,9 y 0,95 con
mucha soltura.

Esa es la brecha. "El modelo dice 0,9" y "hay 90% de chance" no son la misma afirmación, y
ninguna implica la otra. Un modelo puede ordenar perfectamente los candidatos y tener
probabilidades completamente mal calibradas.

La predicción conforme ataca exactamente eso, y lo hace sin tocar el modelo.

### 20. La idea: un conjunto, no una etiqueta  ·  ~1,5 min

El cambio de perspectiva es este: en vez de devolver una etiqueta, devolvés un conjunto de
etiquetas.

Si el conjunto trae una sola, el método se la está jugando. Si trae las dos, está diciendo "no
sé": no tiene evidencia suficiente para descartar ninguna. Y si viene vacío, está diciendo algo
todavía más fuerte: que este caso no se parece a nada de lo que vio.

Lo elegante es que la incertidumbre no se comunica con un número al costado que uno puede
ignorar. Se comunica con el tamaño del conjunto. Si el método no sabe, te lo dice haciendo el
conjunto más grande.

Y la promesa es sobre el conjunto: la etiqueta verdadera cae adentro el 90% de las veces.

### 21. Intercambiabilidad: el único supuesto  ·  ~2 min

Este es el supuesto, y es el único.

Intercambiable quiere decir que si barajás el orden de tus datos, la distribución conjunta no
cambia. Ninguna observación tiene un lugar privilegiado.

Dos cosas que conviene subrayar.

La primera: no es lo mismo que independencia, y es estrictamente más débil. Todo lo que es
independiente e idénticamente distribuido es intercambiable, pero no al revés. Los datos pueden
estar correlacionados y ser igual intercambiables, siempre que ninguno sea especial.

La segunda: es el único supuesto. No se pide normalidad, no se pide tamaño de muestra, y sobre
todo no se pide que el modelo esté bien especificado. El modelo puede ser pésimo y la garantía
vale igual. Eso lo vamos a ver medido.

### 22. El puntaje de disconformidad  ·  ~1,5 min

La pieza siguiente es el puntaje de disconformidad, que mide cuán raro es un par de datos para
el modelo.

Nosotros usamos el más simple: uno menos la probabilidad que el modelo le asignó a la etiqueta
verdadera. Si el modelo decía activo con 0,95 y era activo, el puntaje es 0,05, muy bajo: le
pegó. Si decía activo con 0,20 y era activo, el puntaje es 0,80: le erró feo.

Fíjense que el puntaje usa la etiqueta verdadera, así que solo se puede calcular donde la
conocés. Por eso hace falta un conjunto de calibración.

Y algo importante: la elección del puntaje no afecta la validez de la garantía. Cualquier
función sirve. Lo que sí afecta es la eficiencia, o sea cuán chicos salen los conjuntos.

### 23. La vara: ordenás los puntajes y cortás  ·  ~2 min

La vara es el cuantil de los puntajes de calibración: ordenás los puntajes y te quedás con el
que está en la posición k.

Y el detalle más lindo del método está en esa k. No es n por 0,90: es n más uno por 0,90.

Ese más uno es el caso nuevo. La idea es que no tenés n puntajes, tenés n más uno: los n de
calibración más el del caso que todavía no viste. El cuantil se toma sobre esa población de n
más uno, aunque solo conozcas n de ellos.

Eso es lo que hace que la garantía valga con muestra finita. Sin el más uno tendrías el cuantil
empírico común y la cobertura sería solo asintótica. Con el más uno vale para cualquier n. Es
una corrección de un solo carácter que cambia la naturaleza del teorema.

Y hay un piso aritmético: si tenés menos de nueve puntos de calibración, la posición que
habría que elegir se pasa del último puntaje que tenés, y no existe ninguna vara válida. Con
alpha de 0,10 necesitás al menos nueve puntos para poder prometer 90%.

### 24. Por qué funciona: contar posiciones  ·  ~2 min

Y este es el teorema, que es sorprendentemente simple.

Si los n más uno puntajes son intercambiables, entonces cuando los ordenás de menor a mayor, el
puntaje del caso nuevo tiene la misma chance de caer en cualquiera de las n más uno posiciones.
No hay ninguna razón para que prefiera una.

Entonces la probabilidad de que caiga por arriba de la posición k es a lo sumo alpha. Y "caer
por arriba de la vara" es exactamente "la verdad se escapó del conjunto". De ahí sale la
cobertura.

Y hay una cota superior también: si los puntajes no tienen empates, la cobertura no se pasa de
uno menos alpha más uno sobre n más uno. O sea que el método no sobrecubre: te da
aproximadamente lo que pediste, no de más.

Lo que quiero que quede es que esta demostración es combinatoria. Es contar posiciones. Por eso
la garantía es libre de distribución.

### 25. La vara sobre nuestros datos: q = 0,683  ·  ~1,5 min

Esto es el método corriendo sobre nuestros datos, para que se vea que no es abstracto.

En esta partición hay 717 puntajes de calibración. La k da 647. Ordenamos los 717 puntajes y
miramos cuál cayó en la posición 647: 0,683. Esa es la vara.

Como el puntaje era uno menos la probabilidad de la etiqueta verdadera, la vara se traduce en
un umbral de probabilidad: uno menos 0,683 da 0,317.

Y la regla de decisión queda así de simple: toda etiqueta a la que el modelo le dé probabilidad
mayor o igual a 0,317 entra al conjunto.

Fíjense que los puntajes alrededor de la posición 647 están muy juntos, entre 0,670 y 0,691.
Eso quiere decir que el cuantil es estable.

### 26. Una etiqueta entra si supera 0,317  ·  ~1,5 min

Y así se aplica la vara, caso por caso.

Los dos primeros son fáciles: el modelo está muy seguro, una sola etiqueta pasa el umbral.

El tercero es el interesante, y explica de dónde sale el precio del método. El modelo dice
activo con 0,678. Si le hiciéramos caso al modelo solo, contestaría activo y listo. Pero la
probabilidad de inactivo es 0,322, y el umbral es 0,317. Por cinco milésimas, inactivo también
entra al conjunto.

Ese es un "no sé". Y todos los "no sé" del método son casos como ese: el modelo tenía una
opinión, pero no lo suficientemente fuerte como para que la vara lo dejara descartar la otra
etiqueta.

En este peldaño eso pasa en el 52% de los casos. Ese es el precio.

### 27. Cuidado con qué quiere decir ese 90%  ·  ~2 min

Esta diapositiva está acá porque es el error de comunicación más fácil de cometer, y lo
cometimos nosotros en la primera versión del trabajo.

La garantía es marginal. Quiere decir que si repetís el procedimiento sobre casos nuevos, en
promedio el 90% de los conjuntos va a contener la etiqueta verdadera.

No quiere decir que para este péptido en particular haya 90% de probabilidad de que la
respuesta sea la que dice el conjunto. Esa es una afirmación sobre un caso individual, y el
método no la hace.

Nosotros teníamos la frase de abajo en las tablas, y la sacamos. Un conjunto que trae solo
activo no es "activo con 90% de confianza": es "este caso cayó del lado donde el método se la
juega". Es más modesto, y es lo que efectivamente se puede sostener.

### 28. La cobertura condicional es imposible  ·  ~2 min

Acá está el límite teórico del método, y conviene conocerlo.

Uno querría cobertura condicional: que para cada péptido concreto el 90% valga. Eso sería mucho
más útil que un promedio.

Y resulta que es imposible. Hay una serie de resultados —Vovk en 2012, Lei y Wasserman en 2014,
Foygel Barber y coautores en 2021— que muestran que, sin supuestos de distribución, cualquier
método con cobertura condicional válida tiene que producir intervalos de longitud infinita. O
sea, inútiles. No es una limitación de la predicción conforme: es un resultado de imposibilidad
sobre el problema.

Lo que sí se puede es algo intermedio: cobertura condicional a grupos, siempre que los grupos
los elijas de antemano y no después de ver los datos. Esa es la idea de Mondrian.

Y es también el motivo de que la tercera pregunta del trabajo, la del decil superior, sea una
pregunta legítima y no una trivialidad.

### 29. Mondrian: una vara por clase  ·  ~1,5 min

Mondrian es la variante que reparte la garantía por grupos. Nosotros usamos la clase como
grupo.

El procedimiento es el mismo, con un bucle encima: para cada clase, filtrás los casos de
calibración de esa clase, calculás el cuantil solo con ellos, y tenés una vara propia.

Lo que te compra es una garantía más fuerte: 90% adentro de cada clase, no 90% en promedio.

Y hay un caso que vale la pena mencionar. Si una clase no tiene suficientes datos de
calibración —menos de nueve, como dijimos— no hay vara posible, y entonces la etiqueta entra
siempre. Es la decisión correcta. Lo contrario, dejarla afuera, sería afirmar algo que no se
puede sostener.

### 30. La vara única era injusta con los inactivos  ·  ~2 min

Y acá se ve el mecanismo completo, en dos números.

Con Mondrian, la vara de los activos da 0,545 y la de los inactivos 0,778. ¿Por qué la de los
inactivos es más larga? Porque se calcula con los casos inactivos de calibración, donde el
modelo se equivoca más. La vara mide la dificultad real de cada clase, por separado.

Traducido a umbrales, y comparado con la vara única de 0,317: para que entre la etiqueta
activo, Mondrian pide 0,455, más exigente. Para que entre inactivo, pide apenas 0,222, mucho
más permisivo.

Entonces lo que pasaba con una sola vara es esto: era demasiado estricta para los inactivos,
que se escapaban del conjunto, y demasiado generosa para los activos, que entraban de más. El
promedio salía bien porque una clase compensaba a la otra.

Mondrian pone cada vara donde corresponde. En la tercera parte van a ver el efecto medido.

---

## ¿Se cumple la garantía?

*Diapositivas 32 a 44 · unos 16 minutos.*

### 32. Se parte en tres, no en dos  ·  ~1,5 min

Lo primero es que la predicción conforme necesita tres conjuntos de datos, no dos. El de
entrenamiento, donde el modelo aprende. El de calibración, de donde sale la vara. Y el de
prueba, donde se verifica si la promesa se cumple.

¿Por qué hace falta el del medio? Porque la vara mide cuánto se equivoca el modelo. Si la
calculáramos con los mismos datos con los que se entrenó, el modelo ya los vio, se equivoca
poco, y la vara saldría demasiado corta. Los conjuntos quedarían chicos y la garantía no se
cumpliría.

Ese es el precio estructural del método: resignás un pedazo de los datos que podrías haber
usado para entrenar.

Y sobre esa partición en tres armamos cuatro escenarios, cada uno más exigente que el anterior.
A eso le llamamos la escalera de validación.

### 33. La escalera: cuatro peldaños  ·  ~1 min

Esta es la escalera.

El primer peldaño parte filas al azar, y contesta "¿funciona con otra fila de esta misma
tabla?". El segundo aparta compuestos enteros: "¿funciona con un péptido que nunca vi?". El
tercero aparta publicaciones: "¿funciona con un péptido de otro laboratorio, con otro medio de
cultivo y otras cepas?". Y el cuarto, además, aparta publicaciones para calibrar.

En la diapositiva que sigue está medido que cada peldaño hace lo que promete.

### 34. Cada peldaño hace lo que promete  ·  ~2,5 min

Esta tabla cuenta compuestos y publicaciones que quedan de los dos lados, y es la que más me
gusta del trabajo porque muestra que cada peldaño hace lo que promete, medido.

En el peldaño al azar, 444 compuestos quedan de los dos lados: el modelo entrena con un péptido
y después lo evalúan con el mismo péptido contra otra bacteria.

El segundo aparta compuestos enteros, y esa columna se va a cero. El tercero aparta
publicaciones, y se va también la columna de publicaciones.

Y ahora miren la última columna, que es la que nos cambió el trabajo. En los tres primeros
peldaños la calibración comparte entre 92 y 121 publicaciones con el entrenamiento. De 174 que
hay en total. O sea que nos esforzábamos muchísimo en separar la prueba, y mientras tanto
calibrábamos con datos que el modelo prácticamente conocía. Y la vara sale justo de ese lado.

El cuarto peldaño pone esa columna en cero. Eso lo agregamos después de una revisión interna
del grupo, y fue el cambio más importante que hicimos.

### 35. Cubrir el 90% es trivial si contestás siempre “no sé”  ·  ~1,5 min

Acá va la advertencia metodológica más importante del trabajo.

Medimos dos cosas centrales: la cobertura, que es cuántas veces la verdad quedó adentro del
conjunto, y el tamaño del conjunto, que es el precio.

Y se leen juntas, siempre, porque la cobertura sola no puede evaluar nada. Un método que
devuelva siempre el conjunto con las dos etiquetas tiene cobertura 100%. Cumple la promesa a la
perfección y es completamente inútil.

Por eso en todas nuestras tablas la cobertura y el "no sé" van en el mismo cuadro. Si ven un
0,90 sin el tamaño al lado, falta la mitad de la información.

Además medimos la cobertura adentro de cada clase y en el decil superior del ranking, que son
las dos preguntas finas de la hipótesis.

### 36. El modelo malo también llega al 90%  ·  ~2 min

Primer resultado, y es el que confirma la teoría.

En el peldaño al azar, donde el supuesto se cumple por construcción, la predicción conforme da
0,902 con la logística y 0,903 con el bosque. El objetivo era 0,90. Clavado, en los dos.

Miren las barras azules, que son los modelos solos: 0,691 la logística y 0,821 el bosque. Esos
son sus porcentajes de acierto, y están lejísimos del 90% que sus probabilidades sugerían.

Lo que quiero que se vea es esto: el modelo malo también llega al 90%. La logística, que acierta
69 de cada 100, con conforme cubre 90 de cada 100. No hubo que mejorar el modelo, no hubo que
reentrenar nada. Las probabilidades son exactamente las mismas. Lo único que cambió es cómo se
las convierte en una decisión.

La predicción conforme no necesita un buen modelo. Necesita un modelo honesto. Y honesto acá
quiere decir calibrado contra datos que no vio.

### 37. Un modelo peor paga su error en ambigüedad  ·  ~2 min

Acá está la otra mitad de la historia, la que no se puede contar sin esta diapositiva.

Los dos modelos llegaron al 90%. Pero no les costó lo mismo.

La logística tiene que decir "no sé" en el 56% de los casos. El bosque, en el 20%. Mismo
cumplimiento de la promesa, casi tres veces el precio.

Esa es la frase que resume el resultado: un modelo peor no pierde validez, paga su error en
ambigüedad. El conforme no arregla al modelo malo; lo obliga a confesar que es malo, devolviendo
conjuntos más grandes.

Y fíjense cómo crece el "no sé" a medida que subimos la escalera, hacia la derecha. Cuanto más
difícil el escenario, más ambiguo tiene que ponerse el método para sostener la misma promesa.

Eso, dicho en general, es la conclusión del trabajo: la garantía no es gratis, y su precio se
paga en ambigüedad.

### 38. El promedio esconde a la clase minoritaria  ·  ~2,5 min

Segundo resultado, y es el que casi se nos pasa.

Mirando solo la cobertura global, Mondrian parecía no aportar nada: 0,901 contra 0,903 en el
peldaño al azar. Dos milésimas. Parecía una complicación sin sentido.

Hasta que medimos la cobertura adentro de cada clase, y apareció esto.

Miren el panel de la izquierda, conforme con una sola vara, en el peldaño por publicación: cubre
el 93% de los activos y el 70% de los inactivos. El promedio da 0,838 y parece más o menos
razonable. Pero adentro hay una clase a la que le está fallando por veinte puntos.

Lo que pasaba es que, con una sola vara, el método llega al promedio apoyándose en la clase
mayoritaria. Los activos son el 58% de los datos y son más fáciles; el método los cubre de más y
compensa lo que pierde con los inactivos.

En el panel de la derecha, Mondrian empareja: 87,5 y 83,2. La brecha pasa de 22 puntos a 4.

La moraleja es general y va más allá de este trabajo: una métrica agregada puede cumplirse
mientras adentro hay un subgrupo al que el sistema le falla sistemáticamente. Si no la
desagregás, no te enterás.

### 39. La cobertura se cae de 0,903 a 0,838  ·  ~2 min

Tercer resultado, y es el central del trabajo.

Acá se ve la cobertura del método conforme a lo largo de la escalera. Arranca clavada en 0,90 en
el peldaño al azar, baja un poco por compuesto, y cae a 0,838 cuando apartamos publicaciones
enteras.

La lectura obvia, y la que hicimos nosotros al principio, es esta: cuando el péptido viene de
otro laboratorio, con otro medio de cultivo y otras cepas, la intercambiabilidad se rompe, y con
ella se va la garantía.

Y hay algo importante en el cómo cae: cae a 0,838, no a 0,50. El método se degrada de a poco, no
se desmorona. Eso es un hallazgo empírico que vale la pena remarcar, porque la teoría ahí no
promete absolutamente nada. Rota la intercambiabilidad, la cobertura podría haber dado cualquier
cosa.

Pero el cuarto punto de la línea nos obligó a cambiar la explicación.

### 40. El desvío venía de la calibración  ·  ~3 min

Esta es la diapositiva más importante del trabajo. Si se llevan una sola, que sea esta.

Cuando agregamos el cuarto peldaño —el que aparta publicaciones también para calibrar— la
cobertura volvió de 0,838 a 0,900. Entera.

Y la tabla explica por qué. Lean los dos primeros renglones despacio.

En el peldaño 3, el modelo se equivoca 0,257 en calibración y 0,387 en prueba. Le va un 50%
mejor en calibración. ¿Por qué? Porque la calibración eran filas sorteadas de publicaciones que
el modelo ya había visto entrenando. Casos fáciles para él. Y la vara se calcula sobre esos casos
fáciles: sale 0,618. Después aplicás esa vara corta a la prueba, donde el modelo se equivoca
mucho más, y la verdad se escapa.

En el peldaño 4: 0,393 en calibración y 0,390 en prueba. Prácticamente el mismo número. Eso es lo
que significa calibrar bien: el conjunto de calibración representa al de prueba. La vara sale
0,700, más larga porque está medida sobre la dificultad real, y la cobertura da 0,900.

Entonces la conclusión cambia. El peldaño 3 no fallaba porque los péptidos fueran de otro
laboratorio. Fallaba porque medíamos cuánto se equivoca el modelo usando justamente los casos en
los que menos se equivoca. La vara salió 0,082 más corta de lo que correspondía, y esos 0,082 son
exactamente la diferencia entre 0,838 y 0,900.

El precio: el "no sé" sube del 32% al 52%.

### 41. En el decil superior no está garantizada  ·  ~2,5 min

Cuarto y último resultado, y es el que matizamos después de la revisión interna.

La pregunta era: la garantía es un promedio sobre todos los candidatos, pero uno no sintetiza
todos, sintetiza el 10% mejor ranqueado. ¿La garantía vale ahí?

Nuestra primera redacción decía que no, que la cobertura del decil queda por debajo del objetivo.
Y eso estaba sobreafirmado. Miren las barras verdes del bosque: 0,966 y 0,955 en los dos primeros
escenarios. Supera el 90%, no queda por debajo.

Pero en los otros dos da 0,884 y 0,874, por debajo. Y la logística no llega en ninguno.

Entonces la conclusión correcta, y es mejor que la que teníamos, es esta: el problema no es que
la cobertura del subgrupo sea mala. El problema es que no está garantizada. A veces te da 0,966 y
a veces 0,874, y el método es exactamente el mismo. No tenés forma de saber de antemano cuál te
toca.

Y eso no es una casualidad de nuestros datos: es exactamente lo que predice el resultado de
imposibilidad que vimos en la parte dos.

### 42. El mismo sesgo de selección, tres veces  ·  ~2 min

Esto es lo que, para mí, le da unidad al trabajo.

Encontramos tres fugas, en tres lugares distintos, y son todas el mismo error.

La primera no es nuestra: viene del proyecto doctoral del que salen los datos. Una búsqueda de
hiperparámetros que, sin anidar, parecía ganar entre medio punto y dos de AUC. Medida
honestamente, no ganaba nada: esos puntos eran optimismo de selección.

La segunda la encontró una revisión interna del grupo. Estandarizábamos los descriptores usando
la media y el desvío de la tabla entera, antes de partir. Eso filtra información de la prueba al
ajuste. La arreglamos y medimos el efecto: tercer decimal. Chica, pero real.

La tercera es la que ya vimos, y es la que nos cambió la conclusión principal.

Las tres tienen la misma forma: una parte del procedimiento mira datos que después se usan para
medirla, y el número mejora de mentira. Que es, mirándolo bien, el mismo problema que la
predicción conforme viene a resolver en el nivel de la predicción individual.

### 43. El 97% de la variabilidad viene de cómo se parte  ·  ~2 min

Una nota metodológica que vale la pena porque pocos trabajos la hacen.

Cada escenario lo corrimos 25 veces, con particiones distintas. ¿Por qué no una sola? Porque una
partición es un sorteo, y los sorteos rebotan.

Miren los rangos. El peldaño por publicación va de 0,766 a 0,882. El cuarto, de 0,830 a 0,954. Y
se pisan. Una sola corrida del peldaño 3 te puede dar 0,882, y una sola del peldaño 4 te puede
dar 0,830. Si te tocaban esas dos, habrías concluido exactamente lo contrario de lo que es
cierto. Nos pasó de hecho: la primera partición del cuarto peldaño dio 0,830.

Y medimos de dónde viene esa variabilidad, porque son dos azares distintos: cómo se parten los
datos, y el azar interno del bosque. Fijando la partición y cambiando solo el bosque, la
cobertura se mueve dos puntos. Cambiando la partición, se mueve doce. En varianza, la partición
explica el 97%.

Eso tiene una consecuencia práctica: si vas a gastar cómputo, gastalo en más particiones, no en
más corridas del modelo sobre la misma partición. También verificamos con 100 particiones que
ningún resultado se mueve más de tres milésimas.

### 44. Qué nos llevamos  ·  ~2 min

Cerramos con cuatro cosas.

La primera es que la teoría funciona. Donde el supuesto se cumple, la cobertura da 0,903 contra
un objetivo de 0,90. No es aproximadamente: es clavado. Y vale sin suponer ninguna distribución y
con muestra finita, que es notable.

La segunda es la que más nos sorprendió. La predicción conforme no necesita un buen modelo. El
modelo que acierta 69 de cada 100 llega igual al 90% de cobertura. Lo que necesita es un modelo
honesto, calibrado contra datos que no vio. Un modelo peor no pierde validez: paga su error en
ambigüedad.

La tercera es el precio. Cada promesa adicional cuesta conjuntos más grandes: pasar de "90% en
promedio" a "90% en cada clase" sube el "no sé". No hay forma de tener una garantía más fuerte
gratis, y el trabajo lo muestra medido en cada paso.

Y la cuarta nos deja la lección más transferible. Tres veces creímos que la garantía se rompía
por algo del problema, y las tres veces lo que estaba roto era nuestra forma de medirla. El
supuesto es exigente, pero mucho menos exigente que la disciplina que hace falta para medirlo sin
hacer trampa sin darse cuenta.
