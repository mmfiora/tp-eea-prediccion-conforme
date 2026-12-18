# ¿Cuánto vale una garantía? GLM y predicción conforme sobre péptidos antimicrobianos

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
| `{activo}` | activo, con 90% de confianza |
| `{inactivo}` | inactivo, con 90% de confianza |
| `{activo, inactivo}` | **no sé**: no alcanza para decidir |
| `{ }` | este caso no se parece a nada de lo que vi |

Ese "no sé" es el aporte práctico. Para quien va al laboratorio, una abstención es más útil
que un "activo" en el que no puede confiar.

La promesa es que la etiqueta verdadera está adentro del conjunto el 90% de las veces, y se
cumple **sin suponer ninguna distribución**. Lo único que pide es que los casos nuevos sean
*intercambiables* con los de calibración: que no haya forma de distinguirlos.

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
la tabla de resultados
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

Qué hace el análisis paso por paso, en [`R/README.md`](R/README.md).

## Resultados

Objetivo 90%, promedio de 25 particiones por peldaño. "No sé" es la fracción de casos donde
el conjunto trae las dos etiquetas.

| Peldaño | Modelo | Método | Cobertura | "No sé" | Decil superior |
|---|---|---|---:|---:|---:|
| al azar | Logística | solo el modelo | 0,691 | 0% | 0,733 |
| al azar | Logística | conforme | **0,902** | 55,5% | 0,733 |
| al azar | Logística | Mondrian | 0,903 | 61,1% | 0,733 |
| al azar | Random Forest | solo el modelo | 0,821 | 0% | 0,966 |
| al azar | Random Forest | conforme | **0,904** | 20,1% | 0,966 |
| al azar | Random Forest | Mondrian | 0,901 | 22,3% | 0,966 |
| por compuesto | Logística | conforme | 0,897 | 56,5% | 0,715 |
| por compuesto | Random Forest | conforme | 0,885 | 27,3% | 0,951 |
| por publicación | Logística | conforme | 0,877 | 54,7% | 0,696 |
| por publicación | Random Forest | conforme | **0,838** | 31,7% | 0,883 |
| por publicación | Random Forest | Mondrian | 0,859 | 38,8% | 0,883 |

Los errores estándar van de 0,003 a 0,007. La tabla completa, con las 18 filas y los dos
métodos restantes en cada peldaño, la imprime el script.

### 1. Conforme cumple lo que promete, y los modelos solos no

En el peldaño al azar, que es donde vale la intercambiabilidad, la cobertura da **0,902 y
0,904** contra un objetivo de 0,90. Los mismos modelos sin envoltorio dan **0,691 y 0,821**:
la logística se equivoca tres veces más de lo que declara. No es un ajuste fino, es la
diferencia entre una garantía y una esperanza.

### 2. La validez es gratis, la eficiencia no

Los dos modelos llegan a 0,90. La logística lo paga con **55% de "no sé"**; el Random Forest,
con **20%**. Misma garantía, casi el triple de ambigüedad. Un modelo peor no pierde validez:
paga su error en conjuntos más grandes. Es exactamente la separación que predice la teoría,
medida.

### 3. La escalera degrada la cobertura

Random Forest con conforme: **0,904** al azar → **0,885** por compuesto → **0,838** por
publicación. Esa última está **nueve errores estándar por debajo** del objetivo. No es ruido
de partición: es la intercambiabilidad rompiéndose cuando el péptido viene de un laboratorio
que el modelo no vio.

### 4. En la punta del ranking, conforme no aporta nada

La última columna es idéntica para los tres métodos del mismo modelo. No es un error: en el
decil superior las probabilidades son tan extremas que **todos los conjuntos tienen una sola
etiqueta**, así que conforme no cambia ninguna decisión. Y ahí la cobertura queda **por
debajo del objetivo**: 0,883 para el Random Forest por publicación, y entre 0,696 y 0,733
para la logística en los tres peldaños.

**La hipótesis se confirma.** La garantía se cumple globalmente y no se cumple en el subgrupo
que uno efectivamente mira. El instrumento correcto para esa pregunta es la *selección
conforme* con control de FDR, que queda señalada en [`docs/teoria.pdf`](docs/teoria.pdf) como
lo que haría falta.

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
R/                 el análisis (R)
docs/              la explicación simple y el marco teórico (PDF + fuente LaTeX)
```

`bibliografia/` y `consigna/` existen en la copia local pero no se versionan: son materiales
de la cátedra y no nos corresponde redistribuirlos.

## Integrantes

- *(nombre)*
- *(nombre)*
- *(nombre)*

**Contacto:** *(correo del grupo)*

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
- [DBAASP](https://dbaasp.org/).
- Material de la cátedra de Enfoque Estadístico del Aprendizaje.
