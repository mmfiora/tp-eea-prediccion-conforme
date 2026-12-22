# Voz 1 · El problema y los dos modelos

*14 diapositivas · 2188 palabras · unos 17 minutos hablados a 130 palabras por minuto.*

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

El tema que elegimos de la lista de la cátedra es la comparación entre el enfoque GLM y la predicción conforme. Y hay que precisar a qué nivel se establece, porque no comparamos dos modelos sino dos marcos: ambos responden de dónde proviene la incertidumbre, y lo hacen de maneras opuestas.

El GLM entrega mucho: errores estándar, intervalos de confianza y test sobre cada coeficiente. Pero todo eso vale bajo una condición, que el modelo esté bien especificado, es decir que la familia y el enlace sean los que generaron los datos. Si no se cumple, los intervalos y los test dejan de ser lo que declaran ser. Supuestos fuertes, conclusiones fuertes.

La predicción conforme procede a la inversa: exige un único supuesto, la intercambiabilidad, y no requiere que el modelo esté bien especificado. A cambio entrega una sola cosa, la frecuencia con la que acierta, pero la entrega con la muestra disponible y sin suponer ninguna distribución. Supuestos débiles, conclusiones débiles.

Por eso no compiten: el GLM responde qué propiedades fisicoquímicas gobiernan la actividad; la predicción conforme, cuánta confianza merece un candidato puntual.

### 4. La hipótesis, en tres preguntas  ·  ~2 min

Arriba está enunciada la hipótesis del trabajo, que no es nuestra: es la promesa que formula el método.

La predicción conforme, en lugar de devolver una etiqueta, devuelve un conjunto de etiquetas posibles. Siendo dos, activo e inactivo, el conjunto puede contener una sola, las dos o ninguna. Y la promesa es que la etiqueta verdadera cae dentro el 90% de las veces. Ese 90% no es un valor que hayamos encontrado: es un nivel que se fija de antemano. A la proporción de veces en que cae dentro la llamamos cobertura, y es lo que medimos en todo el trabajo.

Esa frase afirma menos de lo que parece, y por eso la desagregamos en tres preguntas, que son las tres partes de los resultados.

La primera es la directa: si al aplicar el procedimiento sobre muchos casos nuevos la etiqueta verdadera cae dentro en el 90% de ellos.

La segunda surge de que se trata de un promedio: un 90% global puede obtenerse cubriendo el 97% de una clase y el 80% de la otra, así que preguntamos si se cumple también dentro de cada clase.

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

Y es exactamente lo que pondrá en duda el supuesto de la predicción conforme. Dos números para retener: 3.185 filas, 790 compuestos.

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

De allí se obtiene también que el enlace canónico es el logit, que es el que utilizamos, y de sus tres consecuencias nos interesa una: la log-verosimilitud es cóncava. Si es cóncava, todo máximo local es global, así que si el máximo existe, el algoritmo lo encuentra. Ese "si existe" será importante dos diapositivas más adelante.

### 11. Se estima con IRLS  ·  ~0,5 min

Aquí no existe una fórmula cerrada que despeje beta, porque las ecuaciones de verosimilitud son no lineales. Es necesario iterar.

El algoritmo se denomina mínimos cuadrados ponderados iterados, y procede de la siguiente manera: cada paso resuelve una regresión lineal ponderada común, con pesos recalculados a partir de la estimación anterior, hasta que los coeficientes dejan de modificarse. Con enlace canónico coincide con el scoring de Fisher.

En nuestros datos converge en cuatro iteraciones.

### 12. Qué aporta el GLM y un bosque no  ·  ~1,5 min

Aquí está lo que aporta el GLM y que un modelo de caja negra no puede aportar.

En primer lugar, cada coeficiente admite interpretación: el coeficiente no es el odds ratio, lo es su exponencial: e elevado a beta es el factor por el que se multiplica la chance de que el péptido sea activo cuando ese descriptor aumenta una unidad y los demás se mantienen fijos. Para un proyecto que busca entender qué propiedades gobiernan la actividad, eso no es accesorio: es el objetivo.

En segundo lugar, de la teoría asintótica general de la familia se obtiene que el estimador es asintóticamente normal, y de ahí salen los errores estándar, los intervalos de confianza, los test de Wald y la devianza.

Para comparar utilizamos un Random Forest, que es el segundo modelo del trabajo y que presentamos unas diapositivas más adelante. Predice mejor, acierta el 82% frente al 69% de la logística, y sin embargo no puede decir nada de lo anterior: no tiene coeficientes que interpretar ni distribución asintótica de la cual obtener un intervalo. Esa es la diferencia entre un modelo estadístico y un predictor.

### 13. Cuando el máximo no existe: separación  ·  ~2 min

Esta es la parte del trabajo que más nos enseñó.

Señalamos que la log-verosimilitud es cóncava, y eso garantiza que todo máximo local sea global. Que además sea único pide algo más: concavidad estricta, que acá vale mientras la matriz de diseño tenga rango completo. El problema está en ese "si existe".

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

El motivo de usar dos: a la predicción conforme le da igual cuál se le dé: admite cualquier puntaje y la garantía se sostiene igual. Esa es precisamente la propiedad que queremos poner a prueba, y la única manera de hacerlo es proveerle un modelo de buen desempeño y uno de desempeño menor, y verificar si con ambos cumple.

Y respecto de los hiperparámetros, que no ajustamos: medida con validación anidada, la búsqueda desplaza el AUC en dos milésimas; medida sin anidar, aparentaba dos puntos de ganancia. Esa diferencia es el primero de los tres sesgos de selección de la tercera parte.
