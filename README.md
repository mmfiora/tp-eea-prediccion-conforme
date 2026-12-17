# ¿Cuánto vale una garantía? GLM y predicción conforme sobre péptidos antimicrobianos

Trabajo final de **Enfoque Estadístico del Aprendizaje** (Maestría en Explotación de
Datos y Descubrimiento del Conocimiento, UBA). Es una serie de videos tutoriales más
el código que los acompaña.

Tema elegido de la lista de la cátedra: *comparación entre el enfoque GLM y la
predicción conforme*.

---

## El problema, en una frase

Un modelo te dice "este péptido mata a esta bacteria". **¿Cuánto podés confiar en eso?**

Y la pregunta importa porque sintetizar un péptido en el laboratorio lleva semanas. Una
predicción puntual no alcanza para decidir si vale la pena.

## Qué es la predicción conforme

Es un método que se aplica **arriba** de un modelo ya entrenado. No lo cambia ni lo
reemplaza: le mide cuánto se equivoca y convierte eso en un margen.

La receta tiene tres pasos:

1. **Entrenás** el modelo que quieras (acá usamos un Random Forest y un GLM ordinal).
2. **Calibrás**: lo hacés predecir sobre datos que no vio, y anotás cuánto erró en cada
   caso.
3. **Aplicás**: para un caso nuevo, el modelo predice y vos le ponés el margen que salió
   del paso 2.

El resultado no es una etiqueta sino un **conjunto** de etiquetas posibles. Si el modelo
está seguro, el conjunto tiene una sola: `{activo}`. Si no, trae varias: `{activo,
inactivo}`, que se lee *"no me alcanza para decidir"*. Esa abstención es el aporte
práctico: para quien va al laboratorio, "no sé" es más útil que un "activo" en el que no
puede confiar.

La promesa es que la etiqueta verdadera está adentro del conjunto el 90% de las veces, y
se cumple **sin suponer ninguna distribución**. Lo único que pide es que los casos nuevos
sean *intercambiables* con los de calibración: que no haya forma de distinguirlos.

## Qué compara el trabajo

| | De qué depende | Qué cuesta |
|---|---|---|
| **GLM** solo | de que el supuesto distribucional sea cierto | nada: el intervalo sale del propio modelo |
| **GLM / RF + conforme** | de que valga la intercambiabilidad | hay que apartar datos para calibrar |

Los dos prometen 90%. El trabajo mide cuál cumple, y a qué precio.

## La hipótesis

> La predicción conforme garantiza una tasa de error **promediada sobre todos los casos**.
> Esperamos que esa garantía se cumpla globalmente y que **no valga en el subgrupo que uno
> efectivamente mira**: los candidatos que el modelo ranquea más arriba, que son los únicos
> que a uno le interesan.

Es una hipótesis, no un anuncio. Si los datos dicen otra cosa, se reporta eso.

## Los datos

[DBAASP](https://dbaasp.org/) (Database of Antimicrobial Activity and Structure of
Peptides), de acceso público. Péptidos anfifílicos: péptidos cortos con una cola de ácido
graso, una familia prometedora de antibióticos.

- Cada fila es **un péptido ensayado contra una bacteria**.
- La respuesta es el **MIC**: la concentración mínima que inhibe el crecimiento.
- Los predictores son propiedades fisicoquímicas: largo de la cola, carga neta,
  hidrofobicidad, peso molecular y algunas más.

Dos particularidades que condicionan todo el diseño:

**El MIC no es continuo.** Se mide por diluciones al medio, así que los valores caen en una
grilla: 2, 4, 8, 16, 32, 64. "MIC = 16" en realidad significa "entre 8 y 16". Por eso la
respuesta se modela como **ordinal en tres categorías** (≤ 8, 8–32, > 32 µg/mL) y no como
un número continuo.

**Una de cada cuatro mediciones está censurada.** Cuando la bacteria crece a todas las
concentraciones ensayadas, solo se sabe que el MIC es mayor que el máximo probado: ">128".
Con las tres categorías esas filas se usan igual, porque ">128" cae en la tercera sin
ambigüedad. Si modeláramos el MIC como continuo habría que tirarlas, y son justo las más
inactivas.

## Resultados preliminares

Objetivo de cobertura 90%, promedio de 25 particiones. *Tamaño* es cuántas categorías trae
el conjunto: 1 es una respuesta limpia, 3 es "no sé nada".

| Modelo | Método | Cobertura | Tamaño |
|---|---|---|---|
| GLM ordinal | solo | 0,994 | 2,91 |
| GLM ordinal | + conforme | 0,903 | 2,37 |
| Random Forest | solo | 0,956 | 2,28 |
| **Random Forest** | **+ conforme** | **0,899** | **1,86** |

El GLM solo cubre el 99%... devolviendo casi siempre las tres categorías. No se equivoca
porque no se compromete. Con conforme, los dos bajan al 90% pedido, y el Random Forest lo
logra con conjuntos la mitad de grandes.

**Pero la garantía no vale donde uno mira.** En el decil superior del ranking —los
candidatos que uno sintetizaría— la cobertura cae a 0,846 para el Random Forest y a 0,687
para el GLM, aun partiendo los datos al azar. Esa brecha entre cobertura *marginal* y
*condicional* es el resultado central del trabajo.

> Estos números son preliminares y van a cambiar.

## Estructura del repositorio

```
R/          código en R
datos/      los datos (no versionados: ver datos/README.md)
```

`bibliografia/` y `consigna/` existen en la copia local pero no se versionan: son
materiales de la cátedra y no nos corresponde redistribuirlos.

## Cómo correrlo

Hace falta R 4.x y estos paquetes:

```r
install.packages(c("MASS", "ranger", "ggplot2", "dplyr", "rmarkdown", "knitr"))
```

Después:

```r
source("R/prototipo_conforme.R")
```

El script espera el CSV de datos en la ruta que indica su cabecera. Ver `datos/README.md`.

## Integrantes

- *(nombre)*
- *(nombre)*
- *(nombre)*

**Contacto:** *(correo del grupo)*

## Estado

- [x] Tema elegido y validado con mediciones preliminares
- [x] Prototipo en R: GLM ordinal, Random Forest y conforme por división
- [ ] Confirmar con la dirección del doctorado el alcance de lo que se publica
- [ ] Notebook final comentado
- [ ] Variante Mondrian (calibración por clase)
- [ ] Guion y grabación de los videos

## Fuentes

- Angelopoulos & Bates, *A Gentle Introduction to Conformal Prediction and Distribution-Free
  Uncertainty Quantification*, arXiv:2107.07511.
- Vovk, Gammerman & Shafer, *Algorithmic Learning in a Random World*, Springer.
- [DBAASP](https://dbaasp.org/).
- Material de la cátedra de Enfoque Estadístico del Aprendizaje.
