# -*- coding: utf-8 -*-
"""Arma guion/diapositivas.xlsx: el guion entero, diapositiva por diapositiva.

Es la planilla con la que se coordina el grupo. Sale de las mismas notas del
.pptx que guion.py, asi que no puede desincronizarse del mazo. Trae cinco hojas:

  Diapositivas  las 41, con su guion, su parte y a que voz le toca
  Resumen       palabras y minutos por parte y por voz, contra el tope de 50
  Voz 1 / 2 / 3 lo de cada uno por separado, para leer mientras se graba

Las palabras no van escritas sino calculadas con una formula, de modo que si
alguien edita el guion en la propia planilla los minutos se actualizan solos.

    python presentacion/hoja.py
"""

import json
import pathlib
import re

from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter
from pptx import Presentation

RAIZ = pathlib.Path(__file__).resolve().parent.parent
MAZO = RAIZ / "presentacion" / "presentacion.pptx"
GUIONES = RAIZ / "presentacion" / "guiones.json"
SALIDA = RAIZ / "guion" / "diapositivas.xlsx"
WPM = 130

G = json.load(open(GUIONES, encoding="utf-8"))
TIEMPO = {k: v.get("tiempo", "") for k, v in G.items()}

def titulo(d):
    # en los separadores el numero de parte ("01") ocupa el marcador de titulo
    cand = []
    if d.shapes.title is not None:
        cand.append(d.shapes.title.text)
    cand += [f.text_frame.text for f in d.shapes if f.has_text_frame]
    for t in cand:
        t = " ".join(t.split())
        if t and not re.fullmatch(r"\d{1,2}", t):
            return t
    return "(sin titulo)"

def notas(d):
    if not d.has_notes_slide:
        return ""
    t = d.notes_slide.notes_text_frame.text.strip()
    m = re.match(r"^(~[^\n]*min)\s*\n+(.*)$", t, re.S)
    return (m.group(2) if m else t).strip()

pres = Presentation(MAZO)
filas, parte = [], "Apertura"
for i, d in enumerate(pres.slides, start=1):
    cual = d.slide_layout.name
    t = titulo(d)
    if cual == "SECCION":
        parte = t
        filas.append({"n": i, "parte": parte, "tipo": "separador", "titulo": t,
                      "guion": "", "etiq": ""})
        continue
    tipo = {"PORTADA": "portada", "CIERRE": "cierre"}.get(cual, "contenido")
    filas.append({"n": i, "parte": parte, "tipo": tipo, "titulo": t,
                  "guion": notas(d), "etiq": TIEMPO.get(t, "")})

# el reparto para grabar, los mismos rangos que presentacion/guion.py
VOCES = [
    (1,  1, 15, "El problema y los dos modelos"),
    (2, 16, 29, "La predicción conforme y el ensayo"),
    (3, 30, 41, "Los resultados"),
]
def voz(n):
    for i, a, b, nom in VOCES:
        if a <= n <= b:
            return f"Voz {i}", nom
    return "", ""

wb = Workbook()
ws = wb.active
ws.title = "Diapositivas"

CAB = ["Nº", "Parte", "Tipo", "Título", "Guion hablado", "Palabras",
       "Min (130 p/m)", "Etiqueta vieja", "Quién lo dice", "Bloque", "Comentarios"]
ws.append(CAB)

azul = PatternFill("solid", fgColor="1F3864")
blanco = Font(color="FFFFFF", bold=True, size=11)
borde = Border(bottom=Side(style="thin", color="BFBFBF"))
for c in ws[1]:
    c.fill, c.font = azul, blanco
    c.alignment = Alignment(vertical="center", wrap_text=True)
ws.row_dimensions[1].height = 30

gris = PatternFill("solid", fgColor="EDEDED")
for f in filas:
    r = ws.max_row + 1
    quien, bloque = voz(f["n"])
    ws.append([f["n"], f["parte"], f["tipo"], f["titulo"], f["guion"], None, None,
               f["etiq"], quien, bloque, None])
    # palabras: se recalcula si editan el guion en la propia hoja
    # los saltos de linea tambien separan palabras: hay que cambiarlos por espacio
    lim = f'TRIM(SUBSTITUTE(E{r},CHAR(10)," "))'
    ws.cell(r, 6).value = (f'=IF(LEN({lim})=0,0,'
                           f'LEN({lim})-LEN(SUBSTITUTE({lim}," ",""))+1)')
    ws.cell(r, 7).value = f"=ROUND(F{r}/{WPM},1)"
    if f["tipo"] != "contenido":
        for c in ws[r]:
            c.fill = gris
    for c in ws[r]:
        c.border = borde
        c.alignment = Alignment(vertical="top", wrap_text=(c.column == 5))

tot = ws.max_row + 1
ws.cell(tot, 4).value = "TOTAL"
ws.cell(tot, 4).font = Font(bold=True)
ws.cell(tot, 6).value = f"=SUM(F2:F{tot-1})"
ws.cell(tot, 7).value = f"=ROUND(F{tot}/{WPM},1)"
for col in (6, 7):
    ws.cell(tot, col).font = Font(bold=True)

anchos = {1: 5, 2: 26, 3: 12, 4: 46, 5: 95, 6: 10, 7: 13, 8: 13, 9: 15, 10: 13, 11: 30}
for k, v in anchos.items():
    ws.column_dimensions[get_column_letter(k)].width = v
ws.freeze_panes = "E2"
ws.auto_filter.ref = f"A1:K{tot-1}"

# ---------------------------------------------------------------- resumen
rs = wb.create_sheet("Resumen")
rs.append(["Parte", "Palabras", "Min a 130", "Min a 145"])
for c in rs[1]:
    c.fill, c.font = azul, blanco
partes = []
for f in filas:
    if f["parte"] not in partes:
        partes.append(f["parte"])
for p in partes:
    r = rs.max_row + 1
    rs.append([p, None, None, None])
    rs.cell(r, 2).value = f"=SUMIF(Diapositivas!B:B,A{r},Diapositivas!F:F)"
    rs.cell(r, 3).value = f"=ROUND(B{r}/130,1)"
    rs.cell(r, 4).value = f"=ROUND(B{r}/145,1)"
r = rs.max_row + 1
rs.append(["TOTAL", f"=SUM(B2:B{r-1})", f"=ROUND(B{r}/130,1)", f"=ROUND(B{r}/145,1)"])
for c in rs[r]:
    c.font = Font(bold=True)
rs.append([])

# el reparto para grabar: tres bloques parejos, cortados por rango de diapositiva
rs.append(["EL REPARTO PARA GRABAR", "Palabras", "Min a 130", "Min a 145"])
for c in rs[rs.max_row]:
    c.fill, c.font = azul, blanco
for i, a, b, nom in VOCES:
    rr = rs.max_row + 1
    rs.append([f"Voz {i} · {nom}  (diapositivas {a}–{b})", None, None, None])
    rs.cell(rr, 2).value = ('=SUMIFS(Diapositivas!F:F,Diapositivas!A:A,">="&'
                            f'{a},Diapositivas!A:A,"<="&{b})')
    rs.cell(rr, 3).value = f"=ROUND(B{rr}/130,1)"
    rs.cell(rr, 4).value = f"=ROUND(B{rr}/145,1)"
rs.append([])

rs.append(["Tope de la cátedra (3 integrantes)", None, 50, 50])
rs.append(["Objetivo que acordamos", None, 45, 45])
o = rs.max_row
rs.append(["Palabras para 45 min", "=ROUND(45*130,0)", None, "=ROUND(45*145,0)"])
rs.append(["Sobran palabras (a 130 p/m)", f"=B{r}-B{o+1}", None, None])
for k, v in {1: 36, 2: 14, 3: 12, 4: 12}.items():
    rs.column_dimensions[get_column_letter(k)].width = v

# ------------------------------------------- una hoja por voz, para grabar
# Cada quien abre su pestaña y lee de arriba abajo: solo sus diapositivas.
for i, desde, hasta, nom in VOCES:
    mias = [f for f in filas if desde <= f["n"] <= hasta]
    hv = wb.create_sheet(f"Voz {i}")
    hv.append([f"Voz {i} · {nom}"])
    hv.cell(1, 1).font = Font(bold=True, size=14)
    hv.append([f"Diapositivas {desde} a {hasta} · "
               f"{sum(len(f['guion'].split()) for f in mias)} palabras"])
    hv.cell(2, 1).font = Font(italic=True, color="595959")
    hv.append([])
    hv.append(["Nº", "Título", "Guion hablado", "Palabras", "Min (130 p/m)"])
    for c in hv[4]:
        c.fill, c.font = azul, blanco
        c.alignment = Alignment(vertical="center", wrap_text=True)
    for f in mias:
        r = hv.max_row + 1
        hv.append([f["n"], f["titulo"], f["guion"], None, None])
        lim = f'TRIM(SUBSTITUTE(C{r},CHAR(10)," "))'
        hv.cell(r, 4).value = (f'=IF(LEN({lim})=0,0,'
                               f'LEN({lim})-LEN(SUBSTITUTE({lim}," ",""))+1)')
        hv.cell(r, 5).value = f"=ROUND(D{r}/{WPM},1)"
        if f["tipo"] != "contenido":
            for c in hv[r]:
                c.fill = gris
        for c in hv[r]:
            c.border = borde
            c.alignment = Alignment(vertical="top", wrap_text=(c.column == 3))
    r = hv.max_row + 1
    hv.cell(r, 2).value = "TOTAL"
    hv.cell(r, 2).font = Font(bold=True)
    hv.cell(r, 4).value = f"=SUM(D5:D{r-1})"
    hv.cell(r, 5).value = f"=ROUND(D{r}/{WPM},1)"
    for col in (4, 5):
        hv.cell(r, col).font = Font(bold=True)
    for k, w in {1: 5, 2: 48, 3: 110, 4: 10, 5: 13}.items():
        hv.column_dimensions[get_column_letter(k)].width = w
    hv.freeze_panes = "C5"

wb.save(SALIDA)
print("escrito:", SALIDA)
print("filas de diapositiva:", len(filas))
print("partes:", partes)
