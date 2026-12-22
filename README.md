# GLM, Random Forest y predicción conforme sobre péptidos antimicrobianos

Trabajo final de **Enfoque Estadístico del Aprendizaje** (Maestría en Explotación de Datos y
Descubrimiento del Conocimiento, UBA). Es una serie de videos tutoriales más el código que
los acompaña.

Tema elegido de la lista de la cátedra: *comparación entre el enfoque GLM y la predicción
conforme*.

---

## El problema, en una frase

Un modelo te dice "este péptido mata a esta bacteria". **¿Cuánto podés confiar en eso?**

Y la pregunta importa porque sintetizar un péptido en el laboratorio lleva semanas. Una
predicción puntual no alcanza para decidir si vale la pena.

## Qué es la predicción conforme

Es un método que se aplica **arriba** de un modelo ya entrenado. No lo cambia ni lo
reemplaza: le mide cuánto se equivoca y convierte eso en un margen.

1. **Entrenás** el modelo que quieras.
2. **Calibrás**: lo hacés predecir sobre datos que no vio y anotás cuánto erró en cada caso.
3. **Aplicás**: para un caso nuevo, el modelo predice y vos le ponés el margen del paso 2.

El resultado no es una etiqueta sino un **conjunto** de etiquetas posibles:

| Conjunto | Significa |
|---|---|
| `{activo}` | el método se queda con activo |
| `{inactivo}` | se queda con inactivo |
| `{activo, inactivo}` | **no sé**: no alcanza para decidir |
| `{ }` | este caso no se parece a nada de lo que vi |

Ese "no sé" es el aporte práctico. Para quien va al laboratorio, una abstención es más útil
que un "activo" en el que no puede confiar.

La garantía se cumple **sin suponer ninguna distribución**. Lo único que pide es que los
casos nuevos sean *intercambiables* con los de calibración: que no haya forma de
distinguirlos.

### Qué quiere decir, y qué no, ese 90%

Conviene ser preciso con esto, porque la lectura intuitiva es la equivocada.

> **Dice:** de cada 100 péptidos, en unos 90 la etiqueta verdadera va a estar adentro del
> conjunto.
>
> **No dice:** que *este* péptido tenga 90% de probabilidad de ser activo. Un conjunto
> `{activo}` no viene con un 90% pegado: el 90% es una propiedad del procedimiento a lo
> largo de muchas predicciones, no de ninguna en particular.

La diferencia no es una sutileza de redacción. Un promedio del 90% es compatible con cubrir
el 97% de una clase y el 71% de la otra, o el 96% de los casos fáciles y el 70% de los que a
uno le interesan. **Las dos cosas pasan en nuestros datos**, y medirlas es buena parte de lo
que hace este trabajo.

## Qué compara el trabajo

| | De qué depende | Qué cuesta |
|---|---|---|
| **Regresión logística** sola | de que el supuesto del modelo sea cierto | nada |
| **Logística / RF + conforme** | de que valga la intercambiabilidad | hay que apartar datos para calibrar |

La regresión logística **es** el GLM del título: el modelo lineal generalizado con respuesta
binomial, el que se vio en la materia. Los dos métodos prometen 90%. El trabajo mide cuál
cumple, y a qué precio.

## La hipótesis

> La predicción conforme garantiza una tasa de error **promediada sobre todos los casos**.
> Esperamos que esa garantía se cumpla globalmente y que **no valga en el subgrupo que uno
> efectivamente mira**: los candidatos que el modelo ranquea más arriba, que son los únicos
> que a uno le interesan.

Es una hipótesis, no un anuncio. Si los datos dicen otra cosa, se reporta eso.

## Los datos

[DBAASP](https://dbaasp.org/), de acceso público. Péptidos anfifílicos: péptidos cortos con
una cola de ácido graso, una familia prometedora de antibióticos.

> Los datos provienen de DBAASP (<https://dbaasp.org>), un recurso de acceso abierto de
> péptidos antimicrobianos. Sus términos permiten acceder, descargar, copiar, usar, adaptar
> y redistribuir los datos sin restricción, a cambio de acreditar la fuente, también cuando
> se los redistribuye modificados o combinados con otros. Por eso este repositorio incluye
> `preparacion/dbaasp_v4.sqlite` y esta nota.

- Cada fila es **un péptido ensayado contra una bacteria**: 3.185 filas, 790 compuestos,
  174 publicaciones.
- Las bacterias son **nueve**, el panel contra el que se decide un candidato. Están listadas
  en [`datos/README.md`](datos/README.md), con la razón estadística del recorte.
- La respuesta es **activo / inactivo**, según si el MIC —la concentración mínima que
  inhibe el crecimiento— llega o no a 32 µg/mL.
- Los predictores son 14 propiedades fisicoquímicas: largo de la cola, carga neta,
  hidrofobicidad, peso molecular y otras.

El detalle de las columnas y de la limpieza está en [`datos/README.md`](datos/README.md).

## Cómo correrlo

```
preparacion/dbaasp_v4.sqlite     la base cruda                        8.193 filas
         ↓   python exporta_csv.py
datos/peptidos_mic.csv           la tabla limpia                      3.185 filas
         ↓   source("R/prototipo_conforme.R")
datos/resultados_R.rds           la tabla de resultados               600 filas
         ↓   source("R/cifras_del_deck.R")
datos/cifras_del_deck.json       las cifras sueltas de las diapositivas
```

**Preparar los datos** (opcional: el CSV ya está en el repo):

```bash
cd preparacion
pip install -r requirements.txt
python exporta_csv.py
```

**Correr el análisis**:

```r
install.packages("ranger")
source("R/prototipo_conforme.R")
```

Da igual desde qué carpeta: el script busca solo el CSV. Si no lo encuentra, te dice dónde
está parado y qué hacer.

**Recalcular las cifras sueltas de las diapositivas** —la tabla de errores de calibración, las
varas, el reparto de la varianza, la comparación pareada y el solape de los entrenamientos:

```r
source("R/cifras_del_deck.R")
```

Ese script no vuelve a correr el experimento ni duplica el pipeline: evalúa los mismos trozos
de `prototipo_conforme.R`, identificados por sus marcas `## ---- nombre ----`, y deja todo en
`datos/cifras_del_deck.json`. Tarda unos minutos, porque las varas y los errores exigen volver
a ajustar los bosques.

Qué hace el análisis paso por paso, en [`R/README.md`](R/README.md).

## Resultados

Objetivo 90%, promedio de 25 particiones por escalón. **Activo** e **inactivo** son la
cobertura adentro de cada clase; **no sé**, la fracción de casos donde el conjunto trae las
dos etiquetas; **decil**, la cobertura en el 10% mejor ranqueado.

| Escalón | Modelo | Método | Cob. | e.e. | Activo | Inactivo | No sé | Decil |
|---|---|---|---:|---:|---:|---:|---:|---:|
| al azar | Logística | solo el modelo | 0,691 | 0,003 | 0,809 | 0,529 | 0% | 0,733 |
| al azar | Logística | conforme | **0,902** | 0,003 | 0,968 | 0,811 | 56% | 0,733 |
| al azar | Logística | Mondrian | 0,903 | 0,003 | 0,905 | 0,900 | 61% | 0,733 |
| al azar | Random Forest | solo el modelo | 0,822 | 0,003 | 0,873 | 0,750 | 0% | 0,967 |
| al azar | Random Forest | conforme | **0,903** | 0,003 | 0,941 | 0,851 | 20% | 0,967 |
| al azar | Random Forest | Mondrian | 0,902 | 0,003 | 0,900 | 0,903 | 22% | 0,967 |
| por compuesto | Logística | conforme | 0,897 | 0,004 | 0,966 | 0,806 | 56% | 0,715 |
| por compuesto | Logística | Mondrian | 0,896 | 0,003 | 0,892 | 0,903 | 61% | 0,717 |
| por compuesto | Random Forest | conforme | 0,884 | 0,004 | 0,934 | 0,817 | 27% | 0,956 |
| por compuesto | Random Forest | Mondrian | 0,887 | 0,005 | 0,882 | 0,892 | 30% | 0,956 |
| por publicación | Logística | conforme | 0,877 | 0,005 | 0,947 | 0,778 | 55% | 0,696 |
| por publicación | Logística | Mondrian | 0,881 | 0,004 | 0,879 | 0,882 | 61% | 0,699 |
| por publicación | Random Forest | conforme | **0,837** | 0,006 | 0,928 | **0,705** | 32% | 0,882 |
| por publicación | Random Forest | Mondrian | 0,859 | 0,005 | 0,873 | 0,836 | 39% | 0,882 |
| pub., cal. aparte | Logística | conforme | **0,909** | 0,005 | 0,963 | 0,835 | 69% | 0,700 |
| pub., cal. aparte | Logística | Mondrian | 0,902 | 0,006 | 0,891 | 0,919 | 70% | 0,768 |
| pub., cal. aparte | Random Forest | conforme | **0,901** | 0,007 | 0,963 | 0,814 | 53% | 0,878 |
| pub., cal. aparte | Random Forest | Mondrian | 0,896 | 0,005 | 0,893 | 0,900 | 54% | 0,881 |

Las filas de "solo el modelo" de los dos últimos escalones se omiten acá por espacio; están en
[`notebook.html`](notebook.html), igual que los gráficos.

### 1. Conforme cumple lo que promete, y los modelos solos no

**0,902** y **0,903** contra un objetivo de 0,90. Los mismos modelos sin envoltorio dan
**0,691** y **0,822**: la logística se equivoca tres veces más de lo que declara.

Sobre el escalón al azar hay que ser preciso. La intercambiabilidad ahí vale **por
construcción**: la partición es un sorteo sobre una tabla fija, así que los puntajes de
calibración y el del caso nuevo son permutaciones de un mismo conjunto, y la garantía sale
del argumento combinatorio sin pedir nada más. Lo que importa es **sobre qué población**: es
una garantía sobre *otra fila de esta misma tabla*, que bien puede ser el mismo compuesto
medido contra otra bacteria. No es la pregunta del laboratorio, y por eso siguen los otros
escalones.

### 2. La cobertura global esconde a la clase minoritaria

Mirando solo la cobertura global, Mondrian parece no aportar nada: 0,902 contra 0,903.
Mirando adentro de cada clase, aporta justamente lo que promete.

| al azar, Random Forest | Activo | Inactivo | Global |
|---|---:|---:|---:|
| conforme | 0,941 | **0,851** | 0,903 |
| Mondrian | 0,900 | **0,903** | 0,902 |

Conforme con una sola vara llega al 90% global **sobrecubriendo la clase mayoritaria y
dejando corta a la otra**. El caso peor está en el escalón por publicación: el bosque cubre
el 92,8% de los activos y apenas el **70,5%** de los inactivos, con un global de 0,837 que no
deja ver nada de eso. Mondrian empareja las dos en 0,873 y 0,836.

### 3. El problema no era el corrimiento, era la calibración

En los primeros tres escalones la calibración se sortea por filas, así que **comparte
publicaciones con el entrenamiento**: el modelo ya vio esos compuestos, los puntajes de
calibración salen optimistas y la vara queda más corta de lo que le corresponde a un caso
nuevo. El cuarto escalón calibra con publicaciones que el modelo tampoco vio.

| Random Forest, conforme | Cobertura | No sé |
|---|---:|---:|
| por publicación, calibrando por filas | 0,837 | 32% |
| por publicación, calibrando por publicación | **0,901** | **53%** |

La garantía **se recupera entera**. Lo que parecía una falla del método frente al corrimiento
de distribución era en buena medida una falla de la calibración, y se arregla calibrando con
grupos apartados. No sale gratis: el precio es que los conjuntos casi se duplican, del 32% al
53% de casos sin decidir. Esa es la medida honesta de lo que cuesta predecir sobre otro
laboratorio.

### 4. El decil superior: la hipótesis se confirma a medias

La última columna no se mueve entre métodos en los primeros tres escalones. En el decil de
arriba las probabilidades son tan extremas que todos los conjuntos tienen una sola etiqueta,
así que conforme **no cambia ninguna decisión** justo donde uno la tomaría. (En el cuarto
escalón Mondrian sí mueve algo: 0,700 a 0,768 en la logística.)

Pero la cobertura ahí **no siempre queda por debajo del objetivo**:

| Decil superior, conforme | Logística | Random Forest |
|---|---:|---:|
| al azar | 0,733 | **0,967** |
| por compuesto | 0,715 | **0,956** |
| por publicación | 0,696 | 0,882 |
| pub., cal. aparte | 0,700 | 0,878 |

El bosque **supera** el 90% en dos de los cuatro escenarios. La hipótesis se cumple siempre
para la logística y solo bajo corrimiento para el bosque.

Eso no la debilita, la precisa. Cuando el modelo es bueno y los datos son intercambiables, el
decil de arriba es **más fácil** que el promedio: son los casos donde el modelo está seguro y
tiene razón. El punto no es que la cobertura del subgrupo sea mala, es que **no está
garantizada**: 0,967 es suerte y 0,878 es el mismo método fallando, y por construcción no hay
forma de saber de antemano en cuál de los dos casos uno está.

La razón es que un candidato del decil superior no fue muestreado al azar: fue elegido
*porque* su puntaje era extremo, y condicionar por ese evento rompe la intercambiabilidad con
la calibración. Es la **maldición del ganador**. El instrumento correcto para esa pregunta es
la *selección conforme* con control de FDR, señalada en [`docs/teoria.pdf`](docs/teoria.pdf).

## Los entregables

| Archivo | Qué es |
|---|---|
| [`notebook.html`](notebook.html) | **El informe completo.** Todo el análisis comentado paso por paso, con el código a la vista y los gráficos. Se abre en el navegador, no hace falta R. |
| [`presentacion.html`](presentacion.html) | La presentación, repartida en tres partes, una por integrante. Se pasa con las flechas. |

Los dos se generan de los `.Rmd` del mismo nombre:

```r
rmarkdown::render("notebook.Rmd")
rmarkdown::render("presentacion.Rmd")
```

El notebook **no duplica el código del análisis**: lo lee del propio
[`R/prototipo_conforme.R`](R/prototipo_conforme.R) con `knitr::read_chunk`, así hay una sola
fuente de verdad y el código igual se ve intercalado con la explicación. La presentación lee
los resultados ya calculados de `datos/resultados_R.rds`, por eso compila en segundos.

## Para entender el método

Dos documentos, según cuánto formalismo quieras:

| Documento | Para qué sirve |
|---|---|
| [`docs/explicacion.pdf`](docs/explicacion.pdf) | Las dos ideas contadas sin fórmulas, con un ejemplo numérico de diez péptidos. Cuatro páginas. Es por donde empezar. |
| [`docs/teoria.pdf`](docs/teoria.pdf) | El marco teórico: familia exponencial, enlace canónico, IRLS, el teorema de cobertura con su demostración, el resultado de imposibilidad para la cobertura condicional y el conforme Mondrian. Diez páginas, con bibliografía. |

Los dos `.tex` están al lado por si hay que corregir algo. Se recompilan con
`pdflatex <archivo>.tex`.

## Estructura

```
notebook.Rmd       el informe completo, y su HTML
presentacion.Rmd   la presentación, y su HTML
preparacion/       la base cruda y el código que la limpia (Python)
datos/             la tabla limpia, el reporte de limpieza y los resultados
R/                 el análisis (R) y el script que respalda las cifras de las diapositivas
presentacion/      el generador del .pptx (deck.js) y los guiones del orador
guion/             el guion hablado, por parte, en Markdown y Word
docs/              la explicación simple y el marco teórico (PDF + fuente LaTeX)
```

`bibliografia/` y `consigna/` existen en la copia local pero no se versionan: son materiales
de la cátedra y no nos corresponde redistribuirlos.

## Integrantes

- Nicolás Baranek
- María Mercedes Fiora
- Lucía Montero

**Contacto:** mariamercedesfiora@gmail.com

## Estado

- [x] Tema elegido y validado con mediciones preliminares
- [x] Preparación de datos reproducible de punta a punta
- [x] Prototipo en R: logística, Random Forest, conforme y Mondrian
- [x] Correr el prototipo sobre la versión binaria y actualizar los resultados
- [x] Notebook final comentado
- [x] Presentación preliminar
- [ ] Guion y grabación de los videos

## Fuentes

- Angelopoulos & Bates, *A Gentle Introduction to Conformal Prediction and Distribution-Free
  Uncertainty Quantification*, arXiv:2107.07511.
- Vovk, Gammerman & Shafer, *Algorithmic Learning in a Random World*, Springer.
- *DBAASP v3: database of antimicrobial/cytotoxic activity and structure of peptides as a
  resource for development of new therapeutics*, Nucleic Acids Research 49(D1), D288–D297,
  [doi:10.1093/nar/gkaa991](https://doi.org/10.1093/nar/gkaa991). Datos tomados de
  [DBAASP](https://dbaasp.org/) bajo sus
  [términos de uso](https://dbaasp.org/terms-and-conditions).
- Material de la cátedra de Enfoque Estadístico del Aprendizaje.
