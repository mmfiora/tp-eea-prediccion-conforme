# Guion completo

*38 diapositivas · 6639 palabras · unos 51 minutos hablados a 130 palabras por minuto.*

Esto es lo que se dice encima de cada diapositiva. No hace falta leerlo literal: es el punteo de lo que tiene que quedar dicho, en orden.

---

## Apertura

*Diapositivas 1 a 4 · unos 5 minutos.*

### 1. GLM, Random Forest y predicción conforme

Portada. Presentarse y nombrar el tema elegido de la lista de la cátedra: la comparación entre el enfoque GLM y la predicción conforme. Los datos salen de un proyecto real de búsqueda de péptidos antimicrobianos.

### 2. El problema  ·  ~1,5 min

El estudio se realiza sobre péptidos anfifílicos: moléculas con una cola lipídica hidrofóbica y una cabeza peptídica cargada positivamente.

Son antimicrobianos por esas dos propiedades combinadas. La membrana bacteriana es también anfifílica y está cargada negativamente: la carga de la cabeza atrae a la molécula y la cola se inserta entre los lípidos hasta permeabilizarla. Hay selectividad porque la cara externa de las células humanas no es aniónica, y la resistencia es más difícil porque el blanco es la membrana y no una proteína puntual.

El problema proviene de un proyecto de búsqueda de compuestos de esta clase. Un modelo informa que cierto péptido es activo contra E. coli con probabilidad 0,87, y con ese número hay que decidir si se lo manda a sintetizar, lo que implica tiempo y costo.

Nuestra pregunta es la más elemental: qué significa ese 0,87. Cabría esperar que, de mil casos en los que el modelo informa 0,87, acierte alrededor de 870. Casi nunca ocurre, porque ese número proviene de un modelo ajustado a datos y no de una garantía.

### 3. No compiten: contestan preguntas distintas  ·  ~1,5 min

El tema que elegimos de la lista de la cátedra es la comparación entre el enfoque GLM y la predicción conforme. Conviene precisar a qué nivel se establece, porque no comparamos dos modelos sino dos marcos: ambos responden de dónde proviene la incertidumbre, y lo hacen de maneras opuestas.

El GLM entrega mucho: errores estándar, intervalos de confianza y test sobre cada coeficiente. Pero todo eso vale bajo una condición, que el modelo esté bien especificado, es decir que la familia y el enlace sean los que generaron los datos. Si no se cumple, los intervalos y los test dejan de ser lo que declaran ser. Supuestos fuertes, conclusiones fuertes.

La predicción conforme procede a la inversa: exige un único supuesto, la intercambiabilidad, y no requiere que el modelo esté bien especificado. A cambio entrega una sola cosa, la frecuencia con la que acierta, pero la entrega con la muestra disponible y sin suponer ninguna distribución. Supuestos débiles, conclusiones débiles.

Por eso no compiten: el GLM responde qué propiedades fisicoquímicas gobiernan la actividad; la predicción conforme, cuánta confianza merece un candidato puntual.

### 4. La hipótesis, en tres preguntas  ·  ~2 min

Arriba está enunciada la hipótesis del trabajo, que no es nuestra: es la promesa que formula el método.

La predicción conforme, en lugar de devolver una etiqueta, devuelve un conjunto de etiquetas posibles. Siendo dos, activo e inactivo, el conjunto puede contener una sola, las dos o ninguna. Y la promesa es que la etiqueta verdadera cae dentro el 90% de las veces. Ese 90% no es un valor que hayamos encontrado: es un nivel que se fija de antemano. A la proporción de veces en que cae dentro la llamamos cobertura, y es lo que medimos en todo el trabajo.

Esa frase afirma menos de lo que parece, y por eso la desagregamos en tres preguntas, que son las tres partes de los resultados.

La primera es la directa: si al aplicar el procedimiento sobre muchos casos nuevos la etiqueta verdadera cae dentro en el 90% de ellos.

La segunda surge de que se trata de un promedio: un 90% global puede obtenerse cubriendo el 97% de una clase y el 80% de la otra, de modo que preguntamos si se cumple también dentro de cada clase.

Y la tercera es la que importa en la práctica: en el laboratorio no se sintetizan todos los candidatos, sino los veinte mejor ranqueados, y la pregunta es si la garantía vale dentro de ese subgrupo.

Adelanto las respuestas: la primera da que sí, la segunda que no, y la tercera que a veces.

---

## El problema y el enfoque GLM

*Diapositivas 6 a 15 · unos 12 minutos.*

### 6. Los datos: 8.193 ensayos de DBAASP  ·  ~1 min

Los datos provienen de DBAASP, la base pública de péptidos antimicrobianos, en su versión 4: 8.193 ensayos crudos.

Cada fila contiene la secuencia del péptido, su estructura en formato SMILES, la bacteria, la cepa, el medio de cultivo, la publicación de origen y el MIC medido, que es la concentración mínima que inhibe el crecimiento: cuanto más bajo, más potente.

De allí se deriva la etiqueta mediante un umbral: activo es el péptido que inhibe a 32 microgramos por mililitro o menos, el umbral habitual en la literatura del área. El problema queda planteado como una clasificación binaria, y activo e inactivo son las dos etiquetas de todo el resto del trabajo.

De cada péptido calculamos catorce descriptores fisicoquímicos, que miden las propiedades descritas al comienzo: la carga positiva de la cabeza, el largo de la cola y la hidrofobicidad del conjunto. Esos catorce, más la especie, son toda la información que recibe el modelo.

### 7. Una fila es un ensayo, no un péptido  ·  ~1 min

Hay un detalle que parece menor y explica buena parte del trabajo.

Una fila no es un péptido: es un ensayo. Un péptido contra una bacteria, en una cepa, reportado en una publicación. Como un mismo péptido se ensaya contra varias bacterias, aparece en varias filas: al final de la limpieza quedan 3.185 filas y solo 790 compuestos distintos, cuatro filas por compuesto en promedio.

Por qué importa: si para validar se parten estas filas al azar, el mismo péptido queda de los dos lados; el modelo entrena con él contra una bacteria y se lo evalúa con el mismo péptido contra otra. No es un dato nuevo sino casi el mismo dato, y eso infla cualquier medición de desempeño.

Y es exactamente lo que pondrá en duda el supuesto de la predicción conforme. Conviene retener los dos números: 3.185 filas, 790 compuestos.

### 8. De 8.193 a 3.185: se va el 61%  ·  ~1 min

Este es el embudo de la preparación de los datos, resuelto en un único script y registrado etapa por etapa. Las dos etapas que más filas descartan son los duplicados y el panel de bacterias, que consiste en restringirse a nueve especies.

Los duplicados se llevan el 28%, y allí hubo que adoptar un criterio. Dos filas son la misma medición si coinciden en secuencia, especie y terminales, pero deliberadamente no se les exige coincidir en la cepa, porque la decisión que se busca tomar es si el compuesto sirve contra E. coli, no contra una cepa puntual.

La cepa sí se usa para resolver las contradicciones, y este es el dato que justifica el criterio: de 1.174 claves repetidas, 224 figuraban como activas en una fila e inactivas en otra, y el 62% de esas tenía cepas distintas de cada lado. Eso no es desacuerdo entre laboratorios: es variabilidad biológica que la clave estaba borrando.

### 9. Un GLM son tres piezas  ·  ~1 min

Un modelo lineal generalizado se compone de tres elementos: el aleatorio indica de qué familia proviene la respuesta, el sistemático es el predictor lineal habitual, y el enlace es la función que conecta la media de la respuesta con ese predictor.

La familia es la exponencial de dispersión, que es la expresión en pantalla. Lo relevante no es la fórmula en sí, sino que cualquier distribución que admita esa forma hereda su esperanza y su varianza de dos derivadas de b. Por eso el GLM constituye un marco y no una colección de modelos sueltos: una demostración realizada una sola vez vale luego para la normal, la Bernoulli, la Poisson y la Gamma.

Queda justificar por qué no alcanzaba con una regresión lineal, siendo la respuesta binaria. Por dos motivos: una recta no está acotada y puede predecir una probabilidad de 1,3, y la regresión lineal supone varianza constante, mientras que en una variable binaria la varianza depende de la media.

### 10. La regresión logística es un GLM  ·  ~1 min

Aquí lo verificamos. Se toma la densidad de una Bernoulli, se la reescribe como exponencial del logaritmo y se obtiene exactamente la forma de la familia anterior, con el logit de pi como parámetro natural. Esto responde una pregunta que nos planteamos varias veces en el grupo: la regresión logística no se asemeja a un GLM, es un GLM, y esta derivación lo demuestra.

De allí se obtiene también que el enlace canónico es el logit, que es el que utilizamos, y de sus tres consecuencias nos interesa una: la log-verosimilitud resulta cóncava. Si es cóncava existe un único máximo, de modo que si el máximo existe, se lo encuentra. Ese "si existe" será importante dos diapositivas más adelante.

### 11. Se estima con IRLS  ·  ~0,5 min

Aquí no existe una fórmula cerrada que despeje beta, porque las ecuaciones de verosimilitud son no lineales. Es necesario iterar.

El algoritmo se denomina mínimos cuadrados ponderados iterados, y procede de la siguiente manera: cada paso resuelve una regresión lineal ponderada común, con pesos recalculados a partir de la estimación anterior, hasta que los coeficientes dejan de modificarse. Con enlace canónico coincide con el scoring de Fisher.

En nuestros datos converge en cuatro iteraciones.

### 12. Qué aporta el GLM y un bosque no  ·  ~1,5 min

Aquí está lo que aporta el GLM y que un modelo de caja negra no puede aportar.

En primer lugar, cada coeficiente admite interpretación: el coeficiente no es el odds ratio, lo es su exponencial: e elevado a beta es el factor por el que se multiplica la chance de que el péptido sea activo cuando ese descriptor aumenta una unidad y los demás se mantienen fijos. Para un proyecto que busca entender qué propiedades gobiernan la actividad, eso no es accesorio: es el objetivo.

En segundo lugar, de la teoría asintótica general de la familia se obtiene que el estimador es asintóticamente normal, y de allí se desprenden los errores estándar, los intervalos de confianza, los test de Wald y la devianza.

Para comparar utilizamos un Random Forest, que es el segundo modelo del trabajo y que presentamos unas diapositivas más adelante. Predice mejor, acierta el 82% frente al 69% de la logística, y sin embargo no puede decir nada de lo anterior: no tiene coeficientes que interpretar ni distribución asintótica de la cual obtener un intervalo. Esa es la diferencia entre un modelo estadístico y un predictor.

### 13. Cuando el máximo no existe: separación  ·  ~2 min

Esta es la parte del trabajo que más nos enseñó.

Señalamos que la log-verosimilitud es cóncava, de modo que si el máximo existe es único. El problema está en ese "si existe".

Considérese una bacteria que aparece en una sola fila, y que en esa fila el péptido resultó activo. Como la especie entra al modelo como variable, hay que estimarle un coeficiente, y en la escala de la pantalla se ve qué pasa: cuanto más grande el coeficiente, mejor acierta esa única fila, y nada lo detiene, porque no hay ninguna otra fila de esa bacteria que haya resultado inactiva y penalice la exageración. El coeficiente crece sin límite.

Eso se llama separación, está caracterizado por Albert y Anderson en 1984, y su consecuencia es fuerte: el estimador de máxima verosimilitud no existe. No es que el algoritmo falle; es que la pregunta por el efecto de esa bacteria no tiene respuesta en esos datos.

Y no es un ejemplo de manual: nos ocurrió. Nuestra primera versión usaba las 151 especies de la base, 46 de ellas medidas una sola vez y 93 con una sola clase observada, y el GLM no se pudo estimar: 93 coeficientes superaron 10 en valor absoluto y 306 probabilidades quedaron pegadas a cero o a uno. Recortamos al panel de nueve bacterias, que son las que se usan para decidir sobre un candidato, y con ese recorte converge en cuatro iteraciones y el coeficiente mayor es 4,15, ya interpretable.

### 14. El bosque ajustó las 151 sin avisar nada  ·  ~1 min

Y aquí está la conclusión de la primera parte.

Con esas mismas 151 especies, el Random Forest ajustó sin producir ningún error ni ninguna advertencia. Devolvió valores de apariencia normal, construidos sobre la misma información insuficiente, solo que ahora el problema quedaba invisible.

La lectura es la siguiente: los datos no estaban mal, el diseño era demasiado ambicioso para los datos disponibles. Preguntar por el efecto de 46 especies medidas una sola vez no es una pregunta contestable para ningún método.

Pero de los dos modelos, el único que lo advirtió fue el GLM. Su fragilidad funcionó como diagnóstico del diseño: al no poder estimarse, nos obligó a revisar qué le estábamos pidiendo.

### 15. Todo se corrió con los dos modelos  ·  ~1,5 min

Esta diapositiva establece algo que rige para todo lo que sigue: usamos dos modelos, y la totalidad de los resultados está calculada dos veces, una con cada uno.

El primero es la regresión logística, el GLM del que veníamos hablando. El segundo, un Random Forest de 300 árboles, sin ajuste de hiperparámetros. En el escenario más benigno, el que parte las filas al azar, la logística acierta el 69% y el Random Forest el 82%.

El motivo de usar dos: a la predicción conforme le resulta indistinto cuál se le provea, admite cualquier puntaje y la garantía se sostiene igual. Esa es precisamente la propiedad que queremos poner a prueba, y la única manera de hacerlo es proveerle un modelo de buen desempeño y uno de desempeño menor, y verificar si con ambos cumple.

Y respecto de los hiperparámetros, que no ajustamos: medida con validación anidada, la búsqueda desplaza el AUC en dos milésimas; medida sin anidar, aparentaba dos puntos de ganancia. Esa diferencia es el primero de los tres sesgos de selección de la tercera parte.

---

## La predicción conforme

*Diapositivas 17 a 26 · unos 14 minutos.*

### 17. “El modelo dice 0,9” no es “hay 90% de chance”  ·  ~1 min

Comenzamos la segunda parte retomando la pregunta inicial, ahora con números propios.

La regresión logística, si se adopta la etiqueta más probable, acierta el 69% de las veces. Sus probabilidades sugieren bastante más: asigna valores como 0,9 y 0,95 con mucha frecuencia. Si fueran literales, debería acertar mucho más seguido de lo que acierta.

Esa es la brecha. "El modelo informa 0,9" y "hay 90% de probabilidad de que sea activo" son afirmaciones distintas, y ninguna implica la otra: un modelo puede ordenar bien los candidatos y tener al mismo tiempo las probabilidades mal calibradas.

La predicción conforme aborda exactamente ese problema, y sin modificar el modelo: opera sobre las probabilidades que el modelo ya produjo.

### 18. La idea: un conjunto, no una etiqueta  ·  ~1,5 min

El cambio de perspectiva es el siguiente: en lugar de devolver una etiqueta, el método devuelve un conjunto de etiquetas.

Siendo dos, hay tres resultados posibles. Si el conjunto contiene una sola, el método se compromete con esa respuesta. Si contiene las dos, declara que no tiene evidencia para descartar ninguna: es un "no sé" explícito. Y si resulta vacío, afirma algo más fuerte todavía, que el caso no se asemeja a nada de lo observado.

Lo relevante del diseño es dónde queda alojada la incertidumbre. No se comunica con un número adicional, que puede atenderse o no, sino con el tamaño del conjunto, que es la respuesta misma. Cuando el método no tiene información suficiente, no le queda otra que ampliar el conjunto, y eso se ve.

Y la promesa es sobre el conjunto: la etiqueta verdadera cae dentro el 90% de las veces. Esa proporción es lo que llamamos cobertura, y es lo que se mide en toda la tercera parte.

### 19. Intercambiabilidad: el único supuesto  ·  ~1 min

Este es el supuesto, y es el único que el método exige.

Intercambiable significa que si se permuta el orden de los datos, la distribución conjunta no cambia. Dicho de otro modo, ninguna observación ocupa un lugar privilegiado ni proviene de un origen distinto del de las demás.

Dos precisiones. La primera, que no equivale a independencia y es estrictamente más débil: todo conjunto independiente e idénticamente distribuido es intercambiable, pero la recíproca no vale. Los datos pueden estar correlacionados y ser igualmente intercambiables, siempre que ninguno sea especial. El método exige menos que la estadística habitual.

La segunda, lo que no exige: ni normalidad, ni un tamaño mínimo de muestra y, sobre todo, ni que el modelo esté bien especificado. El modelo puede ser deficiente y la garantía se sostiene igual. Eso cuesta aceptarlo sin evidencia, de modo que en la tercera parte lo medimos.

### 20. El puntaje de disconformidad  ·  ~1,5 min

La pieza siguiente es el puntaje de disconformidad, que cuantifica cuán atípico le resulta al modelo un par formado por un caso y una etiqueta.

Hay muchas formas de definirlo; empleamos la más simple, la que figura en pantalla: uno menos la probabilidad que el modelo asignó a la etiqueta verdadera. Si informó activo con 0,95 y el caso era activo, el puntaje es 0,05, muy bajo, porque acertó con confianza. Si informó activo con 0,20 y el caso era activo, es 0,80, porque el error es considerable. Un puntaje alto indica que al modelo ese caso le resultó atípico.

El puntaje usa la etiqueta verdadera, de modo que solo puede calcularse donde esa etiqueta se conoce. Por eso el método requerirá un conjunto de datos aparte con etiquetas conocidas: el conjunto de calibración.

Y un punto importante: la elección del puntaje no afecta la validez de la garantía, cualquier función resulta admisible. Lo que sí se modifica es el tamaño de los conjuntos, es decir, la utilidad del resultado.

### 21. La vara: se ordenan los puntajes y se corta  ·  ~1,5 min

Corresponde ahora establecer qué etiquetas ingresan al conjunto. Se requiere un umbral, y a ese umbral lo llamamos la vara.

El procedimiento es el del esquema: se calculan los puntajes de todos los casos de calibración, se los ordena de menor a mayor y se toma el que ocupa la posición k. Ese valor queda por encima del 90% de los puntajes, es decir, por encima de todos salvo los más atípicos.

El detalle fino está en esa k: no es n por 0,90, sino n más uno por 0,90. Ese más uno corresponde al caso nuevo, al que todavía no se observó: no se dispone de n puntajes sino de n más uno, porque el del caso que se está por clasificar existe aunque no se lo conozca. Y eso es lo que hace que la garantía valga con la muestra disponible y no solo en el límite: sin el más uno se tendría el cuantil empírico habitual y la cobertura sería asintótica.

Trae además un piso, que es la otra tarjeta: con menos de nueve puntos de calibración no existe ninguna vara válida. Esto, que parece una curiosidad, reaparece más adelante.

### 22. Por qué funciona: contar posiciones  ·  ~1,5 min

Este es el teorema, y lo llamativo es que la demostración resulta simple: alcanza con el esquema.

Si los n más uno puntajes son intercambiables, al ordenarlos de menor a mayor el puntaje del caso nuevo tiene la misma probabilidad de ocupar cualquiera de las n más uno posiciones; eso es exactamente lo que afirma la intercambiabilidad. Si se elige k de manera que arriba quede el 10% de las posiciones, el caso nuevo queda por encima de la vara a lo sumo el 10% de las veces, y quedar por encima de la vara equivale a que la etiqueta verdadera quede fuera del conjunto. Esa es la cobertura del 90% prometida.

Hay además una cota superior: el método no sobrecubre. Con nuestros 717 casos de calibración, la cobertura queda entre 0,900 y 0,901.

Lo que conviene retener es que la demostración es combinatoria, consiste en contar posiciones. No interviene ninguna distribución, y por eso la garantía vale cualquiera sea la de los datos.

### 23. Una etiqueta entra si supera 0,364  ·  ~2 min

Aplicado a nuestros datos, el procedimiento da lo siguiente. En esta partición la calibración tiene 717 casos; la posición k es 718 por 0,90 redondeado hacia arriba, es decir 647, y el puntaje que quedó en esa posición es 0,636, promediando las 25 particiones. Esa es la vara. Como el puntaje era uno menos la probabilidad de la etiqueta verdadera, se traduce de inmediato a un umbral: uno menos 0,636 da 0,364. Toda etiqueta a la que el modelo asigne 0,364 o más ingresa al conjunto.

La tabla aplica esa regla a cuatro casos. Los dos primeros son los directos: el modelo está muy seguro, 0,917 contra 0,083, una sola etiqueta supera el umbral y el método se compromete, igual que lo haría el modelo por sí solo.

El tercero explica de dónde proviene el precio del método. El modelo asigna 0,631 a activo; siguiendo solo al modelo, la respuesta sería activo. Pero la probabilidad de inactivo es 0,369 y el umbral es 0,364: por cinco milésimas, inactivo también ingresa. El cuarto es lo mismo sin sutileza: 0,513 contra 0,487.

Esos dos últimos son los casos de "no sé", y todos tienen esa forma: el modelo tenía una opinión, pero no lo bastante firme como para que la vara le permitiera descartar la otra etiqueta. Con qué frecuencia ocurre se mide en la tercera parte: va del 20% de los casos hasta casi el 70%.

### 24. Cuidado con qué quiere decir ese 90%  ·  ~1 min

Esta diapositiva señala el error de comunicación más fácil de cometer con este método, y que nosotros cometimos en la primera versión del trabajo.

La garantía es marginal: al repetir el procedimiento sobre muchos casos nuevos, en promedio el 90% de los conjuntos contendrá la etiqueta verdadera. Es una afirmación sobre la frecuencia a lo largo de muchos casos.

Lo que no significa es que para este péptido en particular exista un 90% de probabilidad de que la respuesta sea la que indica el conjunto. Esa sería una afirmación sobre un caso individual, y el método no la formula. La distinción importa porque en el laboratorio se observa un candidato por vez, no un promedio.

Teníamos esa segunda lectura escrita en las tablas y la eliminamos. Un conjunto que contiene solo activo no equivale a "activo con 90% de confianza": equivale a "este caso quedó del lado en que el método se compromete".

### 25. La cobertura condicional es imposible  ·  ~1,5 min

Aquí está el límite teórico del método, que conviene conocer para no exigirle lo que no puede ofrecer.

Lo deseable sería cobertura condicional: que el 90% se cumpla para cada péptido concreto y no en promedio. Es decir, observar un candidato y saber que para él, específicamente, la garantía rige.

Y resulta ser imposible. Hay una serie de resultados —Vovk en 2012, Lei y Wasserman en 2014, Foygel Barber y coautores en 2021— que muestran que, sin suponer nada sobre la distribución, cualquier método con cobertura condicional válida debe volverse no informativo. En regresión eso toma la forma de intervalos de longitud infinita; en clasificación, que es nuestro caso, la forma es un conjunto que trae todas las clases y por lo tanto no dice nada. No es una limitación de la predicción conforme ni algo que se resuelva con un método mejor: es un resultado de imposibilidad sobre el problema.

Lo que sí puede obtenerse es algo intermedio: cobertura condicional a grupos, con la condición de que los grupos se definan de antemano y no después de observar los datos. Esa es la idea de Mondrian, que se trata a continuación.

Y es también el motivo por el cual la tercera pregunta del trabajo resulta legítima: nada garantiza de antemano que la cobertura se cumpla dentro del subgrupo de los mejores candidatos.

### 26. Mondrian: una vara por clase  ·  ~1,5 min

Mondrian es la variante que distribuye la garantía por grupos. Nosotros adoptamos como grupo la clase, activo por un lado e inactivo por el otro.

El procedimiento es el mismo con una iteración adicional: para cada clase se filtran los casos de calibración de esa clase, se calcula el cuantil únicamente con ellos y se obtiene una vara propia. Luego, al clasificar, a cada etiqueta candidata se le aplica la vara de su clase.

El efecto está en los dos umbrales de la tabla, contra el 0,364 de la vara única. Para que ingrese activo, Mondrian exige 0,455, más estricto; para inactivo, apenas 0,271, bastante más permisivo, porque en los inactivos el modelo se equivoca más y los puntajes de esa clase son más altos. Y eso revela qué ocurría con una sola vara: ese 0,364 era demasiado estricto para los inactivos y demasiado laxo para los activos, y el promedio salía bien porque una clase compensaba lo que la otra perdía.

Lo que se gana es una garantía más fuerte: 90% dentro de cada clase, en lugar de 90% en promedio. Y hay un caso límite donde reaparece el piso de los nueve puntos: si una clase no tiene suficientes datos de calibración, no hay vara posible para ella y esa etiqueta ingresa siempre.

---

## ¿Se cumple la garantía?

*Diapositivas 28 a 41 · unos 21 minutos.*

### 28. Se parte en tres, no en dos  ·  ~1,5 min

La predicción conforme requiere tres conjuntos de datos, no dos: el de entrenamiento, donde el modelo aprende; el de calibración, del cual se obtiene la vara; y el de prueba, donde se verifica si la promesa se cumple.

El motivo por el cual se necesita el conjunto intermedio es el siguiente. La vara mide cuánto se equivoca el modelo, y si se la calculara con los mismos datos con los que fue entrenado, el modelo ya los conoce y se equivoca poco: los puntajes resultarían artificialmente bajos, la vara demasiado corta, los conjuntos demasiado pequeños y la garantía no se cumpliría. La vara debe medirse sobre datos que el modelo no observó.

Ese es el costo estructural del método: es necesario resignar una porción de los datos que podría haberse empleado para entrenar.

Y sobre esa partición en tres construimos cuatro escenarios, cada uno más exigente que el anterior. Los denominamos la escalera de validación, y constituyen el esqueleto de toda esta parte.

### 29. La escalera: cuatro escalones  ·  ~1,5 min

Esta es la escalera, y conviene retener los cuatro escalones porque todas las tablas que siguen están organizadas de este modo, de izquierda a derecha.

El primero parte las filas al azar, y responde si el método funciona con otra fila de esta misma tabla. Es el escenario más benigno, y aquel en que la intercambiabilidad se cumple por construcción.

El segundo aparta compuestos enteros: todas las filas de un péptido quedan del mismo lado. Responde si funciona con un péptido que el modelo nunca observó.

El tercero aparta publicaciones enteras, y responde si funciona con un péptido de otro laboratorio, con otro medio de cultivo y otras cepas, que es la situación real de aplicación.

Y el cuarto hace lo mismo, pero además aparta publicaciones para calibrar. Esa diferencia parece un detalle y resultó ser el hallazgo principal del trabajo.

Respecto de la escala del cómputo: los cuatro escalones se corrieron con los dos modelos y con los tres métodos, y cada combinación se repitió con 25 particiones. Son 600 resultados, y todas las cifras que siguen son promedios sobre esas 25.

### 30. Cada escalón hace lo que promete  ·  ~1,5 min

Esta tabla contabiliza, para cada escalón, cuántos compuestos y cuántas publicaciones quedan de ambos lados simultáneamente. Es la verificación de que cada escalón hace lo que promete: está medido, no afirmado.

Primera columna: en el escalón al azar hay 444 compuestos de ambos lados, es decir que el modelo entrena con un péptido y luego se lo evalúa con ese mismo péptido contra otra bacteria. Es la fuga anticipada en la primera parte. El segundo escalón aparta compuestos y esa columna pasa a cero; el tercero aparta publicaciones y la columna de publicaciones pasa a cero también.

Corresponde ahora atender a la última columna, que es la que modificó el trabajo: cuántas publicaciones comparten el entrenamiento y la calibración. En los tres primeros escalones son entre 92 y 121. Nos esforzábamos en separar la prueba mientras calibrábamos con publicaciones que el modelo prácticamente conocía, y la vara proviene precisamente de allí.

El cuarto escalón lleva esa columna a cero. Lo incorporamos después de una revisión interna del grupo, y fue el cambio más importante que realizamos.

### 31. Cubrir el 90% es trivial si se responde siempre “no sé”  ·  ~1,5 min

Antes de los resultados, la advertencia metodológica más importante del trabajo, porque define cómo deben leerse todas las tablas que siguen.

Medimos dos cantidades, y van siempre juntas. La cobertura: la proporción de casos en que la etiqueta verdadera quedó dentro del conjunto, que es la promesa, con objetivo 0,90. Y el tamaño del conjunto, que aquí se resume en la proporción de casos en que el conjunto contuvo las dos etiquetas, es decir la proporción de "no sé". Ese es el precio.

Van juntas porque la cobertura por sí sola no permite evaluar nada. Un método que responda siempre el conjunto con las dos etiquetas alcanza cobertura 100%: cumple la promesa a la perfección y carece por completo de utilidad, porque nunca se pronuncia. La cobertura resulta fácil de alcanzar si el precio es indiferente.

Y medimos otras dos coberturas, que responden las preguntas dos y tres de la hipótesis: la de dentro de cada clase, y la del 10% mejor ranqueado, que es lo que denominamos el decil superior.

### 32. El modelo de menor desempeño también llega al 90%  ·  ~1,5 min

Primer resultado, y es el que confirma la teoría.

Estamos en el escalón al azar, donde la intercambiabilidad se cumple por construcción, de modo que aquí el método debería funcionar con exactitud. Y así ocurre: la cobertura resulta 0,902 con la logística y 0,903 con el Random Forest, frente a un objetivo de 0,90.

Las barras azules corresponden a los modelos por sí solos, sin conforme: 0,691 la logística y 0,821 el Random Forest. Esos son sus porcentajes de acierto, muy por debajo del 90% que sus probabilidades sugerían, y esa distancia es la brecha mencionada antes.

El punto central: el modelo de menor desempeño también alcanza el 90%. La logística, que acierta 69 de cada 100, con conforme cubre 90 de cada 100. Y conviene subrayar qué no hizo falta para conseguirlo: no mejoramos el modelo, no lo reentrenamos, no tocamos ningún hiperparámetro. Las probabilidades que ingresan son exactamente las mismas; lo único que cambió es cómo se las convierte en una decisión.

En consecuencia, la predicción conforme no requiere un buen modelo. Requiere un modelo honesto, y honesto significa aquí calibrado contra datos que no observó.

### 33. Un modelo peor paga su error en ambigüedad  ·  ~1,5 min

El resultado anterior, sin esta diapositiva, quedaría incompleto: ambos modelos alcanzaron el 90%, pero no al mismo precio.

Aquí está la proporción de "no sé" a lo largo de los cuatro escalones. En el escalón al azar la logística debe responder "no sé" en el 56% de los casos; el Random Forest, en el 20%. Igual cumplimiento de la promesa, casi el triple de precio.

Esa es la formulación que resume el resultado: un modelo de menor desempeño no pierde validez, paga su error en ambigüedad. La predicción conforme no corrige al modelo deficiente, lo obliga a explicitar esa deficiencia, y se la hace explicitar en forma de conjuntos más amplios.

Obsérvese además cómo crece la proporción de "no sé" al avanzar hacia la derecha, con ambos modelos. Cuanto más exigente el escenario, más ambiguo debe volverse el método para sostener la misma promesa, hasta el 69% de la logística en el último escalón.

Eso, enunciado en general, es la conclusión del trabajo: la garantía no es gratuita, y su precio se paga en ambigüedad.

### 34. El promedio esconde a la clase minoritaria  ·  ~1,5 min

Segundo resultado, y es el que estuvo a punto de pasar inadvertido.

Atendiendo únicamente a la cobertura global, Mondrian parecía no aportar nada: en el escalón al azar resulta 0,902 frente a 0,903 del conforme común. Estuvimos a punto de retirarlo del trabajo, hasta que medimos la cobertura dentro de cada clase, que es lo que muestra el gráfico.

Obsérvese el panel izquierdo, conforme con una sola vara, en el escalón por publicación: cubre el 93% de los activos y el 71% de los inactivos. El promedio da 0,837 y parece razonable, pero dentro hay una clase a la que el método le falla por veinte puntos.

Es el mecanismo que anticipamos con los dos umbrales: con una sola vara el método alcanza el promedio apoyándose en la clase mayoritaria, los activos, que son el 58% de los datos y los casos más fáciles. En el panel derecho Mondrian empareja: 87,3 y 83,6, y la brecha entre clases pasa de 22 puntos a menos de 4.

Y la lección excede este trabajo: una métrica agregada puede cumplirse mientras dentro hay un subgrupo al que el sistema le falla de manera sistemática.

### 35. La cobertura se cae de 0,903 a 0,837  ·  ~1,5 min

Tercer resultado, y es el central del trabajo.

Aquí está la cobertura del método conforme a lo largo de los cuatro escalones, con ambos modelos: la logística en coral, el Random Forest en azul, y la línea punteada es el objetivo de 0,90.

Siguiendo la línea del Random Forest: parte exactamente en 0,903 en el escalón al azar, desciende levemente por compuesto, a 0,884, y cae a 0,837 al apartar publicaciones enteras. La logística hace lo propio de manera más suave: desciende hasta 0,877.

La lectura inmediata, y la que hicimos nosotros al principio, era esta: cuando el péptido proviene de otro laboratorio, la intercambiabilidad se rompe, y rota la intercambiabilidad se pierde la garantía.

Corresponde señalar algo sobre la forma de la caída: desciende a 0,837, no a 0,50. El método se degrada de manera gradual. Es un hallazgo empírico y resulta relevante porque la teoría allí no promete nada: rota la intercambiabilidad, la cobertura podría haber tomado cualquier valor.

Pero el cuarto punto de ambas líneas, el que vuelve a ascender, nos obligó a revisar la explicación.

### 36. El desvío venía de la calibración  ·  ~2,5 min

Esta es la diapositiva que concentra el hallazgo principal del trabajo.

Al incorporar el cuarto escalón —el que aparta publicaciones también para calibrar— la cobertura observada retornó de 0,837 a 0,901. Conviene ser preciso: lo que se recupera es la cobertura empírica, no la garantía formal. Las publicaciones de calibración siguen siendo distintas de las de prueba, de modo que la intercambiabilidad no queda restituida; lo que mostramos es que el desvío desaparece en la medición.

Los dos primeros renglones son la disconformidad media del modelo en calibración y en prueba. Conviene precisar qué es: el promedio de uno menos la probabilidad que el modelo le asignó a la etiqueta verdadera. No es la tasa de clasificación incorrecta; es exactamente la cantidad con la que se construye la vara, y por eso es la que corresponde mirar acá. En el escalón 3 se equivoca 0,257 en calibración y 0,388 en prueba —un 51% más de disconformidad en prueba que en calibración—, porque esta se componía de filas sorteadas de publicaciones que el modelo ya había visto al entrenar. La vara, calculada sobre esos casos fáciles, sale corta —0,619— y aplicada a la prueba deja la etiqueta verdadera fuera más seguido de lo que corresponde.

En el escalón 4 ambos errores son 0,393 y 0,391, prácticamente iguales. Eso es calibrar bien: que la calibración represente a la prueba en dificultad. La vara resulta 0,701 y la cobertura 0,901.

Corresponde una salvedad: entre un escalón y el otro no cambia solo la calibración, también cambia el entrenamiento, porque las publicaciones apartadas salen del conjunto de ajuste; comparten el 72% de las filas. Pero el confundidor empuja en contra de la mejora: el escalón 4 entrena con menos publicaciones y su error en prueba es apenas mayor, 0,391 contra 0,388. La ganancia no puede atribuirse a un modelo mejor, porque el modelo quedó levemente peor.

La conclusión: el escalón 3 no fallaba porque los péptidos vinieran de otro laboratorio, fallaba porque medíamos el error del modelo con los casos en los que menos se equivoca. Y el precio corresponde señalarlo: la proporción de "no sé" asciende del 32% al 53%.

### 37. En el decil superior no está garantizada  ·  ~2 min

Cuarto y último resultado, y es el que debimos matizar después de la revisión interna.

La pregunta era la tercera de la hipótesis: la garantía es un promedio sobre todos los candidatos, pero en el laboratorio se sintetizan los mejores. Comparamos, para el Random Forest, la cobertura sobre todos los casos frente a la del 10% mejor ranqueado.

Nuestra primera redacción afirmaba que la cobertura del decil queda por debajo del objetivo, y estaba sobreafirmado. Las barras verdes de los dos primeros escenarios dan 0,966 y 0,956, por encima del 90%; en los otros dos, 0,883 y 0,878, por debajo. Y la logística, que no está en el gráfico, no alcanza el objetivo en ninguno de los cuatro: su decil ronda 0,70.

Hay un dato que lo explica. En el decil superior la cobertura con conforme coincide exactamente con la del modelo solo, en los ocho casos que medimos. Ahí el conjunto nunca contiene las dos etiquetas: el "no sé", que es lo que compra la cobertura en el resto, no se emite. La cobertura del decil es, lisa y llanamente, la exactitud del modelo sobre los casos en los que está más seguro.

La conclusión correcta: el problema no es que la cobertura del subgrupo sea baja, es que no está garantizada, y encima es ahí donde el método no agrega nada. Que es lo que predice el resultado de imposibilidad de la segunda parte: la garantía marginal no se hereda a los subgrupos.

### 38. El mismo sesgo de selección, tres veces  ·  ~1,5 min

Esta diapositiva le da unidad al trabajo, porque los tres hallazgos son en realidad el mismo: tres fugas, en tres lugares distintos del procedimiento, y las tres con el mismo mecanismo.

La primera ya la mencionamos y no es nuestra: la búsqueda de hiperparámetros del proyecto doctoral, que medida sin anidar aparentaba dos puntos de AUC y medida correctamente no aportaba nada.

La segunda la detectó una revisión interna del grupo. Estandarizábamos los descriptores con la media y el desvío de la tabla completa, antes de partir en entrenamiento y prueba, lo que filtra información de la prueba hacia el ajuste. La corregimos y medimos el efecto: aparece en el tercer decimal. Pequeño, pero real.

La tercera es la que acabamos de ver, y es la que modificó la conclusión principal.

Las tres tienen la misma forma: una parte del procedimiento observa datos que luego se emplean para evaluarlo, y el resultado mejora de manera artificial. Que es, en definitiva, el mismo problema que la predicción conforme resuelve en el nivel de la predicción individual.

### 39. El 94% de la variabilidad viene de cómo se parte  ·  ~2 min

Una nota metodológica que vale la pena, porque pocos trabajos la incluyen y a nosotros nos modificó una conclusión.

Cada escenario se corrió 25 veces, con particiones distintas. Una sola corrida no alcanza: una partición es un sorteo, y qué filas quedan de cada lado modifica el resultado.

Obsérvense los rangos de la tabla. El escalón por publicación va de 0,769 a 0,889; el cuarto, de 0,830 a 0,951. Se superponen, de modo que quien corra una sola vez puede obtener 0,889 en el escalón 3 y 0,830 en el cuarto, y concluir lo contrario de lo correcto. No es hipotético: la primera partición que corrimos del cuarto escalón dio 0,830.

Ahora bien, esos rangos comparan corridas sueltas. Comparadas de a pares —la misma partición en un escalón y en el otro— el resultado es mucho más firme: el bosque mejora en las 25 particiones, sin una sola excepción, con una mejora mínima de 0,014 y media de 0,064. El pareo es legítimo porque para una misma semilla el conjunto de prueba es idéntico en ambos escalones. Lo que cambia entre uno y otro es de dónde sale la calibración y, con ella, qué publicaciones quedan disponibles para entrenar: es la misma salvedad de la diapositiva anterior, y empuja en contra de la mejora.

Y medimos de dónde viene la variabilidad: fijando la partición y variando solo la semilla del bosque, la cobertura se desplaza poco más de dos puntos; variando la partición, doce. La partición explica entre el 94% y el 96% de la varianza según el escalón, de donde se sigue que conviene invertir el cómputo en más particiones.

### 40. Qué nos llevamos  ·  ~1,5 min

Cerramos con cuatro conclusiones.

La primera es que la garantía se verifica. Donde la intercambiabilidad vale, la cobertura observada fue 0,903 frente a un objetivo nominal de 0,90: es el valor esperado, sin suponer ninguna distribución y con la muestra disponible.

La segunda es la que más nos sorprendió: la predicción conforme no requiere un buen modelo. El que acierta 69 de cada 100 alcanza la misma cobertura que el que acierta 82. Lo que requiere es un modelo honesto, calibrado contra datos que no observó.

La tercera es el precio. Cada garantía adicional cuesta conjuntos más amplios: pasar de cobertura en promedio a cobertura por clase incrementa la proporción de "no sé". No hay forma de obtener una garantía más fuerte sin pagarla.

Y la cuarta es la lección más transferible. En tres ocasiones atribuimos a las características del problema un desvío que provenía de nuestro procedimiento de evaluación. El supuesto del método es exigente, pero bastante menos que la disciplina necesaria para verificarlo sin sesgar el resultado de manera inadvertida.

### 41. Gracias

Gracias.

Todo está en el repositorio: el script de R con el experimento completo, el notebook con los resultados y los gráficos, un documento con el marco teórico y las demostraciones, y el pipeline de preparación de datos que va de la base cruda al CSV final.
