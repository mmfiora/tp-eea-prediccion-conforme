"""Tipografia las formulas del TP como PNG transparentes, con LaTeX.

Necesita MiKTeX (pdflatex), poppler (pdftoppm) y Pillow. El pdftoppm de
MiKTeX no acepta -transp, asi que el blanco se vuelve transparente aca.
Escribe presentacion/img/*.png y presentacion/img/dims.json.
"""
import glob, os, shutil, struct, subprocess, sys
from pathlib import Path
from PIL import Image

AQUI = Path(__file__).parent / "img"
AQUI.mkdir(exist_ok=True)
os.chdir(AQUI)

TINTA = "0C2A33"
TR, TG, TB = (int(TINTA[i:i+2], 16) for i in (0, 2, 4))

FORMULAS = {
 "familia":     r"f(y;\theta,\phi)=\exp\left\{\frac{y\theta-b(\theta)}{a(\phi)}+c(y,\phi)\right\}",
 "momentos":    r"\mathbb{E}[Y]=b'(\theta)=\mu \qquad \mathrm{Var}(Y)=a(\phi)\,b''(\theta)",
 "bernoulli":   r"f(y;\pi)=\pi^{y}(1-\pi)^{1-y}=\exp\left\{y\log\frac{\pi}{1-\pi}+\log(1-\pi)\right\}",
 "identifica":  r"\theta=\mathrm{logit}(\pi) \qquad b(\theta)=\log(1+e^{\theta}) \qquad a(\phi)=1",
 "varianza":    r"V(\mu)=\mu(1-\mu) \qquad g(\mu)=\theta=\mathrm{logit}(\pi)",
 "enlace":      r"g(\mu)=\eta=x^{\top}\beta",
 "irls":        r"\beta^{(t+1)}=(X^{\top}WX)^{-1}X^{\top}Wz",
 "asintotica":  r"\hat\beta \;\overset{a}{\sim}\; \mathcal{N}\!\left(\beta,\;(X^{\top}WX)^{-1}\right)",
 "intercambio": r"(Z_1,\dots,Z_n) \;\overset{d}{=}\; (Z_{\sigma(1)},\dots,Z_{\sigma(n)}) \quad \text{para toda } \sigma",
 "puntaje":     r"s(x,y)=1-\hat p(y \mid x)",
 "cuantil":     r"k=\lceil (n+1)(1-\alpha) \rceil \qquad \hat q = s_{(k)}",
 "teorema":     r"1-\alpha \;\le\; \mathbb{P}\big(Y_{n+1}\in C(X_{n+1})\big) \;\le\; 1-\alpha+\frac{1}{n+1}",
 "mic":         r"\text{activo} \iff \text{MIC} \le 32\ \mu\text{g/mL}",
 "conjunto":    r"C(x)=\{\,y \;:\; \hat p(y\mid x) \ge 1-\hat q \,\}",
 "odds":        r"e^{\beta_j}",
}

PLANTILLA = r"""\documentclass[border=3pt,varwidth]{standalone}
\usepackage{amsmath,amssymb}
\usepackage{xcolor}
\begin{document}
\color[HTML]{%s}
$\displaystyle %s$
\end{document}
"""

DPI = 400
fallos = []
for nombre, cuerpo in FORMULAS.items():
    Path("_t.tex").write_text(PLANTILLA % (TINTA, cuerpo), encoding="utf-8")
    r = subprocess.run(["pdflatex", "-interaction=nonstopmode", "_t.tex"],
                       capture_output=True, text=True)
    if not Path("_t.pdf").exists():
        fallos.append(nombre); continue
    for viejo in glob.glob(f"{nombre}*.png"):
        os.remove(viejo)
    subprocess.run(["pdftoppm", "-png", "-r", str(DPI), "_t.pdf", nombre],
                   capture_output=True)
    hechos = sorted(glob.glob(f"{nombre}-*.png"))
    if not hechos:
        fallos.append(nombre); continue
    # pdftoppm de MiKTeX no trae -transp: el blanco se vuelve transparente aca
    im = Image.open(hechos[0]).convert("RGBA")
    px = im.load()
    an, al = im.size
    for yy in range(al):
        for xx in range(an):
            r_, g_, b_, _ = px[xx, yy]
            lum = max(r_, g_, b_)
            if lum > 246:
                px[xx, yy] = (0, 0, 0, 0)
            elif lum > 60:
                px[xx, yy] = (TR, TG, TB, 255 - int((lum - 60) * 255 / 187))
    im.save(f"{nombre}.png")
    os.remove(hechos[0])
    Path("_t.pdf").unlink()

for sobra in glob.glob("_t.*"):
    os.remove(sobra)

dims = {}
for f in sorted(glob.glob("*.png")):
    b = Path(f).read_bytes()
    w, h = struct.unpack(">II", b[16:24])
    dims[f[:-4]] = (round(w / DPI, 3), round(h / DPI, 3))
    print(f"  {f[:-4]:13s} {w:5d} x {h:4d} px   {w/DPI:5.2f} x {h/DPI:4.2f} in")

import json
Path("dims.json").write_text(json.dumps(dims, indent=1), encoding="utf-8")
print(f"\n{len(dims)} formulas listas" + (f" | FALLARON: {fallos}" if fallos else ""))
sys.exit(1 if fallos else 0)
