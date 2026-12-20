# ¿Se cumple la garantía?

*13 diapositivas · 2135 palabras · unos 16 minutos hablados a 130 palabras por minuto.*

Esto es lo que se dice encima de cada diapositiva. No hace falta leerlo literal: es el punteo de lo que tiene que quedar dicho, en orden.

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
