// Tema, layouts y piezas de diseno reutilizables.
const fs = require("fs");
const path = require("path");
const pptxgen = require("pptxgenjs");

const AQUI = __dirname;
const DIMS = JSON.parse(fs.readFileSync(path.join(AQUI, "img", "dims.json"), "utf8"));
const DAT = JSON.parse(fs.readFileSync(
  path.join(AQUI, "..", "datos", "resumen.json"), "utf8"));
const G = JSON.parse(fs.readFileSync(path.join(AQUI, "guiones.json"), "utf8"));

// ---------------------------------------------------------------- paleta
const THEME = {
  name: "Peptidos y garantias",
  headFontFace: "Cambria",
  bodyFontFace: "Calibri",
  colors: {
    dk1: "0C2A33", lt1: "FFFFFF",      // tinta / blanco
    dk2: "5E7A84", lt2: "EDF5F6",      // gris apagado / tinte palido
    accent1: "0F7FA3",                 // azul petroleo  - la referencia
    accent2: "E8604C",                 // coral          - lo que falla / cuesta
    accent3: "00A896",                 // verde mar      - lo que funciona
    accent4: "E8A33D",                 // ambar          - la clase minoritaria
    accent5: "0C2A33",                 // tinta
    accent6: "9FCBD6",                 // celeste palido
    hlink: "0F7FA3", folHlink: "5E7A84",
  },
};
const HEX = {
  tinta: "0C2A33", apagado: "5E7A84", tinte: "EDF5F6", blanco: "FFFFFF",
  azul: "0F7FA3", coral: "E8604C", verde: "00A896", ambar: "E8A33D",
  celeste: "9FCBD6", grilla: "DCE8EA", tinta2: "123A46",
};

// ---------------------------------------------------------------- medidas
const W = 13.333, ALTO = 7.5;
const M = 0.68;                     // margen lateral
const CW = W - 2 * M;               // 11.97 de ancho util
const CY = 1.78;                    // donde arranca el contenido
const CB = 6.72;                    // donde termina
const CH = CB - CY;                 // 4.94 de alto util

const TIT = 30, CUERPO = 15, SUB = 12.5, CHICO = 11;

function nuevo() {
  const pres = new pptxgen();
  pres.layout = "LAYOUT_WIDE";
  pres.theme = { headFontFace: THEME.headFontFace, bodyFontFace: THEME.bodyFontFace };
  pres.author = "Trabajo final EEA";
  pres.title = "Cuanto vale una garantia";
  const C = pres.SchemeColor;

  // Ojo: un arreglo de runs dentro de un layout se escribe como "[object Object]".
  // En defineSlideMaster el texto del pie tiene que ser una cadena sola.
  const pie = "Enfoque Estadístico del Aprendizaje  ·  GLM y predicción conforme sobre péptidos antimicrobianos";

  pres.defineSlideMaster({
    title: "PORTADA",
    background: { color: HEX.tinta },
    objects: [
      { placeholder: { options: { name: "title", type: "title", x: M, y: 2.35, w: CW - 1.2,
          h: 1.9, fontSize: 48, bold: true, color: HEX.blanco, align: "left", valign: "bottom" },
        text: " " } },
      { placeholder: { options: { name: "sub", type: "body", x: M, y: 4.32, w: CW - 1.2,
          h: 0.85, fontSize: 19, color: HEX.celeste, align: "left", valign: "top" }, text: " " } },
      { placeholder: { options: { name: "pie", type: "body", x: M, y: 6.22, w: CW,
          h: 0.6, fontSize: 13, color: HEX.apagado, align: "left", valign: "top" }, text: " " } },
    ],
  });

  pres.defineSlideMaster({
    title: "SECCION",
    background: { color: HEX.tinta },
    objects: [
      { placeholder: { options: { name: "num", type: "body", x: M, y: 2.0, w: 2.2, h: 1.5,
          fontSize: 80, bold: true, color: HEX.verde, align: "left", valign: "middle",
          fontFace: THEME.headFontFace }, text: " " } },
      { placeholder: { options: { name: "title", type: "title", x: M, y: 3.42, w: CW - 1.5,
          h: 1.5, fontSize: 40, bold: true, color: HEX.blanco, align: "left", valign: "top" },
        text: " " } },
      { placeholder: { options: { name: "sub", type: "body", x: M, y: 4.92, w: CW - 2.4,
          h: 0.9, fontSize: 16, color: HEX.celeste, align: "left", valign: "top" }, text: " " } },
    ],
  });

  pres.defineSlideMaster({
    title: "TITULO",
    background: { color: HEX.blanco },
    objects: [
      { placeholder: { options: { name: "title", type: "title", x: M, y: 0.46, w: CW,
          h: 1.08, fontSize: TIT, bold: true, color: HEX.tinta, align: "left",
          valign: "bottom", margin: 0 }, text: " " } },
      { text: { text: pie, options: { x: M, y: 6.96, w: 9.5, h: 0.32, fontSize: 9.5,
          color: HEX.apagado, align: "left", valign: "middle", margin: 0,
          objectName: "pie de pagina" } } },
    ],
    slideNumber: { x: 12.15, y: 6.96, w: 0.5, h: 0.32, fontSize: 9.5, color: HEX.apagado,
                   align: "right", valign: "middle" },
  });

  pres.defineSlideMaster({
    title: "CIERRE",
    background: { color: HEX.tinta },
    objects: [
      { placeholder: { options: { name: "title", type: "title", x: M, y: 2.5, w: CW, h: 1.3,
          fontSize: 44, bold: true, color: HEX.blanco, align: "left", valign: "bottom" },
        text: " " } },
      { placeholder: { options: { name: "sub", type: "body", x: M, y: 3.95, w: CW - 1.5, h: 2.0,
          fontSize: 16, color: HEX.celeste, align: "left", valign: "top" }, text: " " } },
    ],
  });

  // Guardian: un cx/cy negativo produce XML que PowerPoint se niega a abrir,
  // y el validador de esquema no lo detecta. Que falle aca, con nombre y numero.
  const origAdd = pres.addSlide.bind(pres);
  pres.addSlide = (o) => {
    const s = origAdd(o);
    let n = 0;
    for (const m of ["addText", "addShape", "addImage", "addChart", "addTable"]) {
      const orig = s[m].bind(s);
      s[m] = (...args) => {
        const op = args[args.length - 1] || {};
        n += 1;
        for (const k of ["w", "h"])
          if (typeof op[k] === "number" && op[k] <= 0)
            throw new Error(`${m} con ${k}=${op[k]} (forma ${n}, ` +
              `${op.objectName || op.placeholder || "sin nombre"})`);
        return orig(...args);
      };
    }
    return s;
  };

  return { pres, C };
}

// ------------------------------------------------------------ ingredientes
const sombra = (op = 0.11) => ({ type: "outer", color: HEX.tinta, opacity: op,
                                 blur: 10, offset: 2, angle: 90 });

// Estimacion del alto que necesita un texto. No es exacta -- PowerPoint parte los
// renglones con las metricas reales de la fuente -- pero alcanza para cazar el
// desborde, que es invisible hasta que mirás la diapositiva ya exportada.
const AVISOS = [];
function altoTexto(texto, ancho, fs = CUERPO, inter = 1.2) {
  const t = Array.isArray(texto) ? texto.map((x) => x.text || "").join("") : String(texto);
  const anchoChar = 0.52 * fs / 72;              // ancho medio de un caracter
  const porRenglon = Math.max(1, Math.floor(ancho / anchoChar));
  const renglones = t.split("\n").reduce(
    (n, linea) => n + Math.max(1, Math.ceil(linea.length / porRenglon)), 0);
  return +(renglones * 1.21 * inter * fs / 72).toFixed(3);
}
/** Anota, sin cortar el armado, cada caja donde el texto no entra. */
function revisaCabe(donde, texto, ancho, alto, fs = CUERPO, inter = 1.2) {
  const hace = altoTexto(texto, ancho, fs, inter);
  if (hace > alto + 0.02)
    AVISOS.push(`${donde}: el texto pide ${hace}" y la caja da ${alto}"`);
  return hace;
}

/** Texto suelto. Siempre isTextBox, siempre margin 0 salvo que se pida otra cosa. */
function txt(s, texto, o = {}) {
  s.addText(texto, Object.assign({
    isTextBox: true, margin: 0, fontSize: CUERPO, color: HEX.tinta,
    align: "left", valign: "top", lineSpacingMultiple: 1.18,
  }, o));
}

/** Tarjeta redondeada con tinte suave. Nada de barras ni bordes de un solo lado. */
function tarjeta(s, o) {
  s.__fondo = Math.max(s.__fondo || 0, o.y + o.h);   // hasta donde llega el contenido
  s.addShape("roundRect", {
    x: o.x, y: o.y, w: o.w, h: o.h, rectRadius: 0.06,
    fill: { color: o.fill || HEX.tinte }, line: { width: 0 },
    shadow: o.plana ? undefined : sombra(o.sombra),
    objectName: o.name || "tarjeta",
  });
}

/** Circulito con un numero o una letra adentro: el motivo que se repite. */
function ficha(s, o) {
  const d = o.d || 0.46;
  // El blanco sobre el ambar da 2,15:1 y el digito no se lee. Sobre los colores
  // claros de la paleta el texto va en tinta.
  const claro = [HEX.ambar, HEX.celeste].includes(o.color);
  s.addShape("ellipse", { x: o.x, y: o.y, w: d, h: d,
    fill: { color: o.color || HEX.azul }, line: { width: 0 },
    objectName: `ficha ${o.texto}` });
  s.addText(String(o.texto), { isTextBox: true, x: o.x, y: o.y, w: d, h: d,
    align: "center", valign: "middle", margin: 0,
    fontSize: o.fs || 17, bold: true,
    color: o.tintaClara || (claro ? HEX.tinta : HEX.blanco) });
}

/** Numerote con su etiqueta debajo. */
function cifra(s, o) {
  s.addText(String(o.num), { isTextBox: true, x: o.x, y: o.y, w: o.w, h: o.hn || 1.0,
    align: o.align || "left", valign: "bottom", margin: 0,
    fontSize: o.fs || 54, bold: true, color: o.color || HEX.azul,
    fontFace: THEME.headFontFace, objectName: `cifra ${o.num}` });
  if (o.lab)
    s.addText(o.lab, { isTextBox: true, x: o.x, y: o.y + (o.hn || 1.0) + 0.04,
      w: o.w, h: o.hl || 0.62, align: o.align || "left", valign: "top", margin: 0,
      fontSize: o.fsl || 14, color: HEX.apagado, lineSpacingMultiple: 1.1 });
}

/** Una formula tipografiada con LaTeX, escalada a un ancho dado. */
function formula(s, nombre, o) {
  const [nw, nh] = DIMS[nombre];
  const w = o.w, h = +(w * nh / nw).toFixed(3);
  const x = o.x !== undefined ? o.x : +(M + (CW - w) / 2).toFixed(3);
  s.addImage({ path: path.join(AQUI, "img", `${nombre}.png`),
    x, y: o.y, w, h, objectName: `formula ${nombre}` });
  return h;
}
/** Cuanto mide de alto una formula a ese ancho, sin dibujarla. */
function altoFormula(nombre, w) {
  const [nw, nh] = DIMS[nombre];
  return +(w * nh / nw).toFixed(3);
}

/** Bloque de codigo sobre tinta. */
function codigo(s, lineas, o) {
  const h = o.h || (lineas.length * 0.26 + 0.44);
  s.addShape("roundRect", { x: o.x, y: o.y, w: o.w, h, rectRadius: 0.05,
    fill: { color: o.fill || HEX.tinta2 }, line: { width: 0 }, shadow: sombra(0.14),
    objectName: "bloque de codigo" });
  s.addText(lineas.map((l, i) => ({
    text: l === "" ? " " : l,
    options: { breakLine: i < lineas.length - 1,
               color: l.trimStart().startsWith("#") ? "7FA8B2" : "DCEDF0" },
  })), { isTextBox: true, x: o.x + 0.22, y: o.y + 0.2, w: o.w - 0.44, h: h - 0.4,
    margin: 0, fontSize: o.fs || 13, fontFace: "Consolas", valign: "top",
    lineSpacingMultiple: 1.06 });
  return h;
}

/** Tabla sobria: encabezado en tinta, filas alternadas con el tinte. */
function tabla(s, cab, filas, o) {
  const anchos = o.anchos;
  const cabecera = cab.map((t, i) => ({
    text: t, options: { bold: true, color: HEX.blanco, fill: { color: HEX.tinta },
      align: i === 0 ? "left" : (o.alinea || "right"), fontSize: o.fsCab || 13,
      valign: "middle", margin: [0.07, 0.11, 0.07, 0.11] },
  }));
  const cuerpo = filas.map((f, j) => f.map((celda, i) => {
    const c = typeof celda === "object" ? celda : { text: celda };
    return { text: c.text, options: Object.assign({
      color: c.color || HEX.tinta, bold: !!c.bold,
      fill: { color: j % 2 ? HEX.blanco : HEX.tinte },
      align: i === 0 ? "left" : (o.alinea || "right"),
      fontSize: o.fs || 13.5, valign: "middle", margin: [0.07, 0.11, 0.07, 0.11],
    }, c.opts || {}) };
  }));
  s.__fondo = Math.max(s.__fondo || 0, o.y + (filas.length + 1) * (o.rowH || 0.34));
  s.addTable([cabecera, ...cuerpo], {
    x: o.x, y: o.y, w: o.w, colW: anchos, rowH: o.rowH || 0.34,
    border: { type: "none" }, fontFace: THEME.bodyFontFace,
    objectName: o.name || "tabla",
  });
}

/** Opciones comunes a todos los graficos, para que no cambien de estilo entre si. */
function ejes(extra = {}) {
  return Object.assign({
    showTitle: false, showLegend: true, legendPos: "t", legendColor: HEX.apagado,
    legendFontSize: 12, legendFontFace: "+mn-lt",
    catAxisLabelColor: HEX.apagado, catAxisLabelFontSize: 12,
    catAxisLabelFontFace: "+mn-lt", catAxisLineShow: false,
    valAxisLabelColor: HEX.apagado, valAxisLabelFontSize: 11,
    valAxisLabelFontFace: "+mn-lt", valAxisLineShow: false,
    valGridLine: { color: HEX.grilla, size: 1 },
    catGridLine: { style: "none" },
    showValue: true, dataLabelColor: HEX.tinta, dataLabelFontSize: 11.5,
    dataLabelFontFace: "+mn-lt", dataLabelPosition: "outEnd",
    chartColors: [HEX.azul, HEX.verde, HEX.coral, HEX.ambar],
  }, extra);
}

// Las comillas tipograficas de las diapositivas no coinciden con las del Rmd:
// la busqueda del guion normaliza comillas, guiones y espacios.
const llano = (t) => t
  .replace(/[\u201C\u201D\u00AB\u00BB]/g, '"')
  .replace(/[\u2018\u2019]/g, "'")
  .replace(/[\u2013\u2014]/g, "-")
  .replace(/[`*]/g, "")
  .replace(/\s+/g, " ")
  .trim()
  .toLowerCase();
const INDICE = new Map(Object.keys(G).map((k) => [llano(k), k]));

function notas(s, clave) {
  const g = G[clave] || G[INDICE.get(llano(clave))];
  if (!g) { throw new Error(`falta el guion de: ${clave}`); }
  s.addNotes((g.tiempo ? g.tiempo + "\n\n" : "") + g.notas);
}

module.exports = { pptxgen, nuevo, THEME, HEX, DAT, DIMS, G, AVISOS,
  altoTexto, revisaCabe,
  W, ALTO, M, CW, CY, CB, CH, TIT, CUERPO, SUB, CHICO,
  txt, tarjeta, ficha, cifra, formula, altoFormula, codigo, tabla, ejes, notas,
  sombra, AQUI, path };
