# Los datos

`peptidos_mic.csv` — 3.185 filas, 18 columnas. Es la tabla con la que trabaja todo el
análisis.

## De dónde sale

```
preparacion/dbaasp_v4.sqlite     la base cruda, bajada de DBAASP      8.193 filas
         ↓
preparacion/exporta_csv.py       limpia, calcula descriptores y
                                 recorta al panel de 9 bacterias
         ↓
datos/peptidos_mic.csv           la tabla lista para el análisis      3.185 filas
         ↓
R/prototipo_conforme.R           el análisis
```

**No hay un paso de limpieza aparte.** `exporta_csv.py` hace todo en una sola corrida:

```bash
cd preparacion
python exporta_csv.py
```

y escribe las dos cosas que hay en esta carpeta: el CSV limpio y el reporte de la limpieza.
Si lo corrés de nuevo, obtenés exactamente el mismo archivo.

Mientras corre va informando cada paso:

```
1. base leida ....................  8193 filas
2. limpieza ......................  4888 filas
3. descriptores calculados .......   102 columnas
4. etiqueta binaria ..............  4888 filas
5. panel de 9 bacterias ..........  3185 filas
```

## El panel de nueve bacterias

El CSV no trae todas las bacterias de la base, sino las **nueve** contra las que se decide un
candidato, que son las de la Tabla 1 del manuscrito:

| Bacteria | Filas | Activo |
|---|---:|---:|
| *Staphylococcus aureus* | 688 | 68,2% |
| *Escherichia coli* | 656 | 55,9% |
| *Pseudomonas aeruginosa* | 553 | 54,2% |
| *Klebsiella pneumoniae* | 345 | 35,7% |
| *Acinetobacter baumannii* | 272 | 46,0% |
| *Staphylococcus epidermidis* | 235 | 69,4% |
| *Bacillus subtilis* | 183 | 63,9% |
| *Enterococcus faecalis* | 139 | 62,6% |
| *Enterococcus faecium* | 114 | 79,8% |

La base cruda tiene 151 especies, pero la cola es larguísima: 46 aparecen una sola vez. El
recorte sale del mismo criterio que usan los scripts de análisis del paper, y tiene una
consecuencia estadística que vale la pena: con las 151 especies como factor, 93 niveles
tienen una sola clase observada y hacen que la regresión logística **no tenga estimador de
máxima verosimilitud**. Con nueve, el problema desaparece. Está explicado en
[`docs/teoria.pdf`](../docs/teoria.pdf).

Lo que **no** se filtra es el largo del péptido. El paper además se queda con los de cuatro
aminoácidos o menos, porque son los que sintetiza; acá entran todos, lo que triplica las
publicaciones disponibles (174 contra 55) y permite medir la escalera de validación, que es
el objeto de este trabajo.

## Qué es cada fila

Un **péptido ensayado contra una bacteria**. El mismo péptido aparece varias veces, una por
cada bacteria contra la que se lo probó.

Los péptidos son *anfífilos peptídicos*: péptidos cortos con una cola de ácido graso
pegada. Esa cola es la que les permite meterse en la membrana bacteriana, y por eso su
largo es uno de los descriptores que más pesa.

## Las columnas

**14 descriptores fisicoquímicos**, todos propiedades del péptido:

| Columna | Qué mide |
|---|---|
| `molecular_weight` | peso molecular |
| `long_tail_numeric` | largo de la cola de ácido graso (C12, C16...) |
| `positive_charge_calculated` | carga positiva a pH 7,4 |
| `calculated_logp` | hidrofobicidad |
| `calculated_logd` | hidrofobicidad corregida por el estado de ionización |
| `hydrophobic_moment` | qué tan separadas están las caras polar y apolar |
| `boman_index` | afinidad por proteínas |
| `aliphatic_index` | proporción de cadenas laterales alifáticas |
| `aromaticity` | proporción de residuos aromáticos |
| `fraction_anionic`, `fraction_cationic`, `fraction_polar_uncharged`, `fraction_gly` | composición de aminoácidos |
| `c_term_amidated` | si el extremo C está amidado |

**Tres identificadores**, que no entran al modelo pero son los que permiten partir bien los
datos:

| Columna | Para qué sirve |
|---|---|
| `especie` | la bacteria del ensayo; entra al modelo como factor |
| `compuesto` | identidad del péptido, para que un mismo compuesto no quede de los dos lados de la partición |
| `publicacion` | el trabajo del que sale la medición, para la partición más exigente |

**La respuesta:**

| Columna | Valores |
|---|---|
| `actividad` | `activo` (2.836) / `inactivo` (2.052) |

## Cómo se define activo

El ensayo mide el **MIC**: la concentración mínima del péptido que impide que la bacteria
crezca. Cuanto más bajo, más potente.

```
MIC <= 32 µg/mL  ->  activo
MIC >  32 µg/mL  ->  inactivo
```

Ese corte de 32 es el que se usa en el campo para separar un compuesto con interés
terapéutico de uno que no lo tiene.

### Las mediciones censuradas

El MIC se mide probando concentraciones cada vez más bajas: 128, 64, 32, 16, 8... Pero a
veces la bacteria crece **en todas**, incluso la más alta ensayada. Ahí no se sabe cuánto
vale el MIC, solo que es mayor que ese máximo: se anota ">128".

Son **una de cada cuatro mediciones**. Con la etiqueta binaria se usan sin problema: ">128"
quiere decir inactivo, sin ninguna ambigüedad. Las pocas en las que el corte cae por debajo
de 32 —cosas como ">31,2", donde el MIC podría ser 31,5 o 500— no se pueden decidir y se
descartan en la limpieza.

## La limpieza

La tabla no es una descarga cruda: pasó por un pipeline de limpieza completo, que corre
adentro de `exporta_csv.py`. El código está en `preparacion/src/data/cleaner.py`.

`reporte_limpieza.csv` —que escribe el mismo script— tiene el detalle paso por paso:

| Paso | Antes | Saca | Después |
|---|---|---|---|
| Filtrar mediciones indeterminadas | 8.193 | 370 | 7.823 |
| Quitar duplicados compuesto-especie | 7.823 | 2.199 | 5.624 |
| Reconstruir estructuras y descartar las que no se pueden | 5.624 | 655 | 4.969 |
| Validar SMILES | 4.969 | 0 | 4.969 |
| Imputar peso molecular faltante (mediana) | 4.969 | 0 | 4.969 |
| Quitar valores extremos (IQR) | 4.969 | 81 | **4.888** |

Vale la pena mirar dos de esos pasos:

**Los duplicados, que son el 28%.** Un mismo péptido puede estar medido varias veces contra
la misma bacteria, en cepas o laboratorios distintos, y a veces esas mediciones se
contradicen. La regla que se aplica es de dos niveles: dentro de una cepa, si dos
mediciones se contradicen gana la conservadora (inactivo); y el péptido cuenta como activo
contra la especie si inhibió a alguna de sus cepas, que es lo que significa "activo contra
*E. coli*" en la literatura.

**Las estructuras reconstruidas.** El peso molecular y los descriptores no se toman como
vienen: se recalculan sobre la estructura química real de cada compuesto. Los 655 que se
caen son los que tienen algún residuo o extremo sin estructura tabulada.

## Qué hay en `preparacion/`

```
dbaasp_v4.sqlite     la base cruda (3,9 MB)
exporta_csv.py       el script que produce el CSV
config/              las reglas, en archivos YAML
src/                 el código de limpieza y de cálculo de descriptores
```

### Los archivos `.yaml`

YAML es un formato de texto plano para guardar configuración. Se lee como `clave: valor`,
una por línea, con la jerarquía marcada por la indentación. No es código: son los números y
las decisiones que el script va a usar, puestos aparte para poder cambiarlos sin tocar el
programa.

Hay dos, y se combinan: lo que está en el segundo pisa lo que está en el primero.

**`config.yaml`** — las reglas generales:

```yaml
analysis:
  ph: 7.4              # el pH al que se calculan carga y LogD
  random_seed: 42
cleaning:
  iqr_factor: 1.5      # cuán agresivo es el filtro de valores extremos
```

**`config.local.yaml`** — dónde está la base y qué descriptores se usan:

```yaml
database:
  path: "dbaasp_v4.sqlite"
features:
  base:                # los 14 descriptores que entran al modelo
    - molecular_weight
    - long_tail_numeric
    ...
```

Están separados porque el segundo originalmente guarda rutas que cambian de computadora en
computadora. Acá la ruta es relativa, así que funciona en cualquier máquina sin tocarlo.

## Fuente

[DBAASP](https://dbaasp.org/) — Database of Antimicrobial Activity and Structure of
Peptides. Base de acceso público. Pide ser citada; la cita sugerida está en su sitio.
