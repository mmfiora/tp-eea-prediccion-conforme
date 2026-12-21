# ¿Se cumple la garantía?

*13 diapositivas · 2727 palabras · unos 21 minutos hablados a 130 palabras por minuto.*

Esto es lo que se dice encima de cada diapositiva. No hace falta leerlo literal: es el punteo de lo que tiene que quedar dicho, en orden.

### 32. Se parte en tres, no en dos  ·  ~1,5 min

La predicción conforme requiere tres conjuntos de datos, no dos: el de entrenamiento, donde el modelo aprende; el de calibración, del cual se obtiene la vara; y el de prueba, donde se verifica si la promesa se cumple.

El motivo por el cual se necesita el conjunto intermedio es el siguiente. La vara mide cuánto se equivoca el modelo, y si se la calculara con los mismos datos con los que fue entrenado, el modelo ya los conoce y se equivoca poco: los puntajes resultarían artificialmente bajos, la vara demasiado corta, los conjuntos demasiado pequeños y la garantía no se cumpliría. La vara debe medirse sobre datos que el modelo no observó.

Ese es el costo estructural del método: es necesario resignar una porción de los datos que podría haberse empleado para entrenar.

Y sobre esa partición en tres construimos cuatro escenarios, cada uno más exigente que el anterior. Los denominamos la escalera de validación, y constituyen el esqueleto de toda esta parte.

### 33. La escalera: cuatro peldaños  ·  ~1,5 min

Esta es la escalera, y conviene retener los cuatro peldaños porque todas las tablas que siguen están organizadas de este modo, de izquierda a derecha.

El primero parte las filas al azar, y responde si el método funciona con otra fila de esta misma tabla. Es el escenario más benigno, y aquel en que la intercambiabilidad se cumple por construcción, dado que partir al azar es precisamente lo que la define.

El segundo aparta compuestos enteros: todas las filas de un péptido quedan del mismo lado. Responde si funciona con un péptido que el modelo nunca observó.

El tercero aparta publicaciones enteras, y responde si funciona con un péptido proveniente de otro laboratorio, con otro medio de cultivo y otras cepas, que es la situación real de aplicación.

Y el cuarto hace lo mismo, pero además aparta publicaciones para calibrar. Esa diferencia parece un detalle y resultó ser el hallazgo principal del trabajo.

Respecto de la escala del cómputo: los cuatro peldaños se corrieron con los dos modelos y con los tres métodos, y cada combinación se repitió con 25 particiones. Son 600 resultados, y todas las cifras que siguen son promedios sobre esas 25 particiones.

### 34. Cada peldaño hace lo que promete  ·  ~1,5 min

Esta tabla contabiliza, para cada peldaño, cuántos compuestos y cuántas publicaciones quedan de ambos lados simultáneamente. Muestra medido que cada peldaño hace efectivamente lo que declara, en lugar de que lo afirmemos nosotros.

Primera columna: en el peldaño al azar hay 444 compuestos de ambos lados, es decir que el modelo entrena con un péptido y luego se lo evalúa con ese mismo péptido contra otra bacteria. Es la fuga anticipada en la primera parte. El segundo peldaño aparta compuestos y esa columna pasa a cero; el tercero aparta publicaciones y la columna de publicaciones pasa a cero también.

Corresponde ahora atender a la última columna, que es la que modificó el trabajo: cuántas publicaciones comparten el entrenamiento y la calibración. En los tres primeros peldaños son entre 92 y 121. Nos esforzábamos en separar la prueba mientras calibrábamos con publicaciones que el modelo prácticamente conocía, y la vara proviene precisamente de allí.

El cuarto peldaño lleva esa columna a cero. Lo incorporamos después de una revisión interna del grupo, y fue el cambio más importante que realizamos.

### 35. Cubrir el 90% es trivial si se responde siempre “no sé”  ·  ~1,5 min

Antes de los resultados, la advertencia metodológica más importante del trabajo, porque define cómo deben leerse todas las tablas que siguen.

Medimos dos cantidades, y van siempre juntas. La cobertura: la proporción de casos en que la etiqueta verdadera quedó dentro del conjunto, que es la promesa, con objetivo 0,90. Y el tamaño del conjunto, que aquí se resume en la proporción de casos en que el conjunto contuvo las dos etiquetas, es decir la proporción de "no sé". Ese es el precio.

Van juntas porque la cobertura por sí sola no permite evaluar nada. Un método que responda siempre el conjunto con las dos etiquetas alcanza cobertura 100%: cumple la promesa a la perfección y carece por completo de utilidad, porque nunca se pronuncia. La cobertura resulta fácil de alcanzar si el precio es indiferente.

Y medimos otras dos coberturas, que responden las preguntas dos y tres de la hipótesis: la de dentro de cada clase, y la del 10% mejor ranqueado, que es lo que denominamos el decil superior.

### 36. El modelo malo también llega al 90%  ·  ~1,5 min

Primer resultado, y es el que confirma la teoría.

Estamos en el peldaño al azar, donde la intercambiabilidad se cumple por construcción, de modo que aquí el método debería funcionar con exactitud. Y así ocurre: la cobertura resulta 0,902 con la logística y 0,903 con el Random Forest, frente a un objetivo de 0,90. Con ambos modelos, exacto.

Las barras azules corresponden a los modelos por sí solos, sin conforme: 0,691 la logística y 0,822 el Random Forest. Esos son sus porcentajes de acierto, muy por debajo del 90% que sus probabilidades sugerían, y esa distancia es la brecha mencionada antes.

El punto central es el siguiente: el modelo de menor desempeño también alcanza el 90%. La logística, que acierta 69 de cada 100, con conforme cubre 90 de cada 100. Y conviene subrayar qué no fue necesario hacer para conseguirlo: no mejoramos el modelo, no lo reentrenamos, no modificamos ningún hiperparámetro. Las probabilidades que ingresan son exactamente las mismas; lo único que cambió es cómo se las convierte en una decisión.

En consecuencia, la predicción conforme no requiere un buen modelo. Requiere un modelo honesto, y honesto significa aquí calibrado contra datos que no observó.

### 37. Un modelo peor paga su error en ambigüedad  ·  ~1,5 min

El resultado anterior, sin esta diapositiva, quedaría incompleto: ambos modelos alcanzaron el 90%, pero no al mismo precio.

Aquí está la proporción de "no sé" a lo largo de los cuatro peldaños. En el peldaño al azar la logística debe responder "no sé" en el 56% de los casos; el Random Forest, en el 20%. Igual cumplimiento de la promesa, casi el triple de precio.

Esa es la formulación que resume el resultado: un modelo de menor desempeño no pierde validez, paga su error en ambigüedad. La predicción conforme no corrige al modelo deficiente, lo obliga a explicitar esa deficiencia, y se la hace explicitar en forma de conjuntos más amplios.

Obsérvese además cómo crece la proporción de "no sé" al avanzar hacia la derecha, con ambos modelos. Cuanto más exigente el escenario, más ambiguo debe volverse el método para sostener la misma promesa, hasta el 69% de la logística en el último peldaño.

Eso, enunciado en general, es la conclusión del trabajo: la garantía no es gratuita, y su precio se paga en ambigüedad.

### 38. El promedio esconde a la clase minoritaria  ·  ~1,5 min

Segundo resultado, y es el que estuvo a punto de pasar inadvertido.

Atendiendo únicamente a la cobertura global, Mondrian parecía no aportar nada: en el peldaño al azar resulta 0,902 frente a 0,903 del conforme común. Estuvimos a punto de retirarlo del trabajo, hasta que medimos la cobertura dentro de cada clase, que es lo que muestra el gráfico.

Obsérvese el panel izquierdo, conforme con una sola vara, en el peldaño por publicación: cubre el 93% de los activos y el 71% de los inactivos. El promedio da 0,837 y parece razonable, pero dentro hay una clase a la que el método le falla por veinte puntos.

Lo que ocurría es que, con una sola vara, el método alcanza el promedio apoyándose en la clase mayoritaria: los activos son el 58% de los datos y son los casos más fáciles, el método los cubre en exceso y eso compensa lo que pierde con los inactivos. En el panel derecho Mondrian empareja: 87,2 y 83,6, y la brecha entre clases pasa de 22 puntos a menos de 4.

Y la lección excede este trabajo: una métrica agregada puede cumplirse mientras dentro hay un subgrupo al que el sistema le falla de manera sistemática. Si no se desagrega, no se detecta.

### 39. La cobertura se cae de 0,903 a 0,837  ·  ~1,5 min

Tercer resultado, y es el central del trabajo.

Aquí está la cobertura del método conforme a lo largo de los cuatro peldaños, con ambos modelos: la logística en coral, el Random Forest en azul, y la línea punteada es el objetivo de 0,90.

Siguiendo la línea del Random Forest: parte exactamente en 0,903 en el peldaño al azar, desciende levemente por compuesto, a 0,884, y cae a 0,837 al apartar publicaciones enteras. La logística hace lo propio de manera más suave: desciende hasta 0,877.

La lectura inmediata, y la que realizamos nosotros en un primer momento, era la siguiente: cuando el péptido proviene de otro laboratorio, con otro medio de cultivo y otras cepas, la intercambiabilidad se rompe, y rota la intercambiabilidad se pierde la garantía.

Corresponde señalar algo sobre la forma de la caída: desciende a 0,837, no a 0,50. El método se degrada de manera gradual, no abrupta. Es un hallazgo empírico, y resulta relevante porque la teoría allí no promete nada: rota la intercambiabilidad, la cobertura podría haber tomado cualquier valor.

Pero el cuarto punto de ambas líneas, el que vuelve a ascender, nos obligó a revisar la explicación.

### 40. El desvío venía de la calibración  ·  ~2,5 min

Esta es la diapositiva que concentra el hallazgo principal del trabajo.

Al incorporar el cuarto peldaño —el que aparta publicaciones también para calibrar— la cobertura observada retornó de 0,837 a 0,901. Conviene ser preciso con qué significa eso: lo que se recupera es la cobertura empírica, no la garantía formal. Las publicaciones de calibración siguen siendo distintas de las de prueba, de modo que la intercambiabilidad no queda restituida; lo que mostramos es que el desvío desaparece en la medición.

La tabla explica el motivo. Los dos primeros renglones son el error medio del modelo en calibración y en prueba.

En el peldaño 3 el modelo se equivoca 0,257 en calibración y 0,387 en prueba: un 50% menos de error en calibración. La razón es la última columna de la tabla anterior: la calibración se componía de filas sorteadas de publicaciones que el modelo ya había visto al entrenar, es decir, casos fáciles para él. La vara se calcula sobre esos casos y resulta 0,618; aplicada a la prueba, donde el modelo se equivoca mucho más, la etiqueta verdadera queda fuera con más frecuencia de la que corresponde.

En el peldaño 4 ambos errores son 0,393 y 0,390, prácticamente iguales. Eso es calibrar bien: que la calibración represente a la prueba en dificultad. La vara resulta 0,700 y la cobertura 0,901.

Corresponde una salvedad: entre un peldaño y el otro no cambia solo la calibración, también cambia el entrenamiento, porque las publicaciones apartadas salen del conjunto con que se ajusta el modelo; comparten el 72% de las filas. Pero el confundidor empuja en contra de la mejora, no a favor: el peldaño 4 entrena con menos publicaciones y su error en prueba es apenas mayor, 0,390 contra 0,387. La ganancia de cobertura no puede atribuirse a un modelo mejor, porque el modelo quedó levemente peor.

La conclusión, entonces: el peldaño 3 no fallaba porque los péptidos provinieran de otro laboratorio, fallaba porque medíamos el error del modelo con los casos en los que menos se equivoca. Y el precio corresponde señalarlo: la proporción de "no sé" asciende del 32% al 53%.

### 41. En el decil superior no está garantizada  ·  ~2 min

Cuarto y último resultado, y es el que debimos matizar después de la revisión interna.

La pregunta era la tercera de la hipótesis: la garantía es un promedio sobre todos los candidatos, pero en el laboratorio se sintetizan los mejores. Comparamos, para el Random Forest, la cobertura sobre todos los casos frente a la del 10% mejor ranqueado.

Nuestra primera redacción afirmaba que la cobertura del decil queda por debajo del objetivo, y eso estaba sobreafirmado. Obsérvense las barras verdes de los dos primeros escenarios: 0,967 y 0,956, por encima del 90%. En los casos fáciles el decil superior está mejor cubierto que el promedio. Pero en los otros dos resulta 0,882 y 0,878, por debajo. Y la logística, que no figura en este gráfico, no alcanza el objetivo en ninguno de los cuatro: su decil se ubica alrededor de 0,70.

Hay un dato que lo explica. En el decil superior la cobertura con conforme coincide exactamente con la del modelo solo, en los ocho casos que medimos. Es decir que ahí el conjunto nunca contiene las dos etiquetas: el "no sé", que es lo que compra la cobertura en el resto, no se emite. La cobertura del decil es, lisa y llanamente, la exactitud del modelo sobre los casos en los que está más seguro.

La conclusión correcta es entonces la siguiente: el problema no es que la cobertura del subgrupo sea baja, es que no está garantizada, y encima es ahí donde el método no agrega nada. Y eso es lo que predice el resultado de imposibilidad de la segunda parte: la garantía marginal no se hereda a los subgrupos.

### 42. El mismo sesgo de selección, tres veces  ·  ~1,5 min

Esta diapositiva le da unidad al trabajo, porque los tres hallazgos son en realidad el mismo: tres fugas, en tres lugares distintos del procedimiento, y las tres con el mismo mecanismo.

La primera ya la mencionamos y no es nuestra: la búsqueda de hiperparámetros del proyecto doctoral del que surgen los datos, que medida sin anidar aparentaba dos puntos de AUC y medida correctamente no aportaba nada.

La segunda la detectó una revisión interna del grupo. Estandarizábamos los descriptores con la media y el desvío de la tabla completa, antes de partir en entrenamiento y prueba, lo que filtra información del conjunto de prueba hacia el ajuste. La corregimos y medimos el efecto: aparece en el tercer decimal. Pequeño, pero real.

La tercera es la que acabamos de ver, y es la que modificó la conclusión principal.

Las tres tienen la misma forma: una parte del procedimiento observa datos que luego se emplean para evaluarlo, y el resultado mejora de manera artificial. Que es, en definitiva, el mismo problema que la predicción conforme resuelve en el nivel de la predicción individual.

### 43. El 97% de la variabilidad viene de cómo se parte  ·  ~2 min

Una nota metodológica que vale la pena, porque pocos trabajos la incluyen y a nosotros nos modificó una conclusión.

Cada escenario se corrió 25 veces, con particiones distintas. Una sola corrida no alcanza: una partición es un sorteo, y qué filas quedan en entrenamiento, cuáles en calibración y cuáles en prueba modifica el resultado.

Obsérvense los rangos de la tabla. El peldaño por publicación va de 0,769 a 0,889; el cuarto, de 0,830 a 0,951. Se superponen, de modo que quien corra una sola vez puede obtener 0,889 en el peldaño 3 y 0,830 en el cuarto, y concluir exactamente lo contrario de lo correcto. Y no es hipotético: la primera partición que corrimos del cuarto peldaño dio 0,830.

Ahora bien, esos rangos comparan corridas sueltas. Comparadas de a pares —la misma partición en un peldaño y en el otro— el resultado es mucho más firme: el bosque mejora en las 25 particiones, sin una sola excepción, con una mejora mínima de 0,014 y media de 0,064. La comparación pareada es legítima porque para una misma semilla el conjunto de prueba es idéntico en ambos peldaños; lo único que cambia es de dónde sale la calibración.

Medimos también de dónde proviene la variabilidad, porque hay dos fuentes de azar: cómo se parten los datos y el azar interno del bosque. Fijando la partición y variando solo la semilla del bosque, la cobertura se desplaza dos puntos; variando la partición, doce. La partición explica el 97% de la varianza. De allí la consecuencia práctica: conviene invertir el cómputo en más particiones.

### 44. Qué nos llevamos  ·  ~1,5 min

Cerramos con cuatro conclusiones.

La primera es que la garantía se verifica. Donde la intercambiabilidad vale, la cobertura observada fue 0,903 frente a un objetivo nominal de 0,90. No es una aproximación razonable: es el valor esperado, sin suponer ninguna distribución y con la muestra disponible.

La segunda es la que más nos sorprendió: la predicción conforme no requiere un buen modelo. El que acierta 69 de cada 100 alcanza la misma cobertura que el que acierta 82. Lo que requiere es un modelo honesto, calibrado contra datos que no observó.

La tercera es el precio, la contracara de la segunda. Cada garantía adicional cuesta conjuntos más amplios: pasar de cobertura en promedio a cobertura por clase incrementa la proporción de "no sé". No existe forma de obtener una garantía más fuerte sin pagarla.

Y la cuarta es la lección más transferible. En tres ocasiones atribuimos a las características del problema un desvío que provenía de nuestro procedimiento de evaluación. El supuesto del método es exigente, pero bastante menos exigente que la disciplina necesaria para verificarlo sin sesgar el resultado de manera inadvertida.
