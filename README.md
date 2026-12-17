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

- Cada fila es **un péptido ensayado contra una bacteria**: 4.888 filas, 876 compuestos,
  202 publicaciones.
- La respuesta es **activo / inactivo**, según si el MIC —la concentración mínima que
  inhibe el crecimiento— llega o no a 32 µg/mL.
- Los predictores son 14 propiedades fisicoquímicas: largo de la cola, carga neta,
  hidrofobicidad, peso molecular y otras.

El detalle de las columnas y de la limpieza está en [`datos/README.md`](datos/README.md).

## Cómo correrlo

```
preparacion/dbaasp_v4.sqlite     la base cruda                        8.193 filas
         ↓   python exporta_csv.py
datos/peptidos_mic.csv           la tabla limpia                      4.888 filas
         ↓   source("R/prototipo_conforme.R")
la tabla de resultados
```

**Preparar los datos** (opcional: el CSV ya está en el repo):

```bash
cd preparacion
pip install -r requirements.txt
python exporta_csv.py
```

**Correr el análisis**, parado en la raíz del repositorio:

```r
install.packages("ranger")
source("R/prototipo_conforme.R")
```

Qué hace el análisis paso por paso, en [`R/README.md`](R/README.md).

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
preparacion/   la base cruda y el código que la limpia (Python)
datos/         la tabla limpia y el reporte de la limpieza
R/             el análisis (R)
docs/          la explicación simple y el marco teórico (PDF + fuente LaTeX)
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
- [ ] Correr el prototipo sobre la versión binaria y actualizar los resultados
- [ ] Notebook final comentado
- [ ] Guion y grabación de los videos

## Fuentes

- Angelopoulos & Bates, *A Gentle Introduction to Conformal Prediction and Distribution-Free
  Uncertainty Quantification*, arXiv:2107.07511.
- Vovk, Gammerman & Shafer, *Algorithmic Learning in a Random World*, Springer.
- [DBAASP](https://dbaasp.org/).
- Material de la cátedra de Enfoque Estadístico del Aprendizaje.
