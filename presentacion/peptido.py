# -*- coding: utf-8 -*-
"""Dibuja el peptido RRRR con cola C14, con el esqueleto estirado.

Las coordenadas que calcula RDKit por su cuenta enrollan la cadena sobre si
misma: el dibujo sale quimicamente correcto y se lee mal. La convencion para un
peptido es el esqueleto extendido de izquierda a derecha, del extremo N al C, y
las cadenas laterales colgando en vertical.

Pasarle un coordMap a Compute2DCoords no alcanza: con CoordGen activo el mapa se
ignora, y sin CoordGen se respeta a medias. Asi que aca las 60 posiciones se
calculan enteras y se escriben directamente en el conformero.

Se corre con el Python de ml_MIC, que es el que tiene RDKit:

    ../ml_MIC/.venv/Scripts/python.exe presentacion/peptido.py
"""

import math
import pathlib

from rdkit import Chem
from rdkit.Chem import Conformer, Descriptors, rdMolDescriptors
from rdkit.Chem.Draw import rdMolDraw2D
from rdkit.Geometry import Point3D

AQUI = pathlib.Path(__file__).resolve().parent

# Miristoilo (C14) + cuatro argininas + amida en el extremo C.
COLA = "CCCCCCCCCCCCCC(=O)"
ARG = "N[C@@H](CCCNC(N)=N)C(=O)"
SMILES = COLA + ARG * 4 + "N"

L = 1.0                                  # largo de enlace
DX = L * math.cos(math.radians(30))      # avance horizontal del zigzag
DY = L * math.sin(math.radians(30))      # altura del zigzag
GIRO = math.radians(60)                  # desvio en cada enlace


def ramas(mol, idx, rumbo, signo, pos, mapa, visto):
    """Cuelga en zigzag todo lo que sale de `idx` y no es esqueleto.

    `rumbo` es el angulo del enlace por el que se llego. Cada enlace siguiente
    se desvia 60 grados, alternando el signo: eso es el zigzag. Cuando un atomo
    abre dos ramas (el carbono del guanidinio) se abren a 60 para cada lado.
    """
    hijos = [v.GetIdx() for v in mol.GetAtomWithIdx(idx).GetNeighbors()
             if v.GetIdx() not in visto]
    if not hijos:
        return
    desvios = ([signo * GIRO] if len(hijos) == 1
               else [signo * GIRO, -signo * GIRO, math.pi][:len(hijos)])
    for h, d in zip(hijos, desvios):
        a = rumbo + d
        p = (pos[0] + math.cos(a) * L, pos[1] + math.sin(a) * L)
        mapa[h] = p
        visto.add(h)
        # una rama lineal alterna el signo para zigzaguear; una bifurcacion ya
        # abrio para los dos lados y cada gajo sigue derecho
        ramas(mol, h, a, -signo if len(hijos) == 1 else signo, p, mapa, visto)


def coordenadas(mol):
    """El esqueleto en zigzag horizontal, lo demas colgando arriba y abajo."""
    via = list(Chem.rdmolops.GetShortestPath(mol, 0, mol.GetNumAtoms() - 1))
    mapa = {idx: (i * DX, (i % 2) * DY) for i, idx in enumerate(via)}
    visto = set(via)

    for i, idx in enumerate(via):
        # en una cima los dos enlaces del esqueleto bajan, asi que el hueco esta
        # arriba; en un valle, al reves. Los sustituyentes salen por el hueco.
        cima = (i % 2) == 1
        arranque = math.pi / 2 if cima else -math.pi / 2
        ramas(mol, idx, arranque, 1 if cima else -1, mapa[idx], mapa, visto)

    faltan = set(range(mol.GetNumAtoms())) - set(mapa)
    assert not faltan, f"quedaron atomos sin ubicar: {sorted(faltan)}"
    return mapa


def main():
    mol = Chem.MolFromSmiles(SMILES)
    assert mol is not None, "el SMILES no compila"
    print(f"formula  {rdMolDescriptors.CalcMolFormula(mol)}")
    print(f"PM       {Descriptors.MolWt(mol):.1f}")
    print(f"atomos   {mol.GetNumAtoms()} pesados")

    mapa = coordenadas(mol)
    conf = Conformer(mol.GetNumAtoms())
    conf.Set3D(False)
    for i, (x, y) in mapa.items():
        conf.SetAtomPosition(i, Point3D(x, y, 0.0))
    mol.RemoveAllConformers()
    mol.AddConformer(conf, assignId=True)
    # Los centros vienen del SMILES; se chequean para que un retoque del
    # dibujo no cambie el compuesto sin que nadie se entere.
    Chem.AssignStereochemistry(mol, cleanIt=True, force=True)
    cip = [a.GetPropsAsDict().get("_CIPCode") for a in mol.GetAtoms()
           if a.HasProp("_CIPCode")]
    assert cip == ["S"] * 4, f"las cuatro argininas tienen que ser L (S): {cip}"
    print(f"centros  {len(cip)} x L-Arg")

    xs = [p[0] for p in mapa.values()]
    ys = [p[1] for p in mapa.values()]
    ancho, alto = max(xs) - min(xs), max(ys) - min(ys)
    print(f"caja     {ancho:.1f} x {alto:.1f}  (relacion {ancho / alto:.2f}:1)")

    px = 2600
    d = rdMolDraw2D.MolDraw2DCairo(px, int(px * alto / ancho))
    o = d.drawOptions()
    # Se proyecta en video: trazo grueso y etiquetas grandes. A 8,7 pulgadas
    # de ancho, 58 px de fuente sobre 2600 quedan en unos 14 pt en pantalla.
    o.bondLineWidth = 7
    o.multipleBondOffset = 0.17
    o.additionalAtomLabelPadding = 0.06
    o.fixedFontSize = 58
    o.padding = 0.04
    rdMolDraw2D.PrepareAndDrawMolecule(d, mol)
    d.FinishDrawing()
    (AQUI / "img" / "peptido.png").write_bytes(d.GetDrawingText())
    print(f"listo    {AQUI / 'img' / 'peptido.png'}")


if __name__ == "__main__":
    main()
