# -*- coding: utf-8 -*-
"""Saca el guion de las notas del orador y lo escribe en guion/.

Las notas del .pptx son la fuente: se escriben desde guiones.json al armar el
mazo, asi que leerlas de vuelta garantiza que el guion y las diapositivas no se
separen. Ademas del guion entero salen dos cortes: uno por parte, que es como
esta organizado el contenido, y otro por voz, que es como se reparte entre los
tres para grabar.

    python presentacion/guion.py
"""

import pathlib
import re

from pptx import Presentation

RAIZ = pathlib.Path(__file__).resolve().parent.parent
MAZO = RAIZ / "presentacion" / "presentacion.pptx"
SALIDA = RAIZ / "guion"
PALABRAS_POR_MINUTO = 130

# El reparto para grabar: tres bloques de duracion pareja. El corte no es
# arbitrario -- cae donde el relato cambia de registro. El primero deja
# planteado el problema y los dos modelos; el segundo explica el metodo y como
# se arma el experimento, y termina con la escalera de cuatro peldanos ya
# enunciada; el tercero es entero resultados, desde el primer peldano hasta las
# conclusiones. Son rangos de diapositiva, inclusive.
VOCES = [
    {"nombre": "El problema y los dos modelos",      "desde": 1,  "hasta": 15},
    {"nombre": "La prediccion conforme y el ensayo", "desde": 16, "hasta": 29},
    {"nombre": "Los resultados",                     "desde": 30, "hasta": 41},
]


def titulo(d):
    """El titulo de la diapositiva.

    En los separadores el numero de parte ("01") ocupa el marcador que
    python-pptx devuelve como titulo, asi que un texto que es solo digitos no
    cuenta.
    """
    candidatos = []
    if d.shapes.title is not None:
        candidatos.append(d.shapes.title.text)
    candidatos += [f.text_frame.text for f in d.shapes if f.has_text_frame]
    for t in candidatos:
        t = t.strip().replace("\n", " ")
        if t and not re.fullmatch(r"\d{1,2}", t):
            return t
    return "(sin título)"


def notas(d):
    if not d.has_notes_slide:
        return "", ""
    t = d.notes_slide.notes_text_frame.text.strip()
    # la primera linea puede ser la duracion estimada: "~1,5 min"
    m = re.match(r"^(~[^\n]*min)\s*\n+(.*)$", t, re.S)
    return (m.group(1), m.group(2).strip()) if m else ("", t)


def bloques():
    """Las diapositivas agrupadas por parte, segun los separadores."""
    pres = Presentation(MAZO)
    partes, actual = [], {"nombre": "Apertura", "diapos": []}
    for i, d in enumerate(pres.slides, start=1):
        cual = d.slide_layout.name
        if cual == "SECCION":
            partes.append(actual)
            actual = {"nombre": titulo(d), "diapos": []}
            continue
        # la portada y el cierre no son contenido, pero se hablan igual, asi
        # que entran al guion como cualquier otra: las que no tienen notas se
        # descartan mas abajo.
        tiempo, texto = notas(d)
        if texto:
            actual["diapos"].append({"n": i, "titulo": titulo(d),
                                     "tiempo": tiempo, "texto": texto})
    partes.append(actual)
    return [p for p in partes if p["diapos"]]


def por_voz(partes):
    """Los mismos bloques, recortados a los rangos de VOCES."""
    salida = []
    for v in VOCES:
        trozos = []
        for p in partes:
            diapos = [d for d in p["diapos"] if v["desde"] <= d["n"] <= v["hasta"]]
            if diapos:
                trozos.append({"nombre": p["nombre"], "diapos": diapos})
        salida.append((v, trozos))
    return salida


def escribe(ruta, encabezado, partes):
    pal = sum(len(d["texto"].split()) for p in partes for d in p["diapos"])
    lin = [f"# {encabezado}", ""]
    lin.append(f"*{sum(len(p['diapos']) for p in partes)} diapositivas · "
               f"{pal} palabras · unos {round(pal / PALABRAS_POR_MINUTO)} minutos "
               f"hablados a {PALABRAS_POR_MINUTO} palabras por minuto.*")
    lin.append("")
    lin.append("Esto es lo que se dice encima de cada diapositiva. "
               "No hace falta leerlo literal: es el punteo de lo que tiene que "
               "quedar dicho, en orden.")
    lin.append("")
    for p in partes:
        if len(partes) > 1:
            pp = sum(len(d["texto"].split()) for d in p["diapos"])
            lin += ["---", "",
                    f"## {p['nombre']}",
                    "",
                    f"*Diapositivas {p['diapos'][0]['n']} a {p['diapos'][-1]['n']} · "
                    f"unos {round(pp / PALABRAS_POR_MINUTO)} minutos.*", ""]
        for d in p["diapos"]:
            reloj = f"  ·  {d['tiempo']}" if d["tiempo"] else ""
            lin += [f"### {d['n']}. {d['titulo']}{reloj}", "", d["texto"], ""]
    ruta.write_text("\n".join(lin), encoding="utf-8")
    return pal


def main():
    SALIDA.mkdir(exist_ok=True)
    partes = bloques()
    total = escribe(SALIDA / "guion-completo.md",
                    "Guion completo", partes)
    print(f"guion-completo.md   {total} palabras")
    for i, p in enumerate(partes, start=1):
        nombre = re.sub(r"[^a-z0-9]+", "-",
                        p["nombre"].lower()
                        .translate(str.maketrans("áéíóúñ", "aeioun"))).strip("-")
        pal = escribe(SALIDA / f"{i}-{nombre}.md", p["nombre"], [p])
        print(f"{i}-{nombre}.md{' ' * max(1, 18 - len(nombre))}{pal} palabras "
              f"(~{round(pal / PALABRAS_POR_MINUTO)} min)")

    print("\nel reparto para grabar:")
    for i, (v, trozos) in enumerate(por_voz(partes), start=1):
        pal = escribe(SALIDA / f"voz-{i}.md",
                      f"Voz {i} · {v['nombre']}", trozos)
        print(f"  voz-{i}.md  diapositivas {v['desde']:>2}-{v['hasta']:<2} "
              f"{pal:5d} palabras  ~{pal / PALABRAS_POR_MINUTO:.1f} min a 130 "
              f"· {pal / 140:.1f} a 140")


if __name__ == "__main__":
    main()
