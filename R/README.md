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

Lee `datos/peptidos_mic.csv`, estandariza los 14 descriptores fisicoquímicos y convierte la
especie en variables indicadoras. Quedan 22 columnas: los 14 descriptores más 8 indicadoras,
una menos que las 9 bacterias porque la primera queda como nivel de referencia.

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

La calibración sale siempre del lado de entrenamiento. Es el escenario real: calibrás con
lo que tenés y predecís sobre algo que no viste.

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
| `{activo}` | 1 | activo, con 90% de confianza |
| `{inactivo}` | 1 | inactivo, con 90% de confianza |
| `{activo, inactivo}` | 2 | **no sé**: no alcanza para decidir |
| `{ }` | 0 | este caso no se parece a nada de lo que vi |

Ese "no sé" es el aporte práctico. Para quien va al laboratorio —sintetizar un péptido son
semanas— una abstención es más útil que un "activo" en el que no puede confiar.

### 5. Mide cuatro cosas en el conjunto de prueba

- **cobertura** — cuántas veces la verdad quedó adentro del conjunto. Es la promesa.
- **tamaño** — cuántas etiquetas trae. Se lee junto con la cobertura: cubrir el 90% es
  trivial si contestás "no sé" siempre.
- **cob_top** — la cobertura solo entre el 10% con mayor probabilidad de ser activo. Son
  los que uno mandaría a sintetizar.
- Todo se repite **25 veces** con particiones distintas, para tener error estándar.

### 6. Repite todo en tres peldaños

Cada uno rompe un poco más el supuesto del que depende la garantía conforme — que los casos
nuevos sean **intercambiables** con los de calibración, o sea que no haya forma de
distinguirlos:

| Peldaño | Qué cambia | ¿Se distinguen los nuevos? |
|---|---|---|
| **al azar** | nada: calibración y prueba del mismo montón | no |
| **por compuesto** | los péptidos de prueba no estuvieron en entrenamiento | un poco |
| **por publicación** | además vienen de otro laboratorio, con otro medio y otras cepas | sí |

---

## Qué sale

Una tabla de 18 filas: 3 peldaños × 2 modelos × 3 métodos. Y ahí está la historia del
trabajo:

1. El modelo solo no cumple ninguna promesa: acierta lo que acierta.
2. Con conforme, los dos llegan al 90% pedido.
3. Pero en `cob_top` ninguno llega. **La garantía es en promedio, no en el subgrupo que uno
   mira** — y uno siempre mira el mismo: el tope del ranking.
4. Mondrian recupera parte de esa cobertura, a cambio de respuestas más vagas.
5. Al partir por publicación, se degrada igual: ahí se rompió el supuesto, no la
   calibración.

El detalle crudo de las 25 particiones queda en `datos/resultados_R.rds`.
