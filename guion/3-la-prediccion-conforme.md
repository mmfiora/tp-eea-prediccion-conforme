# La predicción conforme

*12 diapositivas · 1600 palabras · unos 12 minutos hablados a 130 palabras por minuto.*

Esto es lo que se dice encima de cada diapositiva. No hace falta leerlo literal: es el punteo de lo que tiene que quedar dicho, en orden.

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
