# -*- coding: utf-8 -*-
"""Pasa las categorias de los graficos de multinivel a un solo nivel.

pptxgenjs las escribe como <c:multiLvlStrRef>/<c:multiLvlStrCache>, que es
valido y PowerPoint lee sin problema. Google Slides no lo lee: descarta los
nombres y pone 1, 2, 3, 4. Como ninguno de nuestros graficos tiene categorias
de mas de un nivel, se reescribe como <c:strRef>/<c:strCache>, que leen los
dos. Se corre despues de deck.js, sobre el .pptx ya armado.

    python presentacion/categorias.py
"""

import pathlib
import re
import shutil
import sys
import zipfile

RAIZ = pathlib.Path(__file__).resolve().parent.parent
MAZO = RAIZ / "presentacion" / "presentacion.pptx"


def un_nivel(x):
    """Devuelve (xml, cuantas) ya convertido, o levanta si hay mas de un nivel."""
    n = 0
    for bloque in re.findall(r"<c:multiLvlStrCache>.*?</c:multiLvlStrCache>", x, re.S):
        if bloque.count("<c:lvl>") != 1:
            raise SystemExit("hay una categoria de mas de un nivel: no se toca")
    x, a = re.subn(r"<c:multiLvlStrRef>", "<c:strRef>", x)
    x, b = re.subn(r"</c:multiLvlStrRef>", "</c:strRef>", x)
    x, c = re.subn(r"<c:multiLvlStrCache>", "<c:strCache>", x)
    x, d = re.subn(r"</c:multiLvlStrCache>", "</c:strCache>", x)
    x = x.replace("<c:lvl>", "").replace("</c:lvl>", "")
    if not (a == b == c == d):
        raise SystemExit("las etiquetas de apertura y cierre no coinciden")
    return x, a


def main():
    if not MAZO.exists():
        raise SystemExit("no encuentro %s: corre antes deck.js" % MAZO)
    tmp = MAZO.with_suffix(".pptx.tmp")
    total = 0
    with zipfile.ZipFile(MAZO) as zin, \
         zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as zout:
        for it in zin.infolist():
            datos = zin.read(it.filename)
            if re.fullmatch(r"ppt/charts/chart\d+\.xml", it.filename):
                x, n = un_nivel(datos.decode("utf-8"))
                if n:
                    datos = x.encode("utf-8")
                    total += n
            zout.writestr(it, datos)
    shutil.move(str(tmp), str(MAZO))
    print("categorias pasadas a un nivel:", total)
    if total == 0:
        print("  (nada que convertir)", file=sys.stderr)


if __name__ == "__main__":
    main()
