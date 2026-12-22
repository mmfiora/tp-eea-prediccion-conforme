# Cómo se arma la presentación

Esto se graba en video, así que cada diapositiva tiene que entenderse de un vistazo
mientras alguien habla encima. En pantalla va la afirmación (en el título) y **una**
evidencia: una tabla, un gráfico, una fórmula o unas pocas tarjetas. La explicación
va hablada, en las notas del orador. Nada de código en las diapositivas.

El `.pptx` no se escribe a mano ni sale de pandoc: lo genera `deck.js` con
[pptxgenjs](https://gitbrent.github.io/PptxGenJS/), lo que da control completo sobre
cada forma, y toma los números del experimento en vivo desde `datos/resumen.json`.

## Piezas

| Archivo | Qué es |
|---|---|
| `base.js` | Tema, layouts y las piezas de diseño que se repiten (tarjetas, fichas, cifras, fórmulas, bloques de código, tablas, ejes de gráficos). |
| `deck.js` | Las 41 diapositivas, una por bloque, en orden. |
| `guiones.json` | Los guiones del orador. Nacieron extraídos de `presentacion_pptx.Rmd`, pero hoy son la fuente: ese `.Rmd` quedó congelado con cifras de una corrida anterior y no construye nada. Se cargan por título, normalizando comillas y acentos. |
| `guion.py` | Saca el guion de las notas del mazo y escribe `guion/`: el guion entero, uno por parte y uno por voz. El reparto entre los tres está en `VOCES`. |
| `hoja.py` | Escribe `guion/diapositivas.xlsx`, la planilla con la que se coordina el grupo: el guion diapositiva por diapositiva, el resumen de tiempos y una hoja por voz. |
| `categorias.py` | Pasa las categorías de los gráficos de multinivel a un solo nivel. pptxgenjs las escribe como `multiLvlStrCache`, que PowerPoint lee y Google Slides no: sin esto, los ejes de los seis gráficos muestran 1, 2, 3, 4 en lugar de los nombres. Se corre después de `deck.js`. |
| `formulas.py` | Tipografía las fórmulas con LaTeX y las deja en `img/`. Solo hace falta correrlo si cambia alguna fórmula. |
| `img/*.png` | Las fórmulas tipografiadas con LaTeX (fondo transparente, 400 dpi) y la figura del péptido. |
| `img/dims.json` | El tamaño natural de cada fórmula, para escalarlas sin deformarlas. |

## Rehacerla

```sh
# los numeros, desde el .rds del experimento
Rscript R/exporta_resumen.R                      # escribe datos/resumen.json

# las formulas, solo si cambio alguna
python presentacion/formulas.py                  # escribe presentacion/img/*.png

cd presentacion
npm install pptxgenjs
NODE_PATH="$PWD/node_modules" node deck.js       # escribe presentacion.pptx
python presentacion/categorias.py                # deja los graficos legibles en Google
cd ..

# el guion y la planilla salen de las notas del mazo recien armado
python presentacion/guion.py                     # escribe guion/*.md
python presentacion/hoja.py                      # escribe guion/diapositivas.xlsx
for f in guion/*.md; do pandoc "$f" -o "${f%.md}.docx"; done
```

Ese orden importa: `guion.py` y `hoja.py` leen las notas del `.pptx`, no el JSON, así
que hay que rearmar el mazo antes. Es a propósito: si el guion saliera del JSON podría
quedar diciendo algo que la diapositiva ya no muestra.

El PDF se exporta desde PowerPoint (archivo → exportar), que es lo que garantiza que
se vea igual que al presentar.

## El texto se mide antes de dibujarlo

Un desborde no se nota hasta que mirás la diapositiva ya exportada, y para entonces
ya la mandaste. Así que `base.js` estima el alto que necesita cada texto
(`altoTexto`) y el armado avisa, con número de diapositiva, cada caja donde no entra.
Tres piezas se calculan solas en vez de fijarse a mano:

- **`panel`** saca su alto del contenido. Con el alto fijo, el último renglón caía
  *fuera* de la tarjeta oscura: celeste sobre blanco, ilegible.
- **`bloque`** baja un punto el cuerpo antes de desbordar, con piso en 14 pt. Por
  debajo de eso no se lee en video, así que ahí avisa y hay que acortar el texto.
- **`remate`** se apoya en dónde terminó lo último que se dibujó, no en una
  coordenada fija, porque el alto de lo de arriba depende de cuánto ocupe su texto.

Si el armado imprime avisos, se acorta el texto. No se agrandan las cajas: en una
presentación para video, que el texto no entre es la señal de que sobra texto.

## Contraste

El blanco sobre el ámbar da 2,15:1 y el dígito no se lee. Sobre los colores claros
de la paleta el texto va en tinta; `ficha` lo resuelve sola.

## Tres trampas que ya nos costaron caro

1. **Una altura negativa no la detecta ningún validador.** Si una caja de texto queda
   con `h` negativa, el XML sale con un `cy` negativo, el esquema lo acepta y
   PowerPoint se niega a abrir el archivo con un escueto «no se pudo abrir». Por eso
   `base.js` envuelve cada diapositiva y revienta, con nombre y número de forma, ante
   cualquier `w` o `h` menor o igual a cero.
2. **En un gráfico de líneas, `outEnd` no es una posición válida de etiqueta.** En los
   gráficos combinados (barras + línea de objetivo) la serie de línea tiene que llevar
   su propio `dataLabelPosition`, o hereda el de las barras y rompe el archivo.
3. **El separador decimal de los códigos de formato de OOXML es siempre el punto.** La
   coma significa miles: `0,000` no muestra «0,903», muestra «0,001». Se escribe
   `0.000` y PowerPoint lo muestra con coma o con punto según el idioma.

Una cuarta, menor: dentro de `defineSlideMaster`, el texto de un objeto tiene que ser
una cadena sola. Si le pasás un arreglo de *runs*, se escribe `[object Object]`.
