# Guion completo

*40 diapositivas · 5713 palabras · unos 44 minutos hablados a 130 palabras por minuto.*

Esto es lo que se dice encima de cada diapositiva. No hace falta leerlo literal: es el punteo de lo que tiene que quedar dicho, en orden.

---

## Apertura

*Diapositivas 2 a 4 · unos 3 minutos.*

### 2. El problema  ·  ~1 min

El problema del que parte el trabajo es concreto: viene de un proyecto de búsqueda de péptidos
antimicrobianos.

Un modelo informa que cierto péptido es activo contra E. coli con probabilidad 0,87. Con ese
número hay que decidir si se manda a sintetizar, lo que implica tiempo y costo.

La pregunta que nos hicimos es la más elemental: qué significa ese 0,87. Uno esperaría que, de
mil casos en los que el modelo dice 0,87, acierte alrededor de 870. En la práctica eso casi
nunca ocurre. Ese número sale de un modelo ajustado a datos, no de una garantía.

De esa pregunta se desprende todo el trabajo.

### 3. No compiten: contestan preguntas distintas  ·  ~1,5 min

El tema que elegimos de la lista de la cátedra es la comparación entre el enfoque GLM y la
predicción conforme.

Conviene aclarar primero a qué nivel se compara. No comparamos dos modelos: comparamos dos
marcos, y ambos responden a la misma cuestión —de dónde sale la incertidumbre— de maneras
opuestas.

El GLM ofrece una garantía que depende de que el modelo esté bien especificado. A cambio
entrega mucho: errores estándar, intervalos de confianza y test sobre los coeficientes.
Supuestos fuertes, conclusiones fuertes.

La predicción conforme exige casi nada: un solo supuesto, la intercambiabilidad. A cambio
entrega una sola cosa, pero la entrega con muestra finita y sin suponer ninguna distribución.
Supuestos débiles, conclusiones débiles.

La conclusión del trabajo es que no compiten. El GLM responde qué propiedades gobiernan la
actividad; la predicción conforme responde cuánta confianza merece un candidato puntual.

### 4. La hipótesis, en tres preguntas  ·  ~1 min

La hipótesis del trabajo es la promesa del método, y la desagregamos en tres preguntas, que son
las tres partes de los resultados.

La primera es la directa: si ese promedio se cumple. La respuesta será que sí, y con precisión,
cuando el supuesto se cumple.

La segunda es más fina. Ese 90% es un promedio sobre todo el conjunto. La pregunta es si también
se cumple dentro de cada clase, o si una clase está compensando a la otra.

Y la tercera es la que importa en la práctica: no se sintetizan todos los candidatos, sino los
diez o veinte mejor rankeados. La pregunta es si la garantía vale en ese subgrupo.

Adelanto las respuestas: la primera da que sí, la segunda que no, y la tercera que a veces.

---

## El problema y el enfoque GLM

*Diapositivas 6 a 17 · unos 13 minutos.*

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

---

## La predicción conforme

*Diapositivas 19 a 30 · unos 12 minutos.*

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

---

## ¿Se cumple la garantía?

*Diapositivas 32 a 44 · unos 16 minutos.*

### 32. Se parte en tres, no en dos  ·  ~1,5 min

Lo primero es que la predicción conforme requiere tres conjuntos de datos, no dos: el de
entrenamiento, donde el modelo aprende; el de calibración, del que sale la vara; y el de prueba,
donde se verifica si la promesa se cumple.

El conjunto intermedio es necesario porque la vara mide cuánto se equivoca el modelo. Si se la
calculara con los mismos datos con los que se entrenó, el modelo ya los conoce, se equivoca
poco, y la vara resultaría demasiado corta. Los conjuntos quedarían pequeños y la garantía no se
cumpliría.

Ese es el costo estructural del método: se resigna una porción de los datos que podría haberse
usado para entrenar.

Sobre esa partición en tres construimos cuatro escenarios, cada uno más exigente que el
anterior. Los llamamos la escalera de validación.

### 33. La escalera: cuatro peldaños  ·  ~1 min

Esta es la escalera.

El primer peldaño parte filas al azar y responde si el método funciona con otra fila de la misma
tabla. El segundo aparta compuestos enteros: si funciona con un péptido nunca visto. El tercero
aparta publicaciones: si funciona con un péptido de otro laboratorio, con otro medio de cultivo
y otras cepas. Y el cuarto, además, aparta publicaciones para calibrar.

En la diapositiva siguiente está medido que cada peldaño hace lo que promete.

### 34. Cada peldaño hace lo que promete  ·  ~2,5 min

Esta tabla cuenta compuestos y publicaciones que quedan de ambos lados, y es una de las más
informativas del trabajo, porque muestra medido que cada peldaño cumple lo que anuncia.

En el peldaño al azar, 444 compuestos quedan de ambos lados: el modelo entrena con un péptido y
después se lo evalúa con el mismo péptido contra otra bacteria.

El segundo aparta compuestos enteros, y esa columna pasa a cero. El tercero aparta
publicaciones, y pasa a cero también la columna de publicaciones.

Ahora bien, obsérvese la última columna, que es la que modificó el trabajo. En los tres primeros
peldaños la calibración comparte entre 92 y 121 publicaciones con el entrenamiento, sobre un
total de 174. Es decir, nos esforzábamos en separar la prueba mientras calibrábamos con datos
que el modelo prácticamente conocía. Y la vara sale justamente de ese lado.

El cuarto peldaño lleva esa columna a cero. Lo incorporamos después de una revisión interna del
grupo, y fue el cambio más importante que hicimos.

### 35. Cubrir el 90% es trivial si contestás siempre “no sé”  ·  ~1,5 min

Acá va la advertencia metodológica más importante del trabajo.

Medimos dos cosas centrales: la cobertura, que es cuántas veces la etiqueta verdadera quedó
dentro del conjunto, y el tamaño del conjunto, que es el precio.

Se leen juntas, siempre, porque la cobertura por sí sola no permite evaluar nada. Un método que
devuelva siempre el conjunto con las dos etiquetas alcanza cobertura 100%: cumple la promesa a
la perfección y es completamente inútil.

Por eso en todas nuestras tablas la cobertura y la proporción de "no sé" aparecen juntas. Un
0,90 sin el tamaño al lado omite la mitad de la información.

Medimos además la cobertura dentro de cada clase y en el decil superior del ranking, que son las
dos preguntas finas de la hipótesis.

### 36. El modelo malo también llega al 90%  ·  ~2 min

Primer resultado, y es el que confirma la teoría.

En el peldaño al azar, donde el supuesto se cumple por construcción, la predicción conforme da
0,902 con la logística y 0,903 con el bosque, frente a un objetivo de 0,90. Exacto en ambos
casos.

Las barras azules corresponden a los modelos solos: 0,691 la logística y 0,821 el bosque. Esos
son sus porcentajes de acierto, muy por debajo del 90% que sus probabilidades sugerían.

El punto a destacar es este: el modelo menos preciso también alcanza el 90%. La logística, que
acierta 69 de cada 100, con conforme cubre 90 de cada 100. No hubo que mejorar el modelo ni
reentrenar nada; las probabilidades son exactamente las mismas. Lo único que cambió es cómo se
las convierte en una decisión.

La predicción conforme no requiere un buen modelo. Requiere un modelo honesto, y honesto acá
significa calibrado contra datos que no vio.

### 37. Un modelo peor paga su error en ambigüedad  ·  ~2 min

Acá está la otra mitad del resultado, que no puede omitirse.

Ambos modelos alcanzaron el 90%, pero no al mismo costo.

La logística debe responder "no sé" en el 56% de los casos; el bosque, en el 20%. Igual
cumplimiento de la promesa, casi el triple de precio.

Esa es la formulación que resume el resultado: un modelo menos preciso no pierde validez, sino
que paga su error en ambigüedad. La predicción conforme no corrige al modelo deficiente; lo
obliga a explicitar esa deficiencia mediante conjuntos más amplios.

Obsérvese además cómo crece la proporción de "no sé" a medida que se avanza en la escalera,
hacia la derecha. Cuanto más exigente el escenario, más ambiguo debe volverse el método para
sostener la misma promesa.

Eso, enunciado en general, es la conclusión del trabajo: la garantía no es gratuita, y su precio
se paga en ambigüedad.

### 38. El promedio esconde a la clase minoritaria  ·  ~2,5 min

Segundo resultado, y es el que estuvo a punto de pasarnos inadvertido.

Mirando solo la cobertura global, Mondrian parecía no aportar nada: 0,901 contra 0,903 en el
peldaño al azar. Dos milésimas de diferencia, lo que sugería una complicación innecesaria.

Hasta que medimos la cobertura dentro de cada clase.

Obsérvese el panel de la izquierda, conforme con una sola vara, en el peldaño por publicación:
cubre el 93% de los activos y el 70% de los inactivos. El promedio da 0,838 y parece razonable.
Pero dentro hay una clase a la que el método le falla por veinte puntos.

Lo que ocurría es que, con una sola vara, el método alcanza el promedio apoyándose en la clase
mayoritaria. Los activos son el 58% de los datos y resultan más fáciles; el método los cubre en
exceso y compensa lo que pierde con los inactivos.

En el panel de la derecha, Mondrian empareja: 87,5 y 83,2. La brecha pasa de 22 puntos a 4.

La lección es general y excede este trabajo: una métrica agregada puede cumplirse mientras
dentro hay un subgrupo al que el sistema le falla de manera sistemática. Si no se desagrega, no
se detecta.

### 39. La cobertura se cae de 0,903 a 0,838  ·  ~2 min

Tercer resultado, y es el central del trabajo.

Acá se observa la cobertura del método conforme a lo largo de la escalera. Parte exactamente en
0,90 en el peldaño al azar, desciende levemente por compuesto, y cae a 0,838 cuando apartamos
publicaciones enteras.

La lectura inmediata, y la que hicimos nosotros en un primer momento, es esta: cuando el péptido
proviene de otro laboratorio, con otro medio de cultivo y otras cepas, la intercambiabilidad se
rompe y con ella se pierde la garantía.

Hay algo relevante en la forma de la caída: desciende a 0,838, no a 0,50. El método se degrada
de manera gradual, no abrupta. Es un hallazgo empírico que vale la pena señalar, porque la
teoría allí no promete nada: rota la intercambiabilidad, la cobertura podría haber tomado
cualquier valor.

Pero el cuarto punto de la línea nos obligó a revisar la explicación.

### 40. El desvío venía de la calibración  ·  ~3 min

Esta es la diapositiva que concentra el hallazgo principal del trabajo.

Al incorporar el cuarto peldaño —el que aparta publicaciones también para calibrar— la cobertura
volvió de 0,838 a 0,900, por completo.

La tabla explica el motivo. Conviene leer con detenimiento los dos primeros renglones.

En el peldaño 3, el modelo se equivoca 0,257 en calibración y 0,387 en prueba: un 50% menos de
error en calibración. La razón es que la calibración estaba formada por filas sorteadas de
publicaciones que el modelo ya había visto durante el entrenamiento, es decir, casos fáciles
para él. La vara se calcula sobre esos casos y resulta 0,618. Al aplicar esa vara corta al
conjunto de prueba, donde el modelo se equivoca mucho más, la etiqueta verdadera queda fuera.

En el peldaño 4: 0,393 en calibración y 0,390 en prueba, prácticamente el mismo valor. Eso es lo
que significa calibrar correctamente: el conjunto de calibración representa al de prueba. La
vara resulta 0,700, mayor porque está medida sobre la dificultad real, y la cobertura da 0,900.

La conclusión cambia, entonces. El peldaño 3 no fallaba porque los péptidos provinieran de otro
laboratorio, sino porque medíamos el error del modelo usando justamente los casos en los que
menos se equivoca. La vara resultó 0,082 más corta de lo que correspondía, y esos 0,082 son
exactamente la diferencia entre 0,838 y 0,900.

El precio: la proporción de "no sé" sube del 32% al 52%.

### 41. En el decil superior no está garantizada  ·  ~2,5 min

Cuarto y último resultado, y es el que matizamos después de la revisión interna.

La pregunta era la siguiente: la garantía es un promedio sobre todos los candidatos, pero no se
sintetizan todos, sino el 10% mejor rankeado. La cuestión es si la garantía vale ahí.

Nuestra primera redacción afirmaba que no, que la cobertura del decil queda por debajo del
objetivo. Eso estaba sobreafirmado. Obsérvense las barras verdes del bosque: 0,966 y 0,955 en
los dos primeros escenarios. Supera el 90%, no queda por debajo.

Pero en los otros dos da 0,884 y 0,874, por debajo. Y la logística no alcanza el objetivo en
ninguno.

La conclusión correcta, y es mejor que la anterior, es esta: el problema no es que la cobertura
del subgrupo sea baja, sino que no está garantizada. En unos casos da 0,966 y en otros 0,874,
con el mismo método, y no hay manera de anticipar cuál corresponde.

Y eso no es una particularidad de nuestros datos: es exactamente lo que predice el resultado de
imposibilidad que vimos en la segunda parte.

### 42. El mismo sesgo de selección, tres veces  ·  ~2 min

Esto es lo que le da unidad al trabajo.

Encontramos tres fugas, en tres lugares distintos, y las tres responden al mismo mecanismo.

La primera no es nuestra: proviene del proyecto doctoral del que salen los datos. Una búsqueda
de hiperparámetros que, sin anidar, parecía ganar entre medio punto y dos de AUC. Medida
correctamente, no aportaba nada: esos puntos eran optimismo de selección.

La segunda la detectó una revisión interna del grupo. Estandarizábamos los descriptores usando
la media y el desvío de la tabla completa, antes de partir, lo que filtra información del
conjunto de prueba hacia el ajuste. La corregimos y medimos el efecto: tercer decimal. Pequeño,
pero real.

La tercera es la que acabamos de ver, y es la que modificó la conclusión principal.

Las tres tienen la misma forma: una parte del procedimiento observa datos que luego se usan para
evaluarlo, y el resultado mejora de manera artificial. Que es, en definitiva, el mismo problema
que la predicción conforme resuelve en el nivel de la predicción individual.

### 43. El 97% de la variabilidad viene de cómo se parte  ·  ~2 min

Una nota metodológica que vale la pena, porque pocos trabajos la incluyen.

Cada escenario se corrió 25 veces, con particiones distintas. Una sola corrida no alcanza porque
una partición es un sorteo y los resultados varían.

Obsérvense los rangos. El peldaño por publicación va de 0,766 a 0,882; el cuarto, de 0,830 a
0,954. Y se superponen. Una sola corrida del peldaño 3 puede dar 0,882, y una sola del peldaño 4
puede dar 0,830. Con esas dos corridas se habría concluido exactamente lo contrario de lo
correcto. De hecho nos ocurrió: la primera partición del cuarto peldaño dio 0,830.

Medimos también de dónde proviene esa variabilidad, porque intervienen dos fuentes de azar:
cómo se parten los datos y el azar interno del bosque. Fijando la partición y variando solo el
bosque, la cobertura se mueve dos puntos; variando la partición, se mueve doce. En varianza, la
partición explica el 97%.

Eso tiene una consecuencia práctica: conviene invertir el cómputo en más particiones antes que
en más corridas del modelo sobre la misma partición. Verificamos además con 100 particiones que
ningún resultado se desplaza más de tres milésimas.

### 44. Qué nos llevamos  ·  ~2 min

Cerramos con cuatro conclusiones.

La primera es que la garantía se verifica. Donde el supuesto se cumple, la cobertura observada
es 0,903 frente a un objetivo nominal de 0,90. No es una aproximación: es el valor esperado. Y
vale sin suponer ninguna distribución y con muestra finita, lo que resulta notable.

La segunda es la que más nos sorprendió: la predicción conforme no requiere un buen modelo. El
modelo que acierta 69 de cada 100 alcanza igualmente el 90% de cobertura. Lo que requiere es un
modelo honesto, calibrado contra datos que no vio. Un modelo menos preciso no pierde validez:
paga su error en ambigüedad.

La tercera es el precio. Cada garantía adicional cuesta conjuntos más amplios: pasar de
cobertura marginal a cobertura por clase aumenta la proporción de "no sé". No existe forma de
obtener una garantía más fuerte sin costo, y el trabajo lo muestra medido en cada paso.

La cuarta es la lección más transferible. En tres ocasiones atribuimos a las características del
problema un desvío que en realidad provenía de nuestro procedimiento de evaluación. El supuesto
es exigente, pero bastante menos exigente que la disciplina necesaria para verificarlo sin
sesgar el resultado de manera inadvertida.
