# La predicción conforme

*12 diapositivas · 1585 palabras · unos 12 minutos hablados a 130 palabras por minuto.*

Esto es lo que se dice encima de cada diapositiva. No hace falta leerlo literal: es el punteo de lo que tiene que quedar dicho, en orden.

### 19. “El modelo dice 0,9” no es “hay 90% de chance”  ·  ~1 min

Volvemos a la pregunta inicial, ahora con un número.

La regresión logística, quedándose con la etiqueta más probable, acierta el 69% de las veces.
Sus probabilidades, en cambio, sugieren bastante más: el modelo asigna valores como 0,9 y 0,95
con frecuencia.

Esa es la brecha. "El modelo dice 0,9" y "hay 90% de probabilidad" no son la misma afirmación, y
ninguna implica la otra. Un modelo puede ordenar correctamente los candidatos y tener
probabilidades mal calibradas.

La predicción conforme aborda exactamente ese problema, y lo hace sin modificar el modelo.

### 20. La idea: un conjunto, no una etiqueta  ·  ~1,5 min

El cambio de perspectiva es el siguiente: en lugar de devolver una etiqueta, se devuelve un
conjunto de etiquetas.

Si el conjunto contiene una sola, el método se compromete con esa respuesta. Si contiene las
dos, está declarando que no tiene evidencia suficiente para descartar ninguna. Y si resulta
vacío, está afirmando algo más fuerte todavía: que el caso no se parece a nada de lo observado.

Lo relevante del diseño es que la incertidumbre no se comunica mediante un número adicional que
se puede ignorar, sino mediante el tamaño del conjunto. Cuando el método no tiene información
suficiente, lo manifiesta ampliando el conjunto.

Y la promesa es sobre el conjunto: la etiqueta verdadera queda dentro el 90% de las veces.

### 21. Intercambiabilidad: el único supuesto  ·  ~2 min

Este es el supuesto, y es el único.

Intercambiable significa que, si se permuta el orden de los datos, la distribución conjunta no
cambia. Ninguna observación ocupa un lugar privilegiado.

Dos precisiones.

La primera: no equivale a independencia, y es estrictamente más débil. Todo conjunto
independiente e idénticamente distribuido es intercambiable, pero no a la inversa. Los datos
pueden estar correlacionados y ser igualmente intercambiables, siempre que ninguno sea especial.

La segunda: es el único supuesto. No se exige normalidad, ni un tamaño mínimo de muestra, ni
—sobre todo— que el modelo esté bien especificado. El modelo puede ser deficiente y la garantía
se sostiene igual. Esto lo veremos medido.

### 22. El puntaje de disconformidad  ·  ~1,5 min

La pieza siguiente es el puntaje de disconformidad, que mide cuán atípico resulta un par de
datos para el modelo.

Usamos el más simple: uno menos la probabilidad que el modelo asignó a la etiqueta verdadera. Si
el modelo indicaba activo con 0,95 y el caso era activo, el puntaje es 0,05, muy bajo: el
modelo acertó. Si indicaba activo con 0,20 y el caso era activo, el puntaje es 0,80: el error es
grande.

Noten que el puntaje usa la etiqueta verdadera, de modo que solo puede calcularse donde esa
etiqueta se conoce. De ahí la necesidad de un conjunto de calibración.

Un punto importante: la elección del puntaje no afecta la validez de la garantía. Cualquier
función sirve. Lo que sí afecta es la eficiencia, es decir, cuán pequeños resultan los
conjuntos.

### 23. La vara: ordenás los puntajes y cortás  ·  ~2 min

La vara es el cuantil de los puntajes de calibración: se ordenan los puntajes y se toma el que
ocupa la posición k.

El detalle más fino del método está en esa k. No es n por 0,90, sino n más uno por 0,90.

Ese más uno corresponde al caso nuevo. La idea es que no se dispone de n puntajes sino de n más
uno: los n de calibración más el del caso todavía no observado. El cuantil se toma sobre esa
población de n más uno, aunque solo se conozcan n de ellos.

Eso es lo que hace que la garantía valga con muestra finita. Sin el más uno se tendría el
cuantil empírico habitual y la cobertura sería únicamente asintótica. Con el más uno vale para
cualquier n. Es una corrección mínima que cambia la naturaleza del teorema.

Y hay un piso aritmético: con menos de nueve puntos de calibración, la posición que
correspondería elegir supera al último puntaje disponible, y no existe ninguna vara válida. Con
alpha igual a 0,10 se requieren al menos nueve puntos para poder prometer 90%.

### 24. Por qué funciona: contar posiciones  ·  ~2 min

Este es el teorema, y resulta sorprendentemente simple.

Si los n más uno puntajes son intercambiables, entonces, al ordenarlos de menor a mayor, el
puntaje del caso nuevo tiene la misma probabilidad de ocupar cualquiera de las n más uno
posiciones. No hay razón para que prefiera alguna.

En consecuencia, la probabilidad de que quede por encima de la posición k es a lo sumo alpha. Y
quedar por encima de la vara equivale exactamente a que la etiqueta verdadera salga del
conjunto. De ahí se obtiene la cobertura.

Existe además una cota superior: si los puntajes no presentan empates, la cobertura no excede
uno menos alpha más uno sobre n más uno. Es decir, el método no sobrecubre: entrega
aproximadamente lo solicitado, no más.

Lo que conviene retener es que esta demostración es combinatoria. Consiste en contar posiciones.
Por eso la garantía es libre de distribución.

### 25. La vara sobre nuestros datos: q = 0,683  ·  ~1,5 min

Este es el método aplicado a nuestros datos, para que no quede en abstracto.

En esta partición hay 717 puntajes de calibración. La k resulta 647. Se ordenan los 717 puntajes
y se observa cuál quedó en la posición 647: 0,683. Esa es la vara.

Como el puntaje era uno menos la probabilidad de la etiqueta verdadera, la vara se traduce en un
umbral de probabilidad: uno menos 0,683 da 0,317.

La regla de decisión queda entonces muy simple: toda etiqueta a la que el modelo asigne
probabilidad mayor o igual a 0,317 ingresa al conjunto.

Noten que los puntajes en torno a la posición 647 están muy próximos entre sí, entre 0,670 y
0,691, lo que indica que el cuantil es estable.

### 26. Una etiqueta entra si supera 0,317  ·  ~1,5 min

Así se aplica la vara, caso por caso.

Los dos primeros son directos: el modelo está muy seguro y una sola etiqueta supera el umbral.

El tercero es el interesante, y explica de dónde surge el precio del método. El modelo asigna
0,678 a activo. Si se siguiera únicamente al modelo, la respuesta sería activo. Pero la
probabilidad de inactivo es 0,322 y el umbral es 0,317: por cinco milésimas, inactivo también
ingresa al conjunto.

Ese es un caso de "no sé". Y todos los "no sé" del método tienen esa forma: el modelo tenía una
opinión, pero no lo bastante firme como para que la vara le permitiera descartar la otra
etiqueta.

En este peldaño eso ocurre en el 52% de los casos. Ese es el precio.

### 27. Cuidado con qué quiere decir ese 90%  ·  ~2 min

Esta diapositiva está incluida porque señala el error de comunicación más fácil de cometer, y
nosotros lo cometimos en la primera versión del trabajo.

La garantía es marginal. Significa que, al repetir el procedimiento sobre casos nuevos, en
promedio el 90% de los conjuntos contendrá la etiqueta verdadera.

No significa que para este péptido en particular haya 90% de probabilidad de que la respuesta
sea la que indica el conjunto. Esa es una afirmación sobre un caso individual, y el método no la
formula.

Nosotros teníamos esa segunda lectura en las tablas y la eliminamos. Un conjunto que contiene
solo activo no equivale a "activo con 90% de confianza": equivale a "este caso quedó del lado en
que el método se compromete". Es una afirmación más modesta, y es la que efectivamente se puede
sostener.

### 28. La cobertura condicional es imposible  ·  ~2 min

Acá está el límite teórico del método, y conviene conocerlo.

Lo deseable sería cobertura condicional: que para cada péptido concreto el 90% se cumpla. Eso
sería mucho más útil que un promedio.

Y resulta ser imposible. Hay una serie de resultados —Vovk en 2012, Lei y Wasserman en 2014,
Foygel Barber y coautores en 2021— que muestran que, sin supuestos de distribución, cualquier
método con cobertura condicional válida debe producir intervalos de longitud infinita, es decir,
inútiles. No es una limitación de la predicción conforme: es un resultado de imposibilidad sobre
el problema.

Lo que sí se puede obtener es algo intermedio: cobertura condicional a grupos, siempre que los
grupos se definan de antemano y no después de observar los datos. Esa es la idea de Mondrian.

Es también el motivo por el cual la tercera pregunta del trabajo, la del decil superior, es una
pregunta legítima y no una trivialidad.

### 29. Mondrian: una vara por clase  ·  ~1,5 min

Mondrian es la variante que distribuye la garantía por grupos. Nosotros usamos la clase como
grupo.

El procedimiento es el mismo, con una iteración adicional: para cada clase se filtran los casos
de calibración de esa clase, se calcula el cuantil solo con ellos, y se obtiene una vara propia.

Lo que se gana es una garantía más fuerte: 90% dentro de cada clase, y no 90% en promedio.

Hay un caso que conviene mencionar. Si una clase no cuenta con suficientes datos de calibración
—menos de nueve, como dijimos— no existe vara posible, y entonces la etiqueta ingresa siempre.
Esa es la decisión correcta: lo contrario, dejarla fuera, sería afirmar algo que no se puede
sostener.

### 30. La vara única era injusta con los inactivos  ·  ~2 min

Acá se observa el mecanismo completo, en dos números.

Con Mondrian, la vara de los activos da 0,545 y la de los inactivos 0,778. La de los inactivos
es mayor porque se calcula con los casos inactivos de calibración, donde el modelo se equivoca
más. La vara mide la dificultad real de cada clase, por separado.

Traducido a umbrales, y comparado con la vara única de 0,317: para que ingrese la etiqueta
activo, Mondrian exige 0,455, más estricto. Para que ingrese inactivo, exige apenas 0,222, mucho
más permisivo.

Lo que ocurría con una sola vara es, entonces, lo siguiente: era demasiado estricta para los
inactivos, que quedaban fuera del conjunto, y demasiado laxa para los activos, que ingresaban en
exceso. El promedio resultaba correcto porque una clase compensaba a la otra.

Mondrian ubica cada vara donde corresponde. En la tercera parte veremos el efecto medido.
