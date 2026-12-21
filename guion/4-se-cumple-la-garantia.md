# ¿Se cumple la garantía?

*13 diapositivas · 2503 palabras · unos 19 minutos hablados a 130 palabras por minuto.*

Esto es lo que se dice encima de cada diapositiva. No hace falta leerlo literal: es el punteo de lo que tiene que quedar dicho, en orden.

### 32. Se parte en tres, no en dos  ·  ~1,5 min

La predicción conforme necesita tres conjuntos de datos, no dos: el de entrenamiento, donde el modelo aprende; el de calibración, de donde sale la vara; y el de prueba, donde se verifica si la promesa se cumple.

Por qué hace falta el del medio. Porque la vara mide cuánto se equivoca el modelo, y si se la calculara con los datos con los que se entrenó, el modelo ya los conoce y se equivoca poco: los puntajes saldrían artificialmente bajos, la vara demasiado corta, los conjuntos demasiado chicos y la garantía no se cumpliría. La vara tiene que medirse sobre datos que el modelo no vio.

Ese es el costo estructural del método: hay que resignar una porción de los datos que podría haberse usado para entrenar.

Y sobre esa partición en tres armamos cuatro escenarios, cada uno más exigente que el anterior. Les decimos la escalera de validación, y es el esqueleto de toda esta parte.

### 33. La escalera: cuatro peldaños  ·  ~1 min

Esta es la escalera, y conviene retener los cuatro peldaños porque todas las tablas que siguen están organizadas así, de izquierda a derecha.

El primero parte las filas al azar, y contesta si el método funciona con otra fila de esta misma tabla. Es el escenario más benigno, y donde la intercambiabilidad se cumple por construcción, porque partir al azar es justamente lo que la define.

El segundo aparta compuestos enteros: todas las filas de un péptido van al mismo lado. Contesta si funciona con un péptido que el modelo nunca vio.

El tercero aparta publicaciones enteras, y contesta si funciona con un péptido de otro laboratorio, con otro medio de cultivo y otras cepas, que es la situación real.

Y el cuarto hace lo mismo pero además aparta publicaciones para calibrar. Esa diferencia parece un detalle y resultó ser el hallazgo principal del trabajo.

Sobre la escala del cómputo: los cuatro peldaños se corrieron con los dos modelos y con los tres métodos, y cada combinación se repitió con 25 particiones. Son 600 resultados, y todas las cifras que siguen son promedios sobre esas 25 particiones.

### 34. Cada peldaño hace lo que promete  ·  ~2,5 min

Esta tabla cuenta, para cada peldaño, cuántos compuestos y cuántas publicaciones quedan de los dos lados a la vez. Muestra medido que cada peldaño hace lo que dice hacer, en lugar de que lo digamos nosotros.

Primera columna: en el peldaño al azar hay 444 compuestos de los dos lados, o sea que el modelo entrena con un péptido y se lo evalúa con ese mismo péptido contra otra bacteria. Es la fuga que anticipamos en la primera parte. El segundo peldaño aparta compuestos y esa columna pasa a cero; el tercero aparta publicaciones y la de publicaciones pasa a cero también.

Ahora la última columna, que es la que cambió el trabajo: cuántas publicaciones comparten el entrenamiento y la calibración. En los tres primeros peldaños son entre 92 y 121. Nos esforzábamos en separar la prueba mientras calibrábamos con publicaciones que el modelo prácticamente conocía, y la vara sale justamente de ahí.

El cuarto peldaño lleva esa columna a cero. Lo agregamos después de una revisión interna del grupo, y fue el cambio más importante que hicimos.

### 35. Cubrir el 90% es trivial si contestás siempre “no sé”  ·  ~1,5 min

Antes de los resultados, la advertencia metodológica más importante del trabajo, porque define cómo hay que leer todas las tablas que siguen.

Medimos dos cosas, y van siempre juntas. La cobertura: la proporción de casos en que la etiqueta verdadera quedó adentro del conjunto, que es la promesa, con objetivo 0,90. Y el tamaño del conjunto, que acá se resume en la proporción de casos en que el conjunto trajo las dos etiquetas, o sea la proporción de "no sé". Ese es el precio.

Van juntas porque la cobertura sola no permite evaluar nada. Un método que conteste siempre el conjunto con las dos etiquetas tiene cobertura 100%: cumple la promesa a la perfección y no sirve para nada, porque nunca dice nada. La cobertura es fácil si a uno no le importa el precio.

Y medimos otras dos coberturas, que contestan las preguntas dos y tres de la hipótesis: la de adentro de cada clase, y la del 10% mejor ranqueado, que es lo que llamamos el decil superior.

### 36. El modelo malo también llega al 90%  ·  ~2 min

Primer resultado, y es el que confirma la teoría.

Estamos en el peldaño al azar, donde la intercambiabilidad se cumple por construcción, así que acá el método debería funcionar exactamente. Y funciona: da 0,902 con la logística y 0,903 con el bosque, contra un objetivo de 0,90. Con los dos modelos, exacto.

Las barras azules son los modelos solos, sin conforme: 0,691 la logística y 0,822 el bosque. Esos son sus porcentajes de acierto, muy por debajo del 90% que sus probabilidades sugerían, y esa distancia es la brecha de la que hablábamos.

El punto fuerte es este: el modelo malo también llega al 90%. La logística, que acierta 69 de cada 100, con conforme cubre 90 de cada 100. Y conviene subrayar qué no hicimos para conseguirlo: no mejoramos el modelo, no lo reentrenamos, no le tocamos un hiperparámetro. Las probabilidades que entran son las mismas; lo único que cambió es cómo se las convierte en una decisión.

Entonces la predicción conforme no necesita un buen modelo. Necesita un modelo honesto, y honesto acá quiere decir calibrado contra datos que no vio.

### 37. Un modelo peor paga su error en ambigüedad  ·  ~2 min

El resultado anterior, sin esta diapositiva, estaría incompleto: los dos modelos llegaron al 90%, sí, pero no al mismo precio.

Acá está la proporción de "no sé" a lo largo de los cuatro peldaños. En el peldaño al azar la logística tiene que contestar "no sé" en el 56% de los casos; el bosque, en el 20%. Mismo cumplimiento de la promesa, casi el triple de precio.

Esa es la frase que resume el resultado: un modelo peor no pierde validez, paga su error en ambigüedad. La predicción conforme no arregla al modelo malo, lo obliga a confesar que es malo, y se lo hace confesar en forma de conjuntos más grandes.

Miren además cómo crece la proporción de "no sé" al avanzar hacia la derecha, con los dos modelos. Cuanto más exigente el escenario, más ambiguo tiene que volverse el método para sostener la misma promesa, hasta el 69% de la logística en el último peldaño.

Eso, dicho en general, es la conclusión del trabajo: la garantía no es gratis, y el precio se paga en ambigüedad.

### 38. El promedio esconde a la clase minoritaria  ·  ~2,5 min

Segundo resultado, y es el que casi se nos pasa por alto.

Mirando solo la cobertura global, Mondrian parecía no aportar nada: en el peldaño al azar da 0,902 contra 0,903 del conforme común, una milésima. Parecía una complicación sin sentido y estuvimos por sacarlo del trabajo. Hasta que medimos la cobertura adentro de cada clase, que es el gráfico.

Miren el panel izquierdo, conforme con una sola vara, en el peldaño por publicación: cubre el 93% de los activos y el 71% de los inactivos. El promedio de los dos da 0,837 y parece razonable, pero adentro hay una clase a la que el método le falla por veinte puntos.

Lo que pasaba es que, con una sola vara, el método alcanza el promedio apoyándose en la clase mayoritaria: los activos son el 58% de los datos y son los casos más fáciles, el método los cubre de más y eso le compensa lo que pierde con los inactivos. En el panel derecho, Mondrian empareja: 87,2 y 83,6, y la brecha pasa de 22 puntos a menos de 4.

Y la lección excede este trabajo: una métrica agregada puede cumplirse mientras adentro hay un subgrupo al que el sistema le falla sistemáticamente. Si no se desagrega, no se ve.

### 39. La cobertura se cae de 0,903 a 0,837  ·  ~2 min

Tercer resultado, y es el central del trabajo.

Acá está la cobertura del método conforme a lo largo de los cuatro peldaños, con los dos modelos: la logística en coral, el bosque en azul, y la línea punteada es el objetivo de 0,90.

Sigan la línea del bosque. Arranca exactamente en 0,903 en el peldaño al azar, baja un poco por compuesto, a 0,884, y se cae a 0,837 cuando apartamos publicaciones enteras. La logística hace lo mismo más suave: baja hasta 0,877.

La lectura inmediata, y la que hicimos nosotros al principio, era esta: cuando el péptido viene de otro laboratorio, con otro medio de cultivo y otras cepas, la intercambiabilidad se rompe, y rota la intercambiabilidad se pierde la garantía.

Hay algo que vale la pena señalar en la forma de la caída: baja a 0,837, no a 0,50. El método se degrada de a poco, no se desarma. Es un hallazgo empírico, y es interesante porque la teoría ahí no promete nada: rota la intercambiabilidad, la cobertura podría haber dado cualquier cosa.

Pero el cuarto punto de las dos líneas, el que vuelve a subir, nos obligó a revisar la explicación.

### 40. El desvío venía de la calibración  ·  ~3 min

Esta es la diapositiva que concentra el hallazgo principal del trabajo.

Al agregar el cuarto peldaño —el que aparta publicaciones también para calibrar— la cobertura volvió de 0,837 a 0,901. Volvió entera, al valor nominal.

La tabla explica por qué, y conviene leer despacio los dos primeros renglones, que son el error medio del modelo en calibración y en prueba.

En el peldaño 3, el modelo se equivoca 0,257 en calibración y 0,387 en prueba: un 50% menos de error en calibración. La razón es la última columna de la tabla anterior: la calibración estaba armada con filas sorteadas de publicaciones que el modelo ya había visto entrenando, o sea casos fáciles. La vara se calcula sobre esos casos fáciles y da 0,618; después se aplica a la prueba, donde el modelo se equivoca mucho más, y la etiqueta verdadera queda afuera más seguido de lo que debería.

En el peldaño 4 los dos errores son 0,393 y 0,390, prácticamente iguales. Eso es calibrar bien: que el conjunto de calibración se parezca al de prueba en dificultad. La vara da 0,700 y la cobertura 0,901.

Entonces la conclusión cambia: el peldaño 3 no fallaba porque los péptidos vinieran de otro laboratorio, fallaba porque medíamos el error del modelo con los casos en los que menos se equivoca. Y el precio hay que decirlo: la proporción de "no sé" sube del 32% al 53%.

### 41. En el decil superior no está garantizada  ·  ~2,5 min

Cuarto y último resultado, y es el que tuvimos que matizar después de la revisión interna.

La pregunta era la tercera de la hipótesis: la garantía es un promedio sobre todos los candidatos, pero en el laboratorio se sintetizan los mejores. Acá comparamos, para el bosque, la cobertura sobre todos los casos contra la del 10% mejor ranqueado.

Nuestra primera redacción decía que la cobertura del decil queda por debajo del objetivo, y eso estaba sobreafirmado. Miren las barras verdes de los dos primeros escenarios: 0,967 y 0,956, por encima del 90%. En los casos fáciles el decil está mejor cubierto que el promedio, porque son los casos en los que el modelo está más seguro. Pero en los otros dos da 0,882 y 0,878, por debajo. Y la logística, que no está en este gráfico, no alcanza el objetivo en ninguno: su decil queda alrededor de 0,70.

Entonces la conclusión correcta, y nos parece mejor que la anterior, es esta: el problema no es que la cobertura del subgrupo sea baja, es que no está garantizada. Con el mismo método, en unos escenarios da 0,967 y en otros 0,878, y no hay forma de saber de antemano en cuál estamos.

Y eso es lo que predice el resultado de imposibilidad de la segunda parte: la garantía marginal no se hereda a los subgrupos.

### 42. El mismo sesgo de selección, tres veces  ·  ~2 min

Esta diapositiva le da unidad al trabajo, porque las tres cosas que encontramos son en realidad la misma: tres fugas, en tres lugares distintos, y las tres responden al mismo mecanismo.

La primera no es nuestra: viene del proyecto doctoral de donde salen los datos. Una búsqueda de hiperparámetros que, medida sin anidar, parecía ganar dos puntos de AUC; medida correctamente, no ganaba nada. Esos dos puntos eran el premio por haber elegido los hiperparámetros mirando los mismos datos con los que después se los evaluaba.

La segunda la encontró una revisión interna del grupo. Estandarizábamos los descriptores con la media y el desvío de la tabla completa, antes de partir en entrenamiento y prueba, y eso filtra información de la prueba hacia el ajuste. La corregimos y medimos cuánto cambiaba: aparece en el tercer decimal. Chico, pero real.

La tercera es la que acabamos de ver, y es la que cambió la conclusión principal.

Las tres tienen la misma forma: una parte del procedimiento mira datos que después se usan para medirlo, y el resultado mejora de mentira. Que es, en el fondo, el mismo problema que la predicción conforme resuelve en el nivel de la predicción individual.

### 43. El 97% de la variabilidad viene de cómo se parte  ·  ~2 min

Una nota metodológica que vale la pena, porque pocos trabajos la incluyen y a nosotros nos cambió una conclusión.

Cada escenario lo corrimos 25 veces, con particiones distintas. Una sola corrida no alcanza porque una partición es un sorteo: qué filas caen en entrenamiento, cuáles en calibración y cuáles en prueba cambia el resultado.

Miren los rangos de la tabla. El peldaño por publicación va de 0,769 a 0,889 según la partición; el cuarto, de 0,830 a 0,951. Y se pisan: una sola corrida del peldaño 3 puede dar 0,889 y una del 4 puede dar 0,830, y con esas dos uno habría concluido exactamente lo contrario de lo correcto. No es hipotético: la primera partición que corrimos del cuarto peldaño dio 0,830.

Medimos también de dónde viene esa variabilidad, porque hay dos fuentes de azar: cómo se parten los datos y el azar interno del bosque. Fijando la partición y variando solo la semilla del bosque, la cobertura se mueve dos puntos; variando la partición, se mueve doce. En varianza, la partición explica el 97%. Y de ahí la consecuencia práctica: si uno va a gastar cómputo, conviene gastarlo en más particiones.

### 44. Qué nos llevamos  ·  ~2 min

Cerramos con cuatro conclusiones.

La primera es que la garantía se verifica. Donde la intercambiabilidad vale, la cobertura observada fue 0,903 contra un objetivo nominal de 0,90. No es una aproximación razonable: es el valor esperado. Y vale sin suponer ninguna distribución y con la muestra que teníamos.

La segunda es la que más nos sorprendió: la predicción conforme no necesita un buen modelo. El que acierta 69 de cada 100 llega a la misma cobertura que el que acierta 82. Lo que necesita es un modelo honesto, calibrado contra datos que no vio.

La tercera es el precio, la contracara de la segunda. Cada garantía adicional cuesta conjuntos más grandes: pasar de cobertura en promedio a cobertura por clase sube la proporción de "no sé". No hay forma de obtener una garantía más fuerte sin pagarla, y el trabajo lo muestra medido en cada paso.

Y la cuarta es la lección más transferible. En tres ocasiones atribuimos a las características del problema un desvío que venía de nuestro procedimiento de evaluación. El supuesto del método es exigente, pero bastante menos exigente que la disciplina que hace falta para verificarlo sin sesgar el resultado sin darse cuenta.
