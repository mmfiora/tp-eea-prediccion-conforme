# La predicción conforme

*12 diapositivas · 2475 palabras · unos 19 minutos hablados a 130 palabras por minuto.*

Esto es lo que se dice encima de cada diapositiva. No hace falta leerlo literal: es el punteo de lo que tiene que quedar dicho, en orden.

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
