# ¿Se cumple la garantía?

*13 diapositivas · 2891 palabras · unos 22 minutos hablados a 130 palabras por minuto.*

Esto es lo que se dice encima de cada diapositiva. No hace falta leerlo literal: es el punteo de lo que tiene que quedar dicho, en orden.

### 32. Se parte en tres, no en dos  ·  ~1,5 min

Lo primero de la tercera parte es una consecuencia práctica del método: la predicción conforme necesita tres conjuntos de datos, no dos. El de entrenamiento, donde el modelo aprende; el de calibración, de donde sale la vara; y el de prueba, donde se verifica si la promesa se cumple.

Por qué hace falta el del medio. Porque la vara mide cuánto se equivoca el modelo, y si se la calculara con los mismos datos con los que se entrenó, el modelo ya los conoce y se equivoca poco. Los puntajes saldrían artificialmente bajos, la vara saldría demasiado corta, los conjuntos demasiado chicos, y la garantía no se cumpliría. La vara tiene que medirse sobre datos que el modelo no vio.

Ese es el costo estructural del método: hay que resignar una porción de los datos que podría haberse usado para entrenar. En nuestro caso, un 20% del total.

Y sobre esa partición en tres armamos cuatro escenarios, cada uno más exigente que el anterior. Les decimos la escalera de validación, y es el esqueleto de toda esta parte.

### 33. La escalera: cuatro peldaños  ·  ~1 min

Esta es la escalera, y conviene retener los cuatro peldaños porque todas las tablas que siguen están organizadas así, de izquierda a derecha.

El primer peldaño parte las filas al azar, y contesta si el método funciona con otra fila de esta misma tabla. Es el escenario más benigno, y es donde la intercambiabilidad se cumple por construcción, porque partir al azar es justamente lo que la define.

El segundo aparta compuestos enteros: todas las filas de un péptido van al mismo lado. Contesta si funciona con un péptido que el modelo nunca vio.

El tercero aparta publicaciones enteras. Contesta si funciona con un péptido que viene de otro laboratorio, medido con otro medio de cultivo y contra otras cepas, que es la situación real cuando uno quiere usar el modelo.

Y el cuarto hace lo mismo que el tercero pero además aparta publicaciones para calibrar. La diferencia entre el tercero y el cuarto parece un detalle y resultó ser el hallazgo principal del trabajo.

Dos cosas sobre la escala del cómputo. Los cuatro peldaños se corrieron con los dos modelos y con los tres métodos —el modelo solo, conforme y Mondrian—, y cada combinación se repitió con 25 particiones distintas. Son 600 resultados, y todas las cifras que siguen son promedios sobre esas 25 particiones.

### 34. Cada peldaño hace lo que promete  ·  ~2,5 min

Esta tabla cuenta, para cada peldaño, cuántos compuestos y cuántas publicaciones quedan de los dos lados a la vez. Es de las más informativas del trabajo, porque muestra medido que cada peldaño hace efectivamente lo que dice hacer, en lugar de que lo digamos nosotros.

Primera columna. En el peldaño al azar hay 444 compuestos que están de los dos lados: el modelo entrena con un péptido y después se lo evalúa con ese mismo péptido contra otra bacteria. Es la fuga que anticipamos en la primera parte.

El segundo peldaño aparta compuestos, y esa columna pasa a cero, como corresponde. El tercero aparta publicaciones, y la columna de publicaciones pasa a cero también.

Ahora, la última columna, que es la que cambió el trabajo. Mide cuántas publicaciones comparten el entrenamiento y la calibración. En los tres primeros peldaños son entre 92 y 121: nos esforzábamos en separar la prueba, mientras calibrábamos con datos de publicaciones que el modelo prácticamente conocía. Y la vara sale justamente de ahí, del conjunto de calibración.

El cuarto peldaño lleva esa columna a cero. Lo agregamos después de una revisión interna del grupo, y fue el cambio más importante que hicimos.

### 35. Cubrir el 90% es trivial si contestás siempre “no sé”  ·  ~1,5 min

Antes de los resultados, la advertencia metodológica más importante del trabajo, porque define cómo hay que leer todas las tablas que siguen.

Medimos dos cosas, y van siempre juntas. La primera es la cobertura: la proporción de casos en que la etiqueta verdadera quedó adentro del conjunto. Esa es la promesa, y el objetivo es 0,90. La segunda es el tamaño del conjunto, que en nuestro caso se resume en la proporción de casos en que el conjunto trajo las dos etiquetas, o sea la proporción de "no sé". Ese es el precio.

Hay que leerlas juntas siempre, porque la cobertura sola no permite evaluar nada. Un método que conteste siempre el conjunto con las dos etiquetas tiene cobertura 100%: cumple la promesa a la perfección y no sirve para nada, porque nunca dice nada. La cobertura es fácil de conseguir si a uno no le importa el precio.

Por eso en todas nuestras tablas la cobertura y la proporción de "no sé" aparecen una al lado de la otra. Un 0,90 sin el tamaño al lado es media información.

Y medimos además otras dos coberturas, que son las que contestan las preguntas dos y tres de la hipótesis: la cobertura adentro de cada clase, y la cobertura adentro del 10% mejor ranqueado, que es lo que llamamos el decil superior.

### 36. El modelo malo también llega al 90%  ·  ~2 min

Primer resultado, y es el que confirma la teoría.

Estamos en el peldaño al azar, donde la intercambiabilidad se cumple por construcción, así que acá el método debería funcionar exactamente. Y funciona: la predicción conforme da 0,902 con la logística y 0,903 con el bosque, contra un objetivo de 0,90. Con los dos modelos, exacto.

Las barras azules son los modelos solos, sin conforme: 0,691 la logística y 0,822 el bosque. Esos son sus porcentajes de acierto, y están muy por debajo del 90% que sus probabilidades sugerían. Esa distancia entre la barra azul y la verde es la brecha de la que hablábamos en la segunda parte.

El punto fuerte es este: el modelo malo también llega al 90%. La logística, que acierta 69 de cada 100, con conforme cubre 90 de cada 100. Y hay que subrayar qué no hicimos para conseguirlo: no mejoramos el modelo, no lo reentrenamos, no le cambiamos un solo hiperparámetro. Las probabilidades que entran son exactamente las mismas. Lo único que cambió es cómo se las convierte en una decisión.

Entonces la predicción conforme no necesita un buen modelo. Necesita un modelo honesto, y honesto acá quiere decir calibrado contra datos que no vio.

### 37. Un modelo peor paga su error en ambigüedad  ·  ~2 min

Pero el resultado anterior solo, sin esta diapositiva, estaría incompleto. Porque los dos modelos llegaron al 90%, sí, pero no al mismo precio.

Acá está la proporción de "no sé", o sea de casos en que el conjunto trajo las dos etiquetas, a lo largo de los cuatro peldaños. En el peldaño al azar la logística tiene que contestar "no sé" en el 56% de los casos; el bosque, en el 20%. Mismo cumplimiento de la promesa, casi el triple de precio.

Esa es la frase que resume el resultado: un modelo peor no pierde validez, paga su error en ambigüedad. La predicción conforme no arregla al modelo malo, lo obliga a confesar que es malo, y se lo hace confesar en forma de conjuntos más grandes.

Miren además cómo crece la proporción de "no sé" al avanzar hacia la derecha, es decir, al hacer el escenario más exigente. Con los dos modelos. Cuanto más difícil el escenario, más ambiguo tiene que volverse el método para sostener la misma promesa, hasta llegar al 69% de la logística en el último peldaño.

Eso, dicho en general, es la conclusión del trabajo: la garantía no es gratis, y el precio se paga en ambigüedad.

### 38. El promedio esconde a la clase minoritaria  ·  ~2,5 min

Segundo resultado, y es el que casi se nos pasa por alto.

Mirando solo la cobertura global, Mondrian parecía no aportar nada. En el peldaño al azar da 0,902 contra 0,903 del conforme común: una milésima de diferencia. Parecía una complicación sin sentido, y estuvimos por sacarlo del trabajo.

Hasta que medimos la cobertura adentro de cada clase, que es lo que está en el gráfico.

Miren el panel de la izquierda, que es conforme con una sola vara, en el peldaño por publicación. Cubre el 93% de los activos y el 71% de los inactivos. El promedio de las dos da 0,837 y parece razonable. Pero adentro hay una clase a la que el método le está fallando por veinte puntos.

Lo que pasaba es que, con una sola vara, el método alcanza el promedio apoyándose en la clase mayoritaria. Los activos son el 58% de los datos y son los casos más fáciles; el método los cubre de más, y eso le compensa lo que pierde con los inactivos.

En el panel de la derecha, Mondrian empareja: 87,2 y 83,6. La brecha entre las dos clases pasa de 22 puntos a menos de 4.

Y la lección excede este trabajo: una métrica agregada puede cumplirse mientras adentro hay un subgrupo al que el sistema le falla de manera sistemática. Si no se desagrega, no se ve.

### 39. La cobertura se cae de 0,903 a 0,837  ·  ~2 min

Tercer resultado, y es el central del trabajo.

Acá está la cobertura del método conforme a lo largo de los cuatro peldaños, con los dos modelos: la logística en coral, el bosque en azul, y la línea punteada es el objetivo de 0,90.

Sigan la línea del bosque. Arranca exactamente en 0,903 en el peldaño al azar, baja un poco por compuesto, a 0,884, y se cae a 0,837 cuando apartamos publicaciones enteras. La logística hace lo mismo de manera más suave: baja hasta 0,877.

La lectura inmediata, y es la que hicimos nosotros al principio, era esta: cuando el péptido viene de otro laboratorio, con otro medio de cultivo y otras cepas, la intercambiabilidad se rompe, y rota la intercambiabilidad se pierde la garantía. Suena perfectamente coherente con la teoría.

Hay algo que vale la pena señalar en la forma de la caída: baja a 0,837, no a 0,50. El método se degrada de a poco, no se desarma. Es un hallazgo empírico, y es interesante porque la teoría ahí no promete nada: una vez rota la intercambiabilidad, la cobertura podría haber dado cualquier cosa.

Pero el cuarto punto de las dos líneas, el que sube de nuevo, nos obligó a revisar toda la explicación.

### 40. El desvío venía de la calibración  ·  ~3 min

Esta es la diapositiva que concentra el hallazgo principal del trabajo.

Al agregar el cuarto peldaño —el que aparta publicaciones también para calibrar— la cobertura volvió de 0,837 a 0,901. Volvió entera, al valor nominal.

La tabla explica por qué, y conviene leer despacio los dos primeros renglones, que son el error medio del modelo en calibración y en prueba.

En el peldaño 3, el modelo se equivoca 0,257 en calibración y 0,387 en prueba: un 50% menos de error en calibración. La razón es la última columna de la tabla de los peldaños: la calibración estaba armada con filas sorteadas de publicaciones que el modelo ya había visto entrenando, o sea, casos fáciles para él. La vara se calcula sobre esos casos fáciles y da 0,618. Después esa vara corta se aplica al conjunto de prueba, donde el modelo se equivoca mucho más, y la etiqueta verdadera queda afuera más seguido de lo que debería.

En el peldaño 4 los dos errores son 0,393 y 0,390, prácticamente iguales. Eso es lo que significa calibrar bien: que el conjunto de calibración se parezca al de prueba en dificultad. La vara da 0,700, más larga porque está medida sobre la dificultad real, y la cobertura da 0,901.

Entonces la conclusión cambia. El peldaño 3 no fallaba porque los péptidos vinieran de otro laboratorio: fallaba porque estábamos midiendo el error del modelo justamente con los casos en los que menos se equivoca. La vara salía 0,082 más corta de lo que correspondía, y esos 0,082 de vara son los que faltaban para cubrir.

El precio, que hay que decirlo: la proporción de "no sé" sube del 32% al 53%.

### 41. En el decil superior no está garantizada  ·  ~2,5 min

Cuarto y último resultado, y es el que tuvimos que matizar después de la revisión interna.

La pregunta era la tercera de la hipótesis: la garantía es un promedio sobre todos los candidatos, pero en el laboratorio no se sintetizan todos, se sintetizan los mejores. Entonces, ¿vale la garantía adentro de ese grupo? Acá comparamos, para el bosque, la cobertura sobre todos los casos contra la cobertura sobre el 10% mejor ranqueado.

Nuestra primera redacción decía que no, que la cobertura del decil queda por debajo del objetivo. Y eso estaba sobreafirmado. Miren las barras verdes de los dos primeros escenarios: 0,967 y 0,956. Está por encima del 90%, no por debajo. En los casos fáciles el decil superior está mejor cubierto que el promedio, porque son justamente los casos en los que el modelo está más seguro.

Pero en los otros dos escenarios da 0,882 y 0,878, por debajo. Y la logística, que no está en este gráfico, no alcanza el objetivo en ninguno de los cuatro: su decil queda alrededor de 0,70.

Entonces la conclusión correcta, y nos parece mejor que la anterior, es esta: el problema no es que la cobertura del subgrupo sea baja, es que no está garantizada. Con el mismo método, en unos escenarios da 0,967 y en otros 0,878, y no hay forma de saber de antemano en cuál de los dos estamos parados.

Y eso no es una particularidad de nuestros datos: es exactamente lo que predice el resultado de imposibilidad que vimos en la segunda parte. La garantía marginal no se hereda a los subgrupos.

### 42. El mismo sesgo de selección, tres veces  ·  ~2 min

Esta diapositiva es la que le da unidad al trabajo, porque las tres cosas que encontramos son en realidad la misma.

Encontramos tres fugas, en tres lugares distintos del procedimiento, y las tres responden al mismo mecanismo.

La primera no es nuestra: viene del proyecto doctoral de donde salen los datos. Una búsqueda de hiperparámetros que, medida sin anidar, parecía ganar dos puntos de AUC. Medida correctamente, no ganaba nada: esos dos puntos eran optimismo de selección, el premio por haber elegido los hiperparámetros mirando los mismos datos con los que después se los evaluaba.

La segunda la encontró una revisión interna del grupo. Estandarizábamos los descriptores usando la media y el desvío de la tabla completa, antes de partir en entrenamiento y prueba, y eso filtra información de la prueba hacia el ajuste. La corregimos y medimos cuánto cambiaba: aparece en el tercer decimal. Chico, pero real, y lo dejamos documentado.

La tercera es la que acabamos de ver, y es la que cambió la conclusión principal del trabajo.

Las tres tienen exactamente la misma forma: una parte del procedimiento mira datos que después se usan para medirlo, y el resultado mejora de mentira. Que es, en el fondo, el mismo problema que la predicción conforme resuelve en el nivel de la predicción individual: la vara tiene que salir de datos que el modelo no vio.

### 43. El 97% de la variabilidad viene de cómo se parte  ·  ~2 min

Una nota metodológica que vale la pena, porque pocos trabajos la incluyen y a nosotros nos cambió una conclusión.

Cada escenario lo corrimos 25 veces, con particiones distintas. Una sola corrida no alcanza, porque una partición es un sorteo: qué filas caen en entrenamiento, cuáles en calibración y cuáles en prueba cambia el resultado.

Miren los rangos de la tabla. El peldaño por publicación va de 0,769 a 0,889 según la partición; el cuarto, de 0,830 a 0,951. Y los rangos se pisan. Es decir: una sola corrida del peldaño 3 puede dar 0,889, y una sola del peldaño 4 puede dar 0,830. Con esas dos corridas uno habría concluido exactamente lo contrario de lo correcto. Y no es hipotético: nos pasó, la primera partición que corrimos del cuarto peldaño dio 0,830.

Medimos también de dónde viene esa variabilidad, porque hay dos fuentes de azar: cómo se parten los datos y el azar interno del bosque, que elige al azar filas y variables para cada árbol. Fijando la partición y variando solo la semilla del bosque, la cobertura se mueve dos puntos. Variando la partición, se mueve doce. En términos de varianza, la partición explica el 97%.

Y eso tiene una consecuencia práctica concreta: si uno va a gastar cómputo, conviene gastarlo en más particiones antes que en más corridas del modelo sobre la misma partición. Verificamos además con 100 particiones que ningún resultado se corre más de tres milésimas.

### 44. Qué nos llevamos  ·  ~2 min

Cerramos con cuatro conclusiones.

La primera es que la garantía se verifica. Donde la intercambiabilidad vale, la cobertura observada fue 0,903 contra un objetivo nominal de 0,90. No es una aproximación razonable: es el valor esperado. Y vale sin suponer ninguna distribución y con la muestra que teníamos, lo cual, para cualquiera que venga de la estadística clásica, no es poco.

La segunda es la que más nos sorprendió: la predicción conforme no necesita un buen modelo. El modelo que acierta 69 de cada 100 llega a la misma cobertura del 90% que el que acierta 82. Lo que necesita es un modelo honesto, es decir, calibrado contra datos que no vio. Un modelo peor no pierde validez: paga su error en ambigüedad.

La tercera es el precio, y es la contracara de la segunda. Cada garantía adicional cuesta conjuntos más grandes: pasar de cobertura en promedio a cobertura por clase sube la proporción de "no sé". No hay forma de obtener una garantía más fuerte sin pagarla, y el trabajo lo muestra medido en cada paso.

Y la cuarta es la lección más transferible, que excede este trabajo. En tres ocasiones atribuimos a las características del problema un desvío que en realidad venía de nuestro procedimiento de evaluación. El supuesto del método es exigente, pero bastante menos exigente que la disciplina que hace falta para verificarlo sin sesgar el resultado sin darse cuenta.
