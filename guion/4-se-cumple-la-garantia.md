# ¿Se cumple la garantía?

*13 diapositivas · 2119 palabras · unos 16 minutos hablados a 130 palabras por minuto.*

Esto es lo que se dice encima de cada diapositiva. No hace falta leerlo literal: es el punteo de lo que tiene que quedar dicho, en orden.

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
