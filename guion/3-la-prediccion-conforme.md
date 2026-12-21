# La predicción conforme

*12 diapositivas · 1991 palabras · unos 15 minutos hablados a 130 palabras por minuto.*

Esto es lo que se dice encima de cada diapositiva. No hace falta leerlo literal: es el punteo de lo que tiene que quedar dicho, en orden.

### 19. “El modelo dice 0,9” no es “hay 90% de chance”  ·  ~1 min

Comenzamos la segunda parte retomando la pregunta inicial, ahora con números propios.

La regresión logística, si se adopta la etiqueta más probable, acierta el 69% de las veces. Sus probabilidades sugieren bastante más: asigna valores como 0,9 y 0,95 con mucha frecuencia. Si fueran literales, debería acertar mucho más seguido de lo que acierta.

Esa es la brecha. "El modelo informa 0,9" y "hay 90% de probabilidad de que sea activo" son afirmaciones distintas, y ninguna implica la otra: un modelo puede ordenar bien los candidatos y tener al mismo tiempo las probabilidades mal calibradas.

La predicción conforme aborda exactamente ese problema, y sin modificar el modelo: opera sobre las probabilidades que el modelo ya produjo.

### 20. La idea: un conjunto, no una etiqueta  ·  ~1,5 min

El cambio de perspectiva es el siguiente: en lugar de devolver una etiqueta, el método devuelve un conjunto de etiquetas.

Siendo dos, hay tres resultados posibles. Si el conjunto contiene una sola, el método se compromete con esa respuesta. Si contiene las dos, declara que no tiene evidencia para descartar ninguna: es un "no sé" explícito. Y si resulta vacío, afirma algo más fuerte todavía, que el caso no se asemeja a nada de lo observado.

Lo relevante del diseño es dónde queda alojada la incertidumbre. No se comunica con un número adicional, que puede atenderse o no, sino con el tamaño del conjunto, que es la respuesta misma. Cuando el método no tiene información suficiente, no le queda otra que ampliar el conjunto, y eso se ve.

Y la promesa es sobre el conjunto: la etiqueta verdadera cae dentro el 90% de las veces. Esa proporción es lo que llamamos cobertura, y es lo que se mide en toda la tercera parte.

### 21. Intercambiabilidad: el único supuesto  ·  ~1 min

Este es el supuesto, y es el único que el método exige.

Intercambiable significa que si se permuta el orden de los datos, la distribución conjunta no cambia. Dicho de otro modo, ninguna observación ocupa un lugar privilegiado ni proviene de un origen distinto del de las demás.

Dos precisiones. La primera, que no equivale a independencia y es estrictamente más débil: todo conjunto independiente e idénticamente distribuido es intercambiable, pero la recíproca no vale. Los datos pueden estar correlacionados y ser igualmente intercambiables, siempre que ninguno sea especial. El método exige menos que la estadística habitual.

La segunda, lo que no exige: ni normalidad, ni un tamaño mínimo de muestra y, sobre todo, ni que el modelo esté bien especificado. El modelo puede ser deficiente y la garantía se sostiene igual. Eso cuesta aceptarlo sin evidencia, de modo que en la tercera parte lo medimos.

### 22. El puntaje de disconformidad  ·  ~1,5 min

La pieza siguiente es el puntaje de disconformidad, que cuantifica cuán atípico le resulta al modelo un par formado por un caso y una etiqueta.

Hay muchas formas de definirlo; empleamos la más simple, la que figura en pantalla: uno menos la probabilidad que el modelo asignó a la etiqueta verdadera. Si informó activo con 0,95 y el caso era activo, el puntaje es 0,05, muy bajo, porque acertó con confianza. Si informó activo con 0,20 y el caso era activo, es 0,80, porque el error es considerable. Un puntaje alto indica que al modelo ese caso le resultó atípico.

El puntaje usa la etiqueta verdadera, de modo que solo puede calcularse donde esa etiqueta se conoce. Por eso el método requerirá un conjunto de datos aparte con etiquetas conocidas: el conjunto de calibración.

Y un punto importante: la elección del puntaje no afecta la validez de la garantía, cualquier función resulta admisible. Lo que sí se modifica es el tamaño de los conjuntos, es decir, la utilidad del resultado.

### 23. La vara: se ordenan los puntajes y se corta  ·  ~1,5 min

Corresponde ahora establecer qué etiquetas ingresan al conjunto. Se requiere un umbral, y a ese umbral lo llamamos la vara.

El procedimiento es el del esquema: se calculan los puntajes de todos los casos de calibración, se los ordena de menor a mayor y se toma el que ocupa la posición k. Ese valor queda por encima del 90% de los puntajes, es decir, por encima de todos salvo los más atípicos.

El detalle fino está en esa k: no es n por 0,90, sino n más uno por 0,90. Ese más uno corresponde al caso nuevo, al que todavía no se observó: no se dispone de n puntajes sino de n más uno, porque el del caso que se está por clasificar existe aunque no se lo conozca.

Y eso es lo que hace que la garantía valga con la muestra disponible y no solo en el límite. Sin el más uno se tendría el cuantil empírico habitual y la cobertura sería asintótica, válida solo cuando n tiende a infinito.

Trae además un piso, que es la otra tarjeta: con menos de nueve puntos de calibración no existe ninguna vara válida. Esto, que parece una curiosidad, reaparece más adelante.

### 24. Por qué funciona: contar posiciones  ·  ~1,5 min

Este es el teorema, y lo llamativo es que la demostración resulta simple: alcanza con el esquema.

Si los n más uno puntajes son intercambiables, al ordenarlos de menor a mayor el puntaje del caso nuevo tiene la misma probabilidad de ocupar cualquiera de las n más uno posiciones; eso es exactamente lo que afirma la intercambiabilidad. Si se elige k de manera que arriba quede el 10% de las posiciones, el caso nuevo queda por encima de la vara a lo sumo el 10% de las veces, y quedar por encima de la vara equivale a que la etiqueta verdadera quede fuera del conjunto. Esa es la cobertura del 90% prometida.

Hay además una cota superior: el método no sobrecubre. Con nuestros 717 casos de calibración, la cobertura queda entre 0,900 y 0,901.

Lo que conviene retener es que la demostración es combinatoria, consiste en contar posiciones. No interviene ninguna distribución, y por eso la garantía vale cualquiera sea la de los datos.

### 25. La vara sobre nuestros datos: q = 0,683  ·  ~1,5 min

Aquí está el método aplicado a nuestros datos, con los valores a la vista.

En esta partición la calibración tiene 717 casos, de modo que hay 717 puntajes. La k se calcula como se indicó, 718 por 0,90 redondeado hacia arriba, y da 647. Se ordenan los 717 puntajes y se mira cuál quedó en la posición 647: 0,683. Esa es la vara.

Como el puntaje era uno menos la probabilidad de la etiqueta verdadera, la vara se traduce de inmediato a un umbral de probabilidad: uno menos 0,683 da 0,317.

Y la regla de decisión resulta muy simple, que es la ventaja del método: toda etiqueta a la que el modelo asigne probabilidad mayor o igual a 0,317 ingresa al conjunto.

Una observación sobre la tira superior: los puntajes en torno a la posición 647 están muy próximos entre sí, entre 0,670 y 0,691. El cuantil es estable: si la partición hubiera resultado algo distinta, la vara habría dado casi lo mismo.

### 26. Una etiqueta entra si supera 0,317  ·  ~1,5 min

Así se aplica esa regla, caso por caso. La tabla presenta cuatro ejemplos.

Los dos primeros son los directos: el modelo está muy seguro, 0,917 contra 0,083, una sola etiqueta supera el umbral y el conjunto contiene una sola. Allí el método se compromete, igual que lo haría el modelo por sí solo.

El tercero es el interesante, y explica de dónde proviene el precio del método. El modelo asigna 0,678 a activo; siguiendo únicamente al modelo, la respuesta sería activo. Pero la probabilidad de inactivo es 0,322 y el umbral es 0,317: por cinco milésimas, inactivo también ingresa. Y el cuarto es el mismo fenómeno sin sutileza: 0,513 contra 0,487, las dos etiquetas superan el umbral holgadamente.

Esos dos últimos son los casos de "no sé", y todos tienen esa forma: el modelo tenía una opinión, pero no lo bastante firme como para que la vara le permitiera descartar la otra etiqueta. Con qué frecuencia ocurre depende del modelo y del escenario, y se mide en la tercera parte: va desde el 20% de los casos hasta casi el 70%.

### 27. Cuidado con qué quiere decir ese 90%  ·  ~1 min

Esta diapositiva señala el error de comunicación más fácil de cometer con este método, y que nosotros cometimos en la primera versión del trabajo.

La garantía es marginal: al repetir el procedimiento sobre muchos casos nuevos, en promedio el 90% de los conjuntos contendrá la etiqueta verdadera. Es una afirmación sobre la frecuencia a lo largo de muchos casos.

Lo que no significa es que para este péptido en particular exista un 90% de probabilidad de que la respuesta sea la que indica el conjunto. Esa sería una afirmación sobre un caso individual, y el método no la formula. La distinción importa porque en el laboratorio se observa un candidato por vez, no un promedio.

Teníamos esa segunda lectura escrita en las tablas y la eliminamos. Un conjunto que contiene solo activo no equivale a "activo con 90% de confianza": equivale a "este caso quedó del lado en que el método se compromete".

### 28. La cobertura condicional es imposible  ·  ~1,5 min

Aquí está el límite teórico del método, que conviene conocer para no exigirle lo que no puede ofrecer.

Lo deseable sería cobertura condicional: que el 90% se cumpla para cada péptido concreto y no en promedio. Es decir, observar un candidato y saber que para él, específicamente, la garantía rige.

Y resulta ser imposible. Hay una serie de resultados —Vovk en 2012, Lei y Wasserman en 2014, Foygel Barber y coautores en 2021— que muestran que, sin suponer nada sobre la distribución, cualquier método con cobertura condicional válida debe producir intervalos de longitud infinita, es decir, inútiles. No es una limitación de la predicción conforme ni algo que se resuelva con un método mejor: es un resultado de imposibilidad sobre el problema.

Lo que sí puede obtenerse es algo intermedio: cobertura condicional a grupos, con la condición de que los grupos se definan de antemano y no después de observar los datos. Esa es la idea de Mondrian, que se trata a continuación.

Y es también el motivo por el cual la tercera pregunta del trabajo resulta legítima: nada garantiza de antemano que la cobertura se cumpla dentro del subgrupo de los mejores candidatos.

### 29. Mondrian: una vara por clase  ·  ~1,5 min

Mondrian es la variante que distribuye la garantía por grupos. Nosotros adoptamos como grupo la clase, activo por un lado e inactivo por el otro.

El procedimiento es el mismo, con una iteración adicional: en lugar de una vara calculada con todos los casos de calibración, para cada clase se filtran los casos de calibración de esa clase, se calcula el cuantil únicamente con ellos y se obtiene una vara propia. Luego, al clasificar, a cada etiqueta candidata se le aplica la vara de su clase.

Lo que se gana es una garantía más fuerte: 90% dentro de cada clase, en lugar de 90% en promedio. Es más fuerte porque ya no puede ocurrir que una clase compense a la otra.

Y existe un caso límite donde reaparece el piso de los nueve puntos: si una clase no dispone de suficientes datos de calibración, no hay vara posible para ella y esa etiqueta ingresa siempre. Esa es la decisión correcta, porque dejarla fuera equivaldría a afirmar algo que los datos no permiten sostener.

### 30. La vara única era injusta con los inactivos  ·  ~1,5 min

Aquí se observa el mecanismo completo, en dos valores.

Con Mondrian, la vara de los activos resulta 0,545 y la de los inactivos 0,778. La de los inactivos es mayor porque se calcula únicamente con los casos inactivos de calibración, en los que el modelo se equivoca más y los puntajes son más altos. Es decir que cada vara mide la dificultad real de su propia clase.

Llevado a umbrales de probabilidad, que es la tabla, y comparado contra la vara única de 0,317: para que ingrese la etiqueta activo, Mondrian exige 0,455, más estricto; para que ingrese inactivo, exige apenas 0,222, bastante más permisivo.

Esto explica qué ocurría con una sola vara: ese 0,317 resultaba demasiado estricto para los inactivos, que quedaban fuera del conjunto cuando debían haber ingresado, y demasiado laxo para los activos, que ingresaban en exceso. El promedio resultaba correcto porque una clase compensaba lo que la otra perdía.

Mondrian ubica cada vara donde corresponde. En la tercera parte se observa el efecto medido.
