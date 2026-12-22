# El análisis

`prototipo_conforme.R` es el código del trabajo. Compara dos modelos —regresión logística y
Random Forest— con y sin predicción conforme, y mide si la promesa del 90% se cumple.

Se corre parado en la raíz del repositorio:

```r
source("R/prototipo_conforme.R")
```

Necesita dos paquetes: `ranger` y nada más (la logística viene en R base).

```r
install.packages("ranger")
```

---

## Qué hace, paso por paso

### 1. Arma la matriz de predictores

Lee `datos/peptidos_mic.csv` y convierte la especie en variables indicadoras. Quedan 22
columnas: los 14 descriptores fisicoquímicos más 8 indicadoras, una menos que las 9 bacterias
porque la primera queda como nivel de referencia.

Los descriptores se estandarizan **adentro de cada partición**, con la media y el desvío del
entrenamiento solamente. Hacerlo antes de partir, sobre la tabla entera, filtraría los
momentos marginales de la prueba al ajuste.

Las 9 bacterias son el panel de la Tabla 1 del paper, y el recorte ya viene hecho en el CSV.
Ninguna es rara: la más chica aporta decenas de mediciones y todas tienen casos activos e
inactivos. Eso importa más de lo que parece, y la razón está en
[`docs/teoria.pdf`](../docs/teoria.pdf).

### 2. Parte los datos en tres

No en dos, en **tres**:

```
entrenamiento  →  el modelo aprende acá
calibración    →  el modelo predice acá, y se mide cuánto erró
prueba         →  acá se verifica si la promesa se cumple
```

La calibración sale del lado de entrenamiento, que es el escenario real: calibrás con lo
que tenés y predecís sobre algo que no viste. En los tres primeros escalones se sortea por
filas, que es lo que uno hace por defecto. El cuarto la arma con **publicaciones enteras**
que el modelo tampoco vio, y es el que muestra que ese sorteo por filas era justamente el
problema: la vara salía corta porque se medía sobre casos que el modelo ya conocía.

### 3. Ajusta los dos modelos

```r
glm(y01 ~ ., family = binomial)      # regresión logística
ranger(y ~ ., probability = TRUE)    # random forest
```

Esa línea del `glm` **es** el GLM del título: la regresión logística es el modelo lineal
generalizado con respuesta binomial. Devuelve P(activo) para cada péptido.

### 4. Convierte las probabilidades en decisiones, de tres maneras

Acá está el corazón del trabajo.

| Método | Qué hace | Qué promete |
|---|---|---|
| **modelo solo** | se queda con la clase más probable | nada |
| **conforme** | un umbral sacado de los errores en calibración | 90% en promedio |
| **Mondrian** | un umbral por clase | 90% dentro de cada clase |

La predicción conforme **nunca mira el péptido**. Solo mira cuánta probabilidad le negó el
modelo a la etiqueta verdadera en cada caso de calibración, ordena esos valores y se queda
con el que deja al 90% por debajo. Ese es el umbral.

El resultado no es una etiqueta sino un **conjunto**:

| Conjunto | Tamaño | Significa |
|---|---|---|
| `{activo}` | 1 | el método se queda con activo |
| `{inactivo}` | 1 | se queda con inactivo |
| `{activo, inactivo}` | 2 | **no sé**: no alcanza para decidir |
| `{ }` | 0 | este caso no se parece a nada de lo que vi |

Ese "no sé" es el aporte práctico. Para quien va al laboratorio —sintetizar un péptido son
semanas— una abstención es más útil que un "activo" en el que no puede confiar.

Ojo con leer `{activo}` como "90% de probabilidad de ser activo": no es eso. El 90% es una
propiedad del procedimiento a lo largo de muchas predicciones, no de ninguna en particular.
Un conjunto de tamaño 1 no viene con un número pegado.

### 5. Mide cuatro cosas en el conjunto de prueba

- **cobertura** — cuántas veces la verdad quedó adentro del conjunto. Es la promesa.
- **tamaño** — cuántas etiquetas trae. Se lee junto con la cobertura: cubrir el 90% es
  trivial si contestás "no sé" siempre.
- **cob_top** — la cobertura solo entre el 10% con mayor probabilidad de ser activo. Son
  los que uno mandaría a sintetizar.
- Todo se repite **25 veces** con particiones distintas, para tener error estándar.

### 6. Repite todo en cuatro escalones

Cada uno rompe un poco más el supuesto del que depende la garantía conforme — que los casos
nuevos sean **intercambiables** con los de calibración, o sea que no haya forma de
distinguirlos:

| Escalón | Qué cambia | ¿Se distinguen los nuevos? |
|---|---|---|
| **al azar** | nada: calibración y prueba del mismo montón | no |
| **por compuesto** | los péptidos de prueba no estuvieron en entrenamiento | un poco |
| **por publicación** | además vienen de otro laboratorio, con otro medio y otras cepas | sí |
| **pub., cal. aparte** | lo mismo, pero la **calibración** también sale de publicaciones no vistas | sí |

Los primeros tres sortean la calibración por filas del lado de entrenamiento, así que la
calibración **comparte publicaciones con el entrenamiento**: el modelo ya vio esos
compuestos y los puntajes salen optimistas. El cuarto escalón existe para separar cuánto de
la degradación es eso y cuánto es que los datos nuevos son distintos.

---

## Qué sale

Una tabla de 24 filas: 4 escalones × 2 modelos × 3 métodos. Y ahí está la historia del
trabajo:

1. El modelo solo no cumple ninguna promesa: acierta lo que acierta.
2. Con conforme, los dos llegan al 90% pedido, y con precisión.
3. Pero la cobertura global **puede cumplirse tapando una clase con la otra**: con una sola
   vara, el bosque cubre el 93% de los activos y el 70% de los inactivos. Por eso se miden
   `cob_activo` y `cob_inactivo`, y por eso Mondrian —que con cobertura global parece no
   aportar nada— es el que empareja las dos.
4. Al partir por publicación la cobertura se degrada, **pero buena parte de eso era la
   calibración y no el corrimiento**: calibrando con publicaciones no vistas vuelve a 0,901,
   al precio de que los conjuntos casi se duplican.
5. En `cob_top` la garantía no rige, aunque a veces se cumpla igual: va de 0,696 a 0,966
   según el modelo y el escalón. **La garantía es en promedio y sobre la población, no en el
   subgrupo que uno mira** — y uno siempre mira el mismo: el tope del ranking.

El detalle crudo de las 25 particiones queda en `datos/resultados_R.rds`.

---

## `cifras_del_deck.R`: lo que no entra en esa tabla

Algunas cifras que sostienen el argumento no son coberturas y por lo tanto no están en
`resultados_R.rds`: el error del modelo en calibración y en prueba, la vara que sale de ese
error, las varas por clase de Mondrian y el reparto de la varianza entre los dos azares
—cómo se parte la tabla y la semilla interna del bosque—. Durante un tiempo estuvieron
escritas a mano en las diapositivas. `cifras_del_deck.R` las calcula:

```r
source("R/cifras_del_deck.R")   # deja datos/cifras_del_deck.json
```

No duplica nada: lee `prototipo_conforme.R`, se queda con los trozos que necesita por sus
marcas `## ---- nombre ----` y los evalúa, de modo que `particiona()`, `cuantil()` y
`estandariza()` son literalmente el mismo código. Como las varas y los errores exigen volver
a ajustar los bosques (25 particiones × 10 bosques × 2 escalones), tarda unos minutos.

Calcula cinco cosas:

| Qué | Resultado |
|---|---|
| Error medio del modelo en calibración y en prueba | 0,257 y 0,388 en el escalón por publicación; 0,393 y 0,391 con la calibración aparte |
| La vara que sale de ese error | 0,619 y 0,701 |
| Las varas por clase de Mondrian | una por clase, con su n |
| Reparto de la varianza de la cobertura | la partición explica el 94% en el tercer escalón y el 96% en el cuarto; el bosque mueve poco más de dos puntos, la partición doce |
| Comparación pareada y solape de entrenamientos | el bosque mejora en las 25 de 25 particiones; los entrenamientos comparten el 72% de las filas |

El pareo es legítimo porque el script verifica que, para una misma semilla, el conjunto de
prueba es **idéntico** en los dos escalones: lo único que cambia es de dónde sale la
calibración. El solape está medido justamente para no atribuirle a la calibración una mejora
que podría venir del entrenamiento — y empuja en contra, porque el cuarto escalón entrena con
menos publicaciones y su error en prueba es apenas **mayor**.
