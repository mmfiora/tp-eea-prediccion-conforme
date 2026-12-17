# Los datos

`peptidos_mic.csv` está en esta carpeta en la copia local, pero **no se versiona todavía**
(ver más abajo). El script de R lo lee de acá: `datos/peptidos_mic.csv`.

## Qué es

4.851 filas, 18 columnas, 2 MB. Cada fila es un péptido ensayado contra una bacteria:

| Columna | Qué es |
|---|---|
| 14 descriptores fisicoquímicos | peso molecular, largo de la cola, carga, LogP, LogD, momento hidrofóbico, etc. |
| `especie` | la bacteria del ensayo |
| `compuesto` | identidad del péptido (para partir sin que un mismo compuesto quede de los dos lados) |
| `publicacion` | el trabajo del que sale la medición |
| `mic_cat` | la respuesta: `A_le8`, `B_8a32` o `C_gt32` µg/mL |

Se deriva de [DBAASP](https://dbaasp.org/), aplicando limpieza y cálculo de descriptores.

## Por qué no está en el repositorio

**1. No se pudo verificar que DBAASP permita redistribuirlos.** Sus términos y condiciones
tienen una sección titulada *"Non-Distribution of Data"*, pero el PDF que la contiene
(`https://dbaasp.org/docs/DBAASP_Terms_And_Conditions.pdf`) se sirve **vacío**, con 0 bytes,
así que no hay forma de leer qué dice. Hasta resolverlo, no publicamos la tabla.

**2. Falta la confirmación de la dirección del doctorado**, porque el pipeline de limpieza y
descriptores es parte de un trabajo sin publicar.

Ninguna de las dos cosas impide usar los datos para el trabajo. Impiden **publicarlos**.

Para publicarlo alcanza con borrar su línea del `.gitignore`. Es una decisión de una línea,
pero conviene tomarla a propósito y no por descuido.

## Cómo conseguirlos

**Dentro del grupo:** por la carpeta de Google Drive del trabajo. Es la misma vía que pide
la cátedra para entregar los videos.

**Desde cero:** `exporta_csv.py` genera este CSV, pero necesita el pipeline de limpieza y
descriptores del proyecto de doctorado, que no está acá. Se incluye para documentar de
dónde sale cada columna.

Los registros originales se descargan de [DBAASP](https://dbaasp.org/). La categoría
ordinal sale del MIC así:

```
MIC <= 8          -> A_le8
8 < MIC <= 32     -> B_8a32
MIC > 32          -> C_gt32
```

Las mediciones censuradas (las que solo dicen "MIC > X") entran en `C_gt32` cuando X ≥ 32,
que es la mayoría. Las que tienen un corte por debajo de 32 se descartan: con ">31,2" no se
puede saber de qué lado cae.

## Pendientes

- [ ] Escribirle a DBAASP para preguntar si podemos publicar una tabla derivada, y con qué
      atribución. Es un correo.
- [ ] Mientras tanto, generar un **conjunto simulado** con la misma estructura, para que
      cualquiera pueda correr el notebook de punta a punta sin los datos reales. La cátedra
      pide que el material sea reproducible por cualquier persona interesada.

## Cita

Si los datos se usan en algo publicable, DBAASP pide ser citada. La cita sugerida está en
su sitio, en la sección *Please cite*.
