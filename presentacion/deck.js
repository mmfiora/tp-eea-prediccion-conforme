// Las 45 diapositivas. Criterio: esto se graba en video, asi que cada diapositiva
// tiene que entenderse de un vistazo mientras alguien habla encima. En pantalla va
// la afirmacion (en el titulo) y la evidencia (una sola cosa: una tabla, un
// grafico, una formula o unas pocas tarjetas). La explicacion va hablada, en las
// notas del orador. Nada de codigo.
const B = require("./base.js");
const { nuevo, HEX, DAT, M, CW, CY, CB, CH, CUERPO, SUB, CHICO,
        txt, tarjeta, ficha, cifra, formula, altoFormula, tabla, ejes,
        notas, revisaCabe, AVISOS, THEME, AQUI, path } = B;

const { pres, C } = nuevo();

if (process.env.SIN_SECCIONES) {
  pres.addSection = () => {};
  const orig = pres.addSlide.bind(pres);
  pres.addSlide = (o = {}) => orig(Object.assign({}, o, { sectionTitle: undefined }));
}
if (process.env.RANGO) {
  const [desde, hasta] = process.env.RANGO.split("-").map(Number);
  const nulo = new Proxy({}, { get: () => () => nulo });
  const orig = pres.addSlide.bind(pres);
  let n = 0;
  pres.addSlide = (o = {}) => (++n >= desde && n <= hasta) ? orig(o) : nulo;
}

// ---- atajos a los numeros -------------------------------------------------
const L = "Logistica|", R = "Random Forest|";
const cob = DAT.cobertura, act = DAT.cob_activo, ina = DAT.cob_inactivo,
      nose = DAT.no_se, dec = DAT.cob_top, mn = DAT.min, mx = DAT.max;
const PE = ["al azar", "por compuesto", "por publicación", "pub. + cal. aparte"];
const pc = (x, d = 0) => (100 * x).toFixed(d).replace(".", ",") + "%";
const co = (x) => x.toFixed(3).replace(".", ",");

const CUERPO_G = 16;        // cuerpo grande: se lee en video
const TIT_TARJ = 18;

// ---- piezas de pagina -----------------------------------------------------
let NUM = 0;   // para que los avisos digan en que diapositiva pasa
function hoja(titulo, seccion) {
  NUM += 1;
  const s = pres.addSlide(seccion ? { masterName: "TITULO", sectionTitle: seccion }
                                  : { masterName: "TITULO" });
  s.addText(titulo, { placeholder: "title" });
  return s;
}
/** Renglon de n columnas iguales. */
function fila(n, { y, h, hueco = 0.34, x0 = M, ancho = CW }) {
  const w = (ancho - hueco * (n - 1)) / n;
  return Array.from({ length: n }, (_, i) => ({ x: +(x0 + i * (w + hueco)).toFixed(3),
                                                y, w: +w.toFixed(3), h }));
}
/** Tarjeta con ficha al lado del titulo y un cuerpo corto debajo. */
function bloque(s, b, { ficha: f, color = HEX.azul, titulo, cuerpo, fill, fsT = TIT_TARJ }) {
  tarjeta(s, { x: b.x, y: b.y, w: b.w, h: b.h, fill, name: titulo });
  const px = b.x + 0.32, aw = b.w - 0.64;
  let ty = b.y + 0.3, tx = px, tw = aw;
  if (f !== undefined) {
    ficha(s, { x: px, y: ty, texto: f, color });
    tx = px + 0.64; tw = aw - 0.64;
  }
  const hT = Math.max(0.46, revisaCabe(`tarjeta "${titulo}"`, titulo, tw, 0.46, fsT, 1.0));
  s.addText(titulo, { isTextBox: true, x: tx, y: ty, w: tw, h: hT, margin: 0,
    fontSize: fsT, bold: true, color: HEX.tinta, fontFace: THEME.headFontFace,
    valign: f !== undefined && hT <= 0.46 ? "middle" : "top", lineSpacingMultiple: 1.0 });
  if (cuerpo) {
    const cy = ty + Math.max(hT, 0.46) + 0.2;
    const hC = b.y + b.h - 0.28 - cy;
    // Antes de desbordar, el cuerpo baja un punto; por debajo de 14 no se lee en
    // video, asi que ahi avisa y hay que acortar el texto.
    let fs = CUERPO_G;
    while (fs > 14 && B.altoTexto(cuerpo, aw, fs, 1.2) > hC) fs -= 1;
    revisaCabe(`cuerpo de "${titulo}"`, cuerpo, aw, hC, fs, 1.2);
    s.addText(cuerpo, { isTextBox: true, x: px, y: cy, w: aw, h: hC, margin: 0,
      fontSize: fs, color: HEX.tinta, valign: "top", lineSpacingMultiple: 1.2 });
  }
}
/** Una frase corta, abajo, para cerrar la diapositiva.
 *  Si ya hay otra, esta se corre sola para no pisarla: el alto depende de cuanto
 *  ocupe el texto, asi que no se puede fijar la separacion a mano. */
function remate(s, texto, { y, color = HEX.verde, fill }) {
  const h = Math.max(0.8, B.altoTexto(texto, CW - 1.1, CUERPO_G + 1, 1.15) + 0.34);
  // se corre por debajo de lo ultimo dibujado, sea una tarjeta, una tabla u otro
  // remate: el alto de todo eso depende del texto y no se puede fijar a mano
  y = Math.max(y, (s.__fondo || 0) + 0.24);
  if (y + h > 6.95) AVISOS.push(`diapositiva ${NUM} ("${texto.slice(0, 30)}..."): el remate termina en ${(y + h).toFixed(2)}", fuera de la hoja`);
  tarjeta(s, { x: M, y, w: CW, h, fill: fill || HEX.tinte, name: "remate" });
  s.addShape("ellipse", { x: M + 0.34, y: y + h / 2 - 0.08, w: 0.16, h: 0.16,
    fill: { color }, line: { width: 0 }, objectName: "punto" });
  s.addText(texto, { isTextBox: true, x: M + 0.68, y: y + 0.1, w: CW - 1.1, h: h - 0.2,
    margin: 0, fontSize: CUERPO_G + 1, color: HEX.tinta, valign: "middle",
    lineSpacingMultiple: 1.15 });
  return h;
}
/** Formula sobre tarjeta clara. Nunca sobre la oscura: seria tinta sobre tinta. */
function formulaCaja(s, nombre, { y, w, relleno = 0.52 }) {
  const h = altoFormula(nombre, w) + relleno * 2;
  tarjeta(s, { x: M, y, w: CW, h, fill: HEX.tinte, name: `caja ${nombre}` });
  formula(s, nombre, { y: +(y + relleno).toFixed(3), w });
  return h;
}
/** Tarjeta oscura con una frase grande: para abrir o rematar una idea. */
// Tarjeta oscura con una frase grande. El alto se calcula a partir de lo que hay
// adentro: fijarlo a mano dejaba el ultimo renglon FUERA de la tarjeta, o sea
// celeste sobre blanco, ilegible.
function panel(s, { y, h, arriba, frase, abajo, fs = 26 }) {
  const hA = arriba ? 0.4 : 0;
  const hF = Math.max(0.6, B.altoTexto(frase, CW - 1.0, fs, 1.1));
  const hB = abajo ? B.altoTexto(abajo, CW - 1.0, CUERPO_G - 1, 1.15) + 0.16 : 0;
  const alto = Math.max(h || 0, 0.3 + hA + hF + hB + 0.3);
  tarjeta(s, { x: M, y, w: CW, h: alto, fill: HEX.tinta, name: "panel" });
  let yy = y + 0.3;
  if (arriba) {
    txt(s, arriba.toUpperCase(), { x: M + 0.5, y: yy, w: CW - 1.0, h: 0.24,
      fontSize: 10, bold: true, color: HEX.celeste, charSpacing: 1.3 });
    yy += hA;
  }
  s.addText(frase, { isTextBox: true, x: M + 0.5, y: yy, w: CW - 1.0, h: hF, margin: 0,
    fontSize: fs, bold: true, color: HEX.blanco, fontFace: THEME.headFontFace,
    valign: "top", lineSpacingMultiple: 1.1 });
  if (abajo)
    txt(s, abajo, { x: M + 0.5, y: yy + hF + 0.16, w: CW - 1.0, h: hB - 0.16,
      fontSize: CUERPO_G - 1, color: HEX.celeste });
  return alto;
}
/** Renglon de numerotes con su etiqueta. */
function cifras(s, items, { y, h = 1.9, hueco = 0.34, fs = 54 }) {
  const b = fila(items.length, { y, h, hueco });
  items.forEach((it, i) => {
    tarjeta(s, { x: b[i].x, y, w: b[i].w, h, fill: HEX.tinte });
    cifra(s, { x: b[i].x + 0.36, y: y + 0.3, w: b[i].w - 0.72, num: it.n, fs: it.fs || fs,
      hn: it.hn || 0.95, lab: it.lab, color: it.color || HEX.azul, fsl: it.fsl || SUB });
  });
  return b;
}
/** Pasos numerados en fila, con flecha entre uno y otro. */
function pasos(s, items, { y, h = 1.86 }) {
  const b = fila(items.length, { y, h, hueco: 0.52 });
  items.forEach((it, i) => {
    tarjeta(s, { x: b[i].x, y, w: b[i].w, h, fill: HEX.tinte });
    ficha(s, { x: b[i].x + 0.32, y: y + 0.28, texto: i + 1, color: it.color || HEX.azul });
    s.addText(it.t, { isTextBox: true, x: b[i].x + 0.96, y: y + 0.26, w: b[i].w - 1.28,
      h: 0.5, margin: 0, fontSize: TIT_TARJ, bold: true, color: HEX.tinta,
      valign: "middle", fontFace: THEME.headFontFace });
    if (it.d)
      txt(s, it.d, { x: b[i].x + 0.32, y: y + 0.94, w: b[i].w - 0.64, h: h - 1.22,
        fontSize: CUERPO_G - 1, color: HEX.tinta });
    if (i < items.length - 1)
      s.addText("→", { isTextBox: true, x: b[i].x + b[i].w + 0.04, y: y + h / 2 - 0.22,
        w: 0.44, h: 0.44, margin: 0, fontSize: 21, color: HEX.celeste,
        align: "center", valign: "middle" });
  });
  return b;
}

// =================================================== 1 · portada
pres.addSection({ title: "Apertura" });
{
  const s = pres.addSlide({ masterName: "PORTADA", sectionTitle: "Apertura" });
  [2.55, 1.85, 1.15].forEach((d, i) => s.addShape("ellipse", {
    x: 11.05 - d / 2, y: 3.75 - d / 2, w: d, h: d, fill: { type: "none" },
    line: { color: [HEX.verde, HEX.azul, HEX.coral][i], width: 1.5 },
    objectName: `anillo ${i + 1}` }));
  // Son tres nombres pero no tres pares: la logistica y el bosque son los
  // modelos, el conforme es la capa que va encima. El subtitulo lo aclara.
  s.addText("GLM, Random Forest\ny predicción conforme", { placeholder: "title" });
  s.addText("Dos modelos y tres formas de responder, sobre datos\nde actividad de péptidos antimicrobianos",
    { placeholder: "sub" });
  s.addText("Trabajo final  ·  Enfoque Estadístico del Aprendizaje  ·  diciembre de 2026",
    { placeholder: "pie" });
  s.addNotes("Portada. Presentarse y nombrar el tema elegido de la lista de la cátedra: la comparación entre el enfoque GLM y la predicción conforme. Los datos salen de un proyecto real de búsqueda de péptidos antimicrobianos.");
}

// =================================================== 2 · el problema
{
  const s = hoja("El problema", "Apertura");
  panel(s, { y: CY, h: 1.85, arriba: "Un péptido candidato. El modelo dice:",
    frase: "“Activo contra E. coli, con probabilidad 0,87.”", fs: 30,
    abajo: "Sintetizarlo y ensayarlo cuesta tiempo y plata." });
  const b = fila(2, { y: CY + 2.2, h: 1.62 });
  bloque(s, b[0], { titulo: "¿Qué quiere decir ese 0,87?", color: HEX.coral,
    cuerpo: "¿Acertaría 870 de cada mil?" });
  bloque(s, b[1], { titulo: "Casi nunca", color: HEX.coral,
    cuerpo: "Sale de un modelo, no de una garantía." });
  remate(s, "Todo el trabajo sale de esa pregunta.", { y: CY + 3.96, color: HEX.coral });
  notas(s, "El problema");
}

// =================================================== 3 · no compiten
{
  const s = hoja("No compiten: contestan preguntas distintas");
  const b = fila(2, { y: CY, h: 3.5 });
  const col = (bb, { tit, color, origen, da, nota }) => {
    tarjeta(s, { x: bb.x, y: bb.y, w: bb.w, h: bb.h, fill: HEX.tinte, name: tit });
    s.addShape("roundRect", { x: bb.x, y: bb.y, w: bb.w, h: 0.78, rectRadius: 0.06,
      fill: { color }, line: { width: 0 }, objectName: `cabeza ${tit}` });
    s.addText(tit, { isTextBox: true, x: bb.x + 0.32, y: bb.y, w: bb.w - 0.64, h: 0.78,
      margin: 0, fontSize: 21, bold: true, color: HEX.blanco, valign: "middle",
      fontFace: THEME.headFontFace });
    let yy = bb.y + 1.04;
    [["La garantía sale de", origen], ["Y te da", da]].forEach(([k, v]) => {
      txt(s, k.toUpperCase(), { x: bb.x + 0.32, y: yy, w: bb.w - 0.64, h: 0.22,
        fontSize: 10, bold: true, color: HEX.apagado, charSpacing: 1.3 });
      const hv = revisaCabe(k, v, bb.w - 0.64, 0.82, CUERPO_G, 1.15);
      txt(s, v, { x: bb.x + 0.32, y: yy + 0.26, w: bb.w - 0.64, h: Math.max(0.82, hv),
        fontSize: CUERPO_G, lineSpacingMultiple: 1.15 });
      yy += 1.2;
    });
    txt(s, nota, { x: bb.x + 0.32, y: bb.y + bb.h - 0.5, w: bb.w - 0.64, h: 0.34,
      fontSize: CHICO + 1, italic: true, color: HEX.apagado });
  };
  col(b[0], { tit: "GLM", color: HEX.azul,
    origen: "Que el modelo esté bien especificado.",
    da: "Errores estándar, intervalos, test sobre los β.",
    nota: "Supuestos fuertes, conclusiones fuertes." });
  col(b[1], { tit: "Predicción conforme", color: HEX.verde,
    origen: "Solo la intercambiabilidad.",
    da: "Una sola cosa: cobertura, con muestra finita.",
    nota: "Supuestos débiles, conclusiones débiles." });
  remate(s, "Uno contesta qué maneja la actividad. El otro, cuánta confianza tenerle a este péptido.",
    { y: CY + 3.78 });
  notas(s, "No compiten: contestan preguntas distintas");
}

// =================================================== 4 · la hipotesis
{
  const s = hoja("La hipótesis, en tres preguntas");
  panel(s, { y: CY, h: 1.1, frase: "La etiqueta verdadera cae adentro del conjunto el 90% de las veces.",
    fs: 22 });
  const b = fila(3, { y: CY + 1.42, h: 2.3 });
  bloque(s, b[0], { ficha: 1, color: HEX.verde, titulo: "¿Se cumple?",
    cuerpo: "El promedio sobre todos los casos nuevos." });
  bloque(s, b[1], { ficha: 2, color: HEX.ambar, titulo: "¿En cada clase?",
    cuerpo: "¿O una clase se lleva puesta a la otra?" });
  bloque(s, b[2], { ficha: 3, color: HEX.coral, titulo: "¿En los mejores?",
    cuerpo: "Uno sintetiza los veinte mejores, no todos." });
  remate(s, "La primera da que sí. La segunda, que no. La tercera, que a veces.",
    { y: CY + 3.96, color: HEX.ambar });
  notas(s, "La hipótesis, en tres preguntas");
}

// =================================================== 5 · seccion 1
pres.addSection({ title: "Parte 1 · GLM" });
{
  const s = pres.addSlide({ masterName: "SECCION", sectionTitle: "Parte 1 · GLM" });
  s.addText("01", { placeholder: "num" });
  s.addText("El problema y el enfoque GLM", { placeholder: "title" });
  s.addText("Los datos, qué es un modelo lineal generalizado, y qué pasó cuando le pedimos más de lo que los datos podían contestar",
    { placeholder: "sub" });
  s.addNotes("Separador. Primera parte: los datos y el enfoque GLM.");
}

// =================================================== 6 · los datos
{
  const s = hoja("Los datos: 8.193 ensayos de DBAASP", "Parte 1 · GLM");
  const anchoIzq = 5.9;
  txt(s, "Cada fila es un ensayo publicado, y trae:", { x: M, y: CY, w: anchoIzq,
    h: 0.3, color: HEX.apagado, fontSize: SUB + 1 });
  let yy = CY + 0.52;
  ["la secuencia del péptido", "su estructura química completa",
   "la bacteria y la cepa", "el medio de cultivo",
   "la publicación de origen", "el MIC medido"].forEach((c) => {
    s.addShape("ellipse", { x: M + 0.06, y: yy + 0.13, w: 0.14, h: 0.14,
      fill: { color: HEX.azul }, line: { width: 0 }, objectName: "punto" });
    txt(s, c, { x: M + 0.44, y: yy, w: anchoIzq - 0.44, h: 0.36, fontSize: CUERPO_G });
    yy += 0.5;
  });
  const bx = M + anchoIzq + 0.4, bw = CW - anchoIzq - 0.4;
  tarjeta(s, { x: bx, y: CY, w: bw, h: 3.3, fill: HEX.tinte, name: "mic" });
  txt(s, "LA ETIQUETA", { x: bx + 0.42, y: CY + 0.34, w: bw - 0.84, h: 0.24,
    fontSize: 10, bold: true, color: HEX.apagado, charSpacing: 1.3 });
  formula(s, "mic", { x: bx + 0.42, y: CY + 0.8, w: 3.0 });
  txt(s, "El MIC es la concentración mínima que inhibe el crecimiento de la bacteria: cuanto más bajo, más potente el péptido.",
    { x: bx + 0.42, y: CY + 1.56, w: bw - 0.84, h: 1.3, fontSize: CUERPO_G });
  remate(s, "32 µg/mL es el umbral que usa la literatura del área.",
    { y: CY + 3.66, color: HEX.azul });
  notas(s, "Los datos: 8.193 ensayos de DBAASP");
}

// =================================================== 7 · el peptido
{
  const s = hoja("Así es uno de los candidatos: RRRR con cola C14");
  // 2600x1096 px: la relacion es 2,37:1 y hay que respetarla o la molecula
  // sale estirada a lo alto
  s.addImage({ path: path.join(AQUI, "img", "peptido.png"), x: M - 0.1, y: CY + 0.02,
    w: 8.7, h: 3.67, objectName: "peptido RRRR" });
  const bx = M + 8.9, bw = CW - 8.9;
  tarjeta(s, { x: bx, y: CY - 0.12, w: bw, h: 3.7, fill: HEX.tinte, name: "ficha tecnica" });
  let yy = CY + 0.2;
  [["Secuencia", "RRRR"], ["Cola N-terminal", "C14"], ["C-terminal", "amidado"],
   ["Peso molecular", "852"], ["Átomos", "60"], ["Activo contra", "S. epidermidis"],
  ].forEach(([k, v]) => {
    txt(s, k.toUpperCase(), { x: bx + 0.32, y: yy, w: bw - 0.64, h: 0.2, fontSize: 8.5,
      bold: true, color: HEX.apagado, charSpacing: 1.0 });
    txt(s, v, { x: bx + 0.32, y: yy + 0.22, w: bw - 0.64, h: 0.3, fontSize: 14.5,
      bold: true });
    yy += 0.56;
  });
  remate(s, "El esqueleto va estirado de izquierda a derecha; las cuatro ramas verticales son las argininas, con carga positiva.",
    { y: CY + 3.76, color: HEX.azul });
  notas(s, "Así es uno de los candidatos: RRRR con cola C14");
}

// =================================================== 8 · fila != peptido
{
  const s = hoja("Una fila es un ensayo, no un péptido");
  cifras(s, [
    { n: "3.185", lab: "filas en la tabla final", color: HEX.azul },
    { n: "790", lab: "compuestos distintos", color: HEX.coral },
    { n: "≈ 4", lab: "veces que aparece cada compuesto", color: HEX.ambar },
  ], { y: CY, h: 1.95 });
  panel(s, { y: CY + 2.2,
    frase: "Si partís al azar, el mismo péptido queda de los dos lados", fs: 26,
    abajo: "El modelo entrena con él y después lo evalúa contra otra bacteria." });
  remate(s, "Parece un detalle menor y explica la mitad del trabajo.",
    { y: CY + 4.0, color: HEX.coral });
  notas(s, "Una fila es un ensayo, no un péptido");
}

// =================================================== 9 · el embudo
{
  const s = hoja("De 8.193 a 3.185: se va el 61%");
  s.addChart(pres.ChartType.bar, [{
    name: "filas que quedan",
    labels: ["Panel de 9 bacterias", "Sin valores extremos", "Estructura reconstruible",
             "Sin duplicados", "Sin etiquetas indeterminadas", "Base leída"],
    values: [3185, 4888, 4969, 5624, 7823, 8193],
  }], ejes({
    x: M, y: CY - 0.1, w: CW, h: CH + 0.1,
    barDir: "bar", barGapWidthPct: 80,
    showLegend: false,
    chartColors: [HEX.coral, HEX.azul, HEX.azul, HEX.coral, HEX.azul, HEX.azul],
    valAxisHidden: true, valGridLine: { style: "none" },
    dataLabelFormatCode: "#,##0", dataLabelFontSize: 13,
    dataLabelPosition: "ctr", dataLabelColor: HEX.blanco,
    catAxisLabelFontSize: 13.5,
  }));
  notas(s, "De 8.193 a 3.185: se va el 61%");
}

// =================================================== 10 · que es un GLM
{
  const s = hoja("Un GLM son tres piezas");
  const b = fila(3, { y: CY, h: 1.86 });
  bloque(s, b[0], { ficha: 1, color: HEX.azul, titulo: "Aleatorio",
    cuerpo: "La familia de la que viene la respuesta." });
  bloque(s, b[1], { ficha: 2, color: HEX.azul, titulo: "Sistemático",
    cuerpo: "Un predictor lineal, el de siempre." });
  bloque(s, b[2], { ficha: 3, color: HEX.verde, titulo: "Enlace",
    cuerpo: "Conecta la media con ese predictor." });
  formulaCaja(s, "familia", { y: CY + 2.12, w: 5.0, relleno: 0.4 });
  remate(s, "Con respuesta binaria, una recta predice fuera de [0,1] y supone varianza constante. El GLM corrige las dos cosas.",
    { y: CY + 3.9, color: HEX.coral });
  notas(s, "Un GLM son tres piezas");
}

// =================================================== 11 · la logistica es un GLM
{
  const s = hoja("La regresión logística es un GLM");
  let y = CY;
  y += formulaCaja(s, "bernoulli", { y, w: 7.0, relleno: 0.4 }) + 0.3;
  txt(s, "Que es exactamente la forma de la familia, con:", { x: M, y, w: CW,
    h: 0.3, color: HEX.apagado, fontSize: SUB + 1 });
  y += 0.44;
  formula(s, "identifica", { y, w: 5.8 });
  y += altoFormula("identifica", 5.8) + 0.3;
  remate(s, "No es una analogía: es una verificación.", { y, color: HEX.verde });
  remate(s, "El enlace canónico es el logit, y con él la log-verosimilitud es cóncava: hay un solo máximo, si existe.",
    { y: y + 0.96, color: HEX.coral });
  notas(s, "La regresión logística es un GLM");
}

// =================================================== 12 · IRLS
{
  const s = hoja("Se estima con IRLS");
  formulaCaja(s, "irls", { y: CY, w: 4.4, relleno: 0.4 });
  pasos(s, [
    { t: "Pesos", d: "Con la estimación anterior se calculan los pesos W.", color: HEX.azul },
    { t: "Respuesta", d: "Y una respuesta de trabajo z, linealizada.", color: HEX.azul },
    { t: "Resolver", d: "Queda una regresión lineal ponderada. Se repite.", color: HEX.verde },
  ], { y: CY + 1.58, h: 1.9 });
  const b = fila(2, { y: CY + 3.72, h: 1.0, hueco: 0.34 });
  tarjeta(s, { x: b[0].x, y: b[0].y, w: b[0].w, h: b[0].h, fill: HEX.tinte, plana: true });
  s.addText("4", { isTextBox: true, x: b[0].x + 0.34, y: b[0].y + 0.1, w: 0.9, h: 0.8,
    margin: 0, fontSize: 38, bold: true, color: HEX.verde, valign: "middle",
    fontFace: THEME.headFontFace });
  txt(s, "iteraciones hasta converger, en nuestros datos", { x: b[0].x + 1.3,
    y: b[0].y + 0.1, w: b[0].w - 1.6, h: 0.8, valign: "middle", color: HEX.apagado,
    fontSize: SUB + 1 });
  tarjeta(s, { x: b[1].x, y: b[1].y, w: b[1].w, h: b[1].h, fill: HEX.tinte, plana: true });
  txt(s, "Es Newton-Raphson. Con enlace canónico, coincide con el scoring de Fisher.",
    { x: b[1].x + 0.34, y: b[1].y + 0.1, w: b[1].w - 0.68, h: 0.8, valign: "middle",
      fontSize: CUERPO_G });
  notas(s, "Se estima con IRLS");
}

// =================================================== 13 · que te da el GLM
{
  const s = hoja("Qué te da el GLM que un bosque no");
  const b = fila(2, { y: CY, h: 2.4 });
  tarjeta(s, { x: b[0].x, y: b[0].y, w: b[0].w, h: b[0].h, fill: HEX.tinte });
  txt(s, "INTERPRETACIÓN", { x: b[0].x + 0.32, y: b[0].y + 0.3, w: b[0].w - 0.64, h: 0.24,
    fontSize: 10, bold: true, color: HEX.apagado, charSpacing: 1.3 });
  formula(s, "odds", { x: b[0].x + 0.32, y: b[0].y + 0.68, w: 0.38 });
  txt(s, "Cada coeficiente es un odds ratio: por cuánto se multiplica la chance de ser activo cuando ese descriptor sube una unidad.",
    { x: b[0].x + 0.32, y: b[0].y + 1.26, w: b[0].w - 0.64, h: 1.0, fontSize: CUERPO_G });
  tarjeta(s, { x: b[1].x, y: b[1].y, w: b[1].w, h: b[1].h, fill: HEX.tinte });
  txt(s, "INFERENCIA", { x: b[1].x + 0.32, y: b[1].y + 0.3, w: b[1].w - 0.64, h: 0.24,
    fontSize: 10, bold: true, color: HEX.apagado, charSpacing: 1.3 });
  formula(s, "asintotica", { x: b[1].x + 0.32, y: b[1].y + 0.66, w: 2.7 });
  txt(s, "De la teoría asintótica de la familia salen los errores estándar, los intervalos, los test de Wald y la devianza.",
    { x: b[1].x + 0.32, y: b[1].y + 1.26, w: b[1].w - 0.64, h: 1.0, fontSize: CUERPO_G });
  const c = fila(2, { y: CY + 2.72, h: 1.04 });
  [[c[0], "69%", "acierta la logística", HEX.azul],
   [c[1], "82%", "acierta el bosque", HEX.coral]].forEach(([bb, n, l, col]) => {
    tarjeta(s, { x: bb.x, y: bb.y, w: bb.w, h: bb.h, fill: HEX.tinte, plana: true });
    s.addText(n, { isTextBox: true, x: bb.x + 0.34, y: bb.y + 0.1, w: 1.5, h: 0.84,
      margin: 0, fontSize: 36, bold: true, color: col, valign: "middle",
      fontFace: THEME.headFontFace });
    txt(s, l, { x: bb.x + 1.95, y: bb.y + 0.1, w: bb.w - 2.3, h: 0.84, valign: "middle",
      color: HEX.apagado, fontSize: SUB + 1 });
  });
  remate(s, "El bosque predice mejor y no puede decir nada de todo lo de arriba.",
    { y: CY + 4.02, color: HEX.coral });
  notas(s, "Qué te da el GLM que un bosque no");
}

// =================================================== 14 · separacion
{
  const s = hoja("Cuando el máximo no existe: separación");
  txt(s, "Una bacteria que aparece en una sola fila, y en esa fila el péptido dio activo:",
    { x: M, y: CY, w: CW, h: 0.34, fontSize: CUERPO_G + 1 });
  let yy = CY + 0.62;
  [["coeficiente 1", "predice 0,80", "Acertó.", HEX.azul],
   ["coeficiente 5", "predice 0,98", "Mejor.", HEX.ambar],
   ["coeficiente 20", "predice 0,999999", "Mejor todavía.", HEX.coral],
  ].forEach(([a, p, j, col]) => {
    tarjeta(s, { x: M, y: yy, w: CW, h: 0.68, fill: HEX.tinte, plana: true });
    s.addShape("ellipse", { x: M + 0.34, y: yy + 0.26, w: 0.16, h: 0.16,
      fill: { color: col }, line: { width: 0 }, objectName: "punto" });
    txt(s, a, { x: M + 0.7, y: yy, w: 2.6, h: 0.68, valign: "middle", bold: true,
      fontSize: CUERPO_G });
    txt(s, p, { x: M + 3.4, y: yy, w: 2.8, h: 0.68, valign: "middle",
      color: HEX.apagado, fontSize: CUERPO_G });
    txt(s, j, { x: M + 6.3, y: yy, w: 3.2, h: 0.68, valign: "middle", bold: true,
      color: col, fontSize: CUERPO_G });
    yy += 0.78;
  });
  remate(s, "Nada lo frena: el supremo está en el infinito.", { y: yy + 0.1,
    color: HEX.coral });
  remate(s, "El estimador de máxima verosimilitud no existe (Albert y Anderson, 1984).",
    { y: yy + 1.06, color: HEX.ambar });
  notas(s, "Cuando el máximo no existe: separación");
}

// =================================================== 15 · 151 especies
{
  const s = hoja("Con 151 especies el GLM no se podía estimar");
  const rojo = (n) => ({ text: n, color: HEX.coral, bold: true });
  const verde = (n) => ({ text: n, color: HEX.verde, bold: true });
  tabla(s, ["", "151 especies", "9 especies"], [
    ["Especies con una sola fila", rojo("46"), verde("0")],
    ["Especies con una sola clase observada", rojo("93"), verde("0")],
    ["Coeficientes con |β| > 10", rojo("93"), verde("0")],
    ["Probabilidades fuera de [0,001 ; 0,999]", rojo("306"), verde("0")],
    ["Iteraciones hasta converger", { text: "—", color: HEX.apagado }, verde("4")],
    ["Coeficiente más grande", { text: "—", color: HEX.apagado }, verde("4,15")],
  ], { x: M, y: CY + 0.1, w: CW, anchos: [6.47, 2.75, 2.75], rowH: 0.46, fs: 15 });
  remate(s, "En escala logit, |β| > 10 es un odds ratio de 22.000. No es un ejemplo de libro: nos pasó.",
    { y: CY + 3.6, color: HEX.coral });
  notas(s, "Con 151 especies el GLM no se podía estimar");
}

// =================================================== 16 · el bosque no aviso
{
  const s = hoja("El bosque ajustó las 151 sin avisar nada");
  const b = fila(2, { y: CY, h: 2.2 });
  bloque(s, b[0], { titulo: "El GLM se rompió", color: HEX.azul, fill: HEX.tinte,
    cuerpo: "93 coeficientes desbocados y 306 probabilidades pegadas a cero o a uno. Imposible no verlo." });
  bloque(s, b[1], { titulo: "El bosque no chistó", color: HEX.coral, fill: HEX.tinte,
    cuerpo: "Ningún error, ningún aviso. La misma información insuficiente, ahora invisible." });
  remate(s, "Los datos no estaban rotos: el diseño era demasiado ambicioso para los datos.",
    { y: CY + 2.5, color: HEX.ambar });
  remate(s, "El único que avisó fue el GLM. Se rompió, que es la forma más incómoda de avisar.",
    { y: CY + 3.46, color: HEX.verde });
  notas(s, "El bosque ajustó las 151 sin avisar nada");
}

// =================================================== 17 · dos modelos
{
  const s = hoja("Todo se corrió con los dos modelos");
  const b = fila(2, { y: CY, h: 1.6 });
  [[b[0], "Regresión logística", "Bernoulli con enlace logit", HEX.azul, "69%"],
   [b[1], "Random Forest", "300 árboles, sin ajustar", HEX.coral, "82%"],
  ].forEach(([bb, tit, sub, col, acierto]) => {
    tarjeta(s, { x: bb.x, y: bb.y, w: bb.w, h: bb.h, fill: HEX.tinte });
    s.addText(tit, { isTextBox: true, x: bb.x + 0.34, y: bb.y + 0.28, w: bb.w - 2.0,
      h: 0.46, margin: 0, fontSize: 21, bold: true, color: HEX.tinta,
      fontFace: THEME.headFontFace, valign: "middle" });
    txt(s, sub, { x: bb.x + 0.34, y: bb.y + 0.82, w: bb.w - 2.0, h: 0.4,
      color: HEX.apagado, fontSize: SUB + 1 });
    s.addText(acierto, { isTextBox: true, x: bb.x + bb.w - 1.7, y: bb.y + 0.3, w: 1.36,
      h: 1.0, margin: 0, fontSize: 40, bold: true, color: col, align: "right",
      valign: "middle", fontFace: THEME.headFontFace });
  });
  const c = fila(2, { y: CY + 1.92, h: 1.86 });
  bloque(s, c[0], { ficha: 1, color: HEX.azul, titulo: "El conforme es agnóstico",
    cuerpo: "Funciona con cualquier puntaje." });
  bloque(s, c[1], { ficha: 2, color: HEX.coral, titulo: "Incluimos al peor a propósito",
    cuerpo: "Es la propiedad que se pone a prueba." });
  remate(s, "No ajustamos hiperparámetros: medida con anidamiento, la búsqueda mueve el AUC dos milésimas.",
    { y: CY + 3.94, color: HEX.verde });
  notas(s, "Todo se corrió con los dos modelos");
}

// =================================================== 18 · seccion 2
pres.addSection({ title: "Parte 2 · Conforme" });
{
  const s = pres.addSlide({ masterName: "SECCION", sectionTitle: "Parte 2 · Conforme" });
  s.addText("02", { placeholder: "num" });
  s.addText("La predicción conforme", { placeholder: "title" });
  s.addText("Un supuesto, un puntaje, una vara y un teorema que se demuestra contando posiciones",
    { placeholder: "sub" });
  s.addNotes("Separador. Segunda parte: la predicción conforme, el marco teórico.");
}

// =================================================== 19 · 0,9 no es 90%
{
  const s = hoja("“El modelo dice 0,9” no es “hay 90% de chance”",
                 "Parte 2 · Conforme");
  cifras(s, [
    { n: pc(cob[L + "modelo solo"][0]), lab: "acierta de verdad la logística",
      color: HEX.coral, fs: 60 },
    { n: "0,90", lab: "lo que sugieren sus probabilidades", color: HEX.azul, fs: 60 },
  ], { y: CY, h: 2.2 });
  remate(s, "Ninguna de las dos cosas —ajustar bien y estar calibrado— implica la otra.",
    { y: CY + 2.52, color: HEX.ambar });
  remate(s, "La predicción conforme ataca exactamente eso, y sin tocar el modelo.",
    { y: CY + 3.48, color: HEX.verde });
  notas(s, "“El modelo dice 0,9” no es “hay 90% de chance”");
}

// =================================================== 20 · un conjunto
{
  const s = hoja("La idea: un conjunto, no una etiqueta");
  const b = fila(4, { y: CY, h: 2.3, hueco: 0.26 });
  [[b[0], "{activo}", "Se la juega", "Una sola etiqueta.", HEX.verde],
   [b[1], "{inactivo}", "Se la juega", "Lo mismo, del otro lado.", HEX.verde],
   [b[2], "{activo, inactivo}", "“No sé”", "No puede descartar ninguna.", HEX.ambar],
   [b[3], "{ }", "Nada se parece", "No se parece a nada que vi.", HEX.coral],
  ].forEach(([bb, llaves, tit, cuerpo, col]) => {
    tarjeta(s, { x: bb.x, y: bb.y, w: bb.w, h: bb.h, fill: HEX.tinte });
    s.addText(llaves, { isTextBox: true, x: bb.x + 0.24, y: bb.y + 0.28, w: bb.w - 0.48,
      h: 0.56, margin: 0, fontSize: 15, bold: true, color: col, fontFace: "Consolas",
      valign: "middle" });
    s.addText(tit, { isTextBox: true, x: bb.x + 0.24, y: bb.y + 0.94, w: bb.w - 0.48,
      h: 0.42, margin: 0, fontSize: 17, bold: true, color: HEX.tinta,
      fontFace: THEME.headFontFace });
    txt(s, cuerpo, { x: bb.x + 0.24, y: bb.y + 1.42, w: bb.w - 0.48, h: 0.7,
      fontSize: CUERPO_G - 1 });
  });
  remate(s, "La incertidumbre no se comunica con un número al costado: se comunica con el tamaño del conjunto.",
    { y: CY + 2.6, color: HEX.verde });
  remate(s, "Si el método no sabe, te lo dice agrandándolo.", { y: CY + 3.56,
    color: HEX.azul });
  notas(s, "La idea: un conjunto, no una etiqueta");
}

// =================================================== 21 · intercambiabilidad
{
  const s = hoja("Intercambiabilidad: el único supuesto");
  txt(s, "Barajar el orden de los datos no cambia nada. Ninguna observación es especial.",
    { x: M, y: CY - 0.04, w: CW, h: 0.34, fontSize: CUERPO_G + 1 });

  // los mismos cinco casos, en otro orden: el color es la identidad
  const COL = [HEX.azul, HEX.verde, HEX.coral, HEX.ambar, HEX.celeste];
  const BARAJA = [2, 4, 0, 3, 1];
  const d = 0.66, hu = 0.17, grupo = 5 * d + 4 * hu;
  const sep = 1.5, yF = CY + 0.9;
  const x0 = M + (CW - (2 * grupo + sep)) / 2;
  tarjeta(s, { x: M, y: CY + 0.44, w: CW, h: 2.0, fill: HEX.tinte, name: "baraja" });
  [[x0, [0, 1, 2, 3, 4], "los datos como vinieron"],
   [x0 + grupo + sep, BARAJA, "los mismos, barajados"],
  ].forEach(([xg, orden, pie]) => {
    orden.forEach((c, i) => ficha(s, { x: xg + i * (d + hu), y: yF, d,
      texto: c + 1, color: COL[c], fs: 19 }));
    txt(s, pie, { x: xg - 0.3, y: yF + d + 0.26, w: grupo + 0.6, h: 0.3, align: "center",
      fontSize: SUB, color: HEX.apagado });
  });
  s.addText("=", { isTextBox: true, x: x0 + grupo, y: yF - 0.12, w: sep, h: 0.9,
    margin: 0, fontSize: 40, bold: true, color: HEX.tinta, align: "center",
    valign: "middle", fontFace: THEME.headFontFace });
  txt(s, "misma probabilidad", { x: x0 + grupo - 0.4, y: yF + d + 0.26, w: sep + 0.8,
    h: 0.3, align: "center", fontSize: SUB, bold: true, color: HEX.tinta });

  const c = fila(2, { y: CY + 2.64, h: 1.62 });
  bloque(s, c[0], { ficha: 1, color: HEX.azul, titulo: "No es independencia",
    cuerpo: "Es más débil: pueden estar correlacionados." });
  bloque(s, c[1], { ficha: 2, color: HEX.verde, titulo: "Es el único supuesto",
    cuerpo: "El modelo puede ser pésimo e igual vale." });
  notas(s, "Intercambiabilidad: el único supuesto");
}

// =================================================== 22 · el puntaje
{
  const s = hoja("El puntaje de disconformidad");
  panel(s, { y: CY, h: 1.5, arriba: "Para cada caso de calibración, una sola pregunta",
    frase: "“¿Cuánta probabilidad le diste a la etiqueta correcta?”", fs: 24 });
  formula(s, "puntaje", { y: CY + 1.82, w: 2.5 });
  const b = fila(2, { y: CY + 2.6, h: 1.1 });
  [[b[0], "decía 0,95 y era activo", "0,05", "le pegó", HEX.verde],
   [b[1], "decía 0,20 y era activo", "0,80", "le erró feo", HEX.coral],
  ].forEach(([bb, caso, p, j, col]) => {
    tarjeta(s, { x: bb.x, y: bb.y, w: bb.w, h: bb.h, fill: HEX.tinte, plana: true });
    txt(s, caso, { x: bb.x + 0.34, y: bb.y + 0.18, w: bb.w - 0.68, h: 0.3,
      fontSize: SUB, color: HEX.apagado });
    s.addText([{ text: p + "   ", options: { bold: true, color: col, fontSize: 22 } },
               { text: j, options: { color: HEX.tinta, fontSize: 15 } }],
      { isTextBox: true, x: bb.x + 0.34, y: bb.y + 0.52, w: bb.w - 0.68, h: 0.44,
        margin: 0 });
  });
  remate(s, "Solo se calcula donde conocés la verdad: por eso hace falta un conjunto de calibración.",
    { y: CY + 3.92, color: HEX.azul });
  notas(s, "El puntaje de disconformidad");
}

// =================================================== 23 · la vara
{
  const s = hoja("La vara: ordenás los puntajes y cortás");
  txt(s, "Los puntajes de calibración, de menor a mayor. La vara es el que deja el 90% abajo.",
    { x: M, y: CY - 0.04, w: CW, h: 0.34, fontSize: CUERPO_G + 1 });

  // veinte barras crecientes: dieciocho abajo de la vara y dos arriba
  const NB = 20, ab = 0.4, hb = 0.1, corte = 18;
  const ancho = NB * ab + (NB - 1) * hb;
  const xb = M + (CW - ancho) / 2, base = CY + 2.3, alto0 = 0.3, alto1 = 1.45;
  for (let i = 0; i < NB; i++) {
    const h = alto0 + (alto1 - alto0) * i / (NB - 1);
    s.addShape("roundRect", { x: xb + i * (ab + hb), y: base - h, w: ab, h,
      rectRadius: 0.05, fill: { color: i < corte ? HEX.azul : HEX.celeste },
      line: { width: 0 }, objectName: `puntaje ${i + 1}` });
  }
  const xc = xb + corte * (ab + hb) - hb / 2;
  // el guardia rechaza w <= 0, y una vertical de ancho cero lo dispara
  s.addShape("line", { x: xc, y: CY + 0.5, w: 0.01, h: 1.95,
    line: { color: HEX.coral, width: 2, dashType: "dash" }, objectName: "la vara" });
  txt(s, "la vara", { x: xc - 1.3, y: CY + 0.5, w: 1.2, h: 0.3, align: "right",
    fontSize: SUB + 1, bold: true, color: HEX.coral });
  txt(s, "el 90% más bajo", { x: xb, y: base + 0.12, w: xc - xb, h: 0.3,
    align: "center", fontSize: SUB, color: HEX.apagado });
  txt(s, "el 10% más alto", { x: xc, y: base + 0.12, w: xb + ancho - xc + 0.9, h: 0.3,
    align: "center", fontSize: SUB, color: HEX.apagado });

  const c = fila(2, { y: CY + 2.86, h: 1.62 });
  bloque(s, c[0], { ficha: "+1", color: HEX.verde, titulo: "Se cuenta uno de más",
    cuerpo: "El caso nuevo entra en la cuenta." });
  bloque(s, c[1], { ficha: "9", color: HEX.ambar, titulo: "Y hay un piso",
    cuerpo: "Con α = 0,10, hacen falta 9 puntos." });
  notas(s, "La vara: ordenás los puntajes y cortás");
}

// =================================================== 24 · por que funciona
{
  const s = hoja("Por qué funciona: contar posiciones");
  txt(s, "Si los puntajes son intercambiables, el del caso nuevo puede caer en cualquier posición, todas con la misma chance.",
    { x: M, y: CY - 0.04, w: CW, h: 0.34, fontSize: CUERPO_G + 1 });

  // diez ranuras: en nueve la verdad queda adentro del conjunto, en una se escapa
  const NR = 10, ar = 1.04, hr = 0.16;
  const anchoR = NR * ar + (NR - 1) * hr;
  const xr = M + (CW - anchoR) / 2, yr = CY + 0.62;
  for (let i = 0; i < NR; i++) {
    const fuera = i === NR - 1;
    s.addShape("roundRect", { x: xr + i * (ar + hr), y: yr, w: ar, h: 1.22,
      rectRadius: 0.1, fill: { color: fuera ? HEX.coral : HEX.verde },
      line: { width: 0 }, objectName: `posicion ${i + 1}` });
    s.addText(fuera ? "✗" : "✓", { isTextBox: true, x: xr + i * (ar + hr), y: yr,
      w: ar, h: 1.22, margin: 0, fontSize: 30, bold: true, color: HEX.blanco,
      align: "center", valign: "middle" });
  }
  txt(s, "nueve de cada diez: la verdad queda adentro del conjunto",
    { x: xr, y: yr + 1.34, w: anchoR - ar - hr, h: 0.3, align: "center",
      fontSize: SUB + 1, color: HEX.verde, bold: true });
  txt(s, "se escapa", { x: xr + (NR - 1) * (ar + hr) - 0.3, y: yr + 1.34, w: ar + 0.6,
    h: 0.3, align: "center", fontSize: SUB + 1, color: HEX.coral, bold: true });

  const c = fila(2, { y: CY + 2.42, h: 1.66 });
  bloque(s, c[0], { color: HEX.verde, titulo: "La cota de abajo",
    cuerpo: "Pasarse de la vara es que se escape." });
  bloque(s, c[1], { color: HEX.azul, titulo: "La cota de arriba",
    cuerpo: "No sobrecubre: da lo que pediste." });
  remate(s, "Con nuestros 717 casos de calibración, la cobertura queda entre 0,900 y 0,901.",
    { y: CY + 4.3, color: HEX.verde });
  notas(s, "Por qué funciona: contar posiciones");
}

// =================================================== 25 · la vara medida
{
  const s = hoja("La vara sobre nuestros datos: q = 0,683");
  txt(s, "717 puntajes de calibración ordenados de menor a mayor. La posición k = ⌈718 × 0,90⌉ = 647:",
    { x: M, y: CY, w: CW, h: 0.34, fontSize: CUERPO_G + 1 });
  // la tira de puntajes: el que cae en la posicion 647 es la vara
  const tira = ["0,670", "0,681", "0,681", "0,683", "0,690", "0,691", "0,691"];
  const anchoCh = 1.5, huecoCh = 0.22;
  const x0 = M + (CW - (tira.length * anchoCh + (tira.length - 1) * huecoCh)) / 2;
  tira.forEach((v, i) => {
    const esVara = i === 3;
    const x = x0 + i * (anchoCh + huecoCh);
    s.addShape("roundRect", { x, y: CY + 0.66, w: anchoCh, h: 0.82, rectRadius: 0.08,
      fill: { color: esVara ? HEX.azul : HEX.tinte }, line: { width: 0 },
      objectName: `puntaje ${v}` });
    s.addText(v, { isTextBox: true, x, y: CY + 0.66, w: anchoCh, h: 0.82, margin: 0,
      fontSize: esVara ? 20 : 17, bold: esVara, align: "center", valign: "middle",
      color: esVara ? HEX.blanco : HEX.tinta });
    if (esVara)
      s.addText("posición 647", { isTextBox: true, x: x - 0.3, y: CY + 1.54,
        w: anchoCh + 0.6, h: 0.3, margin: 0, fontSize: CHICO + 1, align: "center",
        color: HEX.azul, bold: true });
  });
  const b = fila(2, { y: CY + 2.2, h: 1.46 });
  tarjeta(s, { x: b[0].x, y: b[0].y, w: b[0].w, h: b[0].h, fill: HEX.tinte });
  cifra(s, { x: b[0].x + 0.36, y: b[0].y + 0.22, w: b[0].w - 0.72, num: "0,683", fs: 42,
    hn: 0.68, lab: "la vara", color: HEX.azul, fsl: SUB + 1 });
  tarjeta(s, { x: b[1].x, y: b[1].y, w: b[1].w, h: b[1].h, fill: HEX.tinte });
  cifra(s, { x: b[1].x + 0.36, y: b[1].y + 0.22, w: b[1].w - 0.72, num: "0,317", fs: 42,
    hn: 0.68, lab: "el umbral de probabilidad: 1 − q", color: HEX.verde, fsl: SUB + 1 });
  remate(s, "Los puntajes de alrededor están muy juntos: el cuantil es estable.",
    { y: CY + 3.92, color: HEX.verde });
  notas(s, "La vara sobre nuestros datos: q = 0,683");
}

// =================================================== 26 · una etiqueta entra
{
  const s = hoja("Una etiqueta entra si supera 0,317");
  txt(s, "El conjunto se queda con todas las etiquetas a las que el modelo les dio al menos 0,317.",
    { x: M, y: CY - 0.04, w: CW, h: 0.34, fontSize: CUERPO_G + 1 });
  tabla(s, ["", "P(activo)", "P(inactivo)", "Verdad", "Conjunto"], [
    ["muy seguro", "0,917", "0,083", "activo",
      { text: "{activo}", color: HEX.verde, bold: true }],
    ["y acá también", "0,033", "0,967", "inactivo",
      { text: "{inactivo}", color: HEX.verde, bold: true }],
    ["por cinco milésimas", "0,678", "0,322", "activo",
      { text: "{activo, inactivo}", color: HEX.ambar, bold: true }],
    ["casi no opina", "0,513", "0,487", "activo",
      { text: "{activo, inactivo}", color: HEX.ambar, bold: true }],
  ], { x: M, y: CY + 0.58, w: CW, anchos: [3.17, 1.7, 1.7, 1.7, 3.7], rowH: 0.5,
       fs: 16, alinea: "center" });
  remate(s, "El tercero: 0,322 supera a 0,317 por cinco milésimas, así que inactivo también entra.",
    { y: CY + 3.14, color: HEX.ambar });
  remate(s, "Todos los “no sé” son así: una opinión que no alcanza para descartar la otra.",
    { y: CY + 4.1, color: HEX.azul });
  notas(s, "Una etiqueta entra si supera 0,317");
}

// =================================================== 27 · que quiere decir
{
  const s = hoja("Cuidado con qué quiere decir ese 90%");
  txt(s, "La garantía es marginal: vale en promedio sobre casos nuevos.",
    { x: M, y: CY, w: CW, h: 0.36, fontSize: CUERPO_G + 3, bold: true });
  const b = fila(2, { y: CY + 0.6, h: 2.2 });
  [[b[0], "SÍ", HEX.verde, "“De cada 100 conjuntos, unos 90 contienen la verdad.”",
    "Una afirmación sobre el procedimiento."],
   [b[1], "NO", HEX.coral, "“Este péptido es activo, con 90% de confianza.”",
    "Una afirmación sobre un caso individual."],
  ].forEach(([bb, et, col, frase, nota]) => {
    tarjeta(s, { x: bb.x, y: bb.y, w: bb.w, h: bb.h, fill: HEX.tinte });
    s.addShape("roundRect", { x: bb.x + 0.32, y: bb.y + 0.3, w: 0.66, h: 0.36,
      rectRadius: 0.08, fill: { color: col }, line: { width: 0 },
      objectName: `etiqueta ${et}` });
    s.addText(et, { isTextBox: true, x: bb.x + 0.32, y: bb.y + 0.3, w: 0.66, h: 0.36,
      margin: 0, fontSize: 12.5, bold: true, color: HEX.blanco, align: "center",
      valign: "middle" });
    txt(s, frase, { x: bb.x + 0.32, y: bb.y + 0.84, w: bb.w - 0.64, h: 0.84,
      fontSize: 18, bold: true, fontFace: THEME.headFontFace });
    txt(s, nota, { x: bb.x + 0.32, y: bb.y + 1.74, w: bb.w - 0.64, h: 0.34,
      fontSize: CUERPO_G - 1, color: HEX.apagado });
  });
  remate(s, "Un conjunto {activo} es “este caso cayó del lado donde el método se la juega”.",
    { y: CY + 3.06, color: HEX.verde });
  notas(s, "Cuidado con qué quiere decir ese 90%");
}

// =================================================== 28 · imposibilidad
{
  const s = hoja("La cobertura condicional es imposible");
  txt(s, "Querríamos el 90% para cada x, no en promedio. No se puede.",
    { x: M, y: CY, w: CW, h: 0.34, fontSize: CUERPO_G + 1 });
  panel(s, { y: CY + 0.56, h: 1.86,
    frase: "Sin supuestos de distribución, cualquier método con cobertura condicional válida produce intervalos de longitud infinita.",
    fs: 21, abajo: "Vovk 2012  ·  Lei y Wasserman 2014  ·  Foygel Barber y coautores 2021" });
  remate(s, "No es una limitación del método: es un resultado de imposibilidad sobre el problema.",
    { y: CY + 2.66, color: HEX.coral });
  remate(s, "Lo alcanzable: cobertura por grupos elegidos de antemano. Esa es la idea de Mondrian.",
    { y: CY + 3.62, color: HEX.verde });
  notas(s, "La cobertura condicional es imposible");
}

// =================================================== 29 · Mondrian
{
  const s = hoja("Mondrian: una vara por clase");
  txt(s, "En vez de un solo cuantil sobre toda la calibración, uno por cada clase, calculado solo con sus casos:",
    { x: M, y: CY, w: CW, h: 0.34, fontSize: CUERPO_G + 1 });
  const b = fila(2, { y: CY + 0.6, h: 1.84 });
  [[b[0], "activo", "n = 448", "0,455", HEX.azul, "el modelo acierta más seguido, así que la vara es más exigente"],
   [b[1], "inactivo", "n = 269", "0,222", HEX.ambar, "acá se equivoca más, así que la vara se afloja"],
  ].forEach(([bb, clase, n, umbral, col, nota]) => {
    tarjeta(s, { x: bb.x, y: bb.y, w: bb.w, h: bb.h, fill: HEX.tinte });
    s.addShape("roundRect", { x: bb.x, y: bb.y, w: bb.w, h: 0.62, rectRadius: 0.06,
      fill: { color: col }, line: { width: 0 }, objectName: `clase ${clase}` });
    const sobreClaro = col === HEX.ambar;      // blanco sobre ambar da 2,15:1
    s.addText(clase, { isTextBox: true, x: bb.x + 0.32, y: bb.y, w: bb.w - 2.0, h: 0.62,
      margin: 0, fontSize: 18, bold: true, valign: "middle",
      color: sobreClaro ? HEX.tinta : HEX.blanco, fontFace: THEME.headFontFace });
    s.addText(n, { isTextBox: true, x: bb.x + bb.w - 1.7, y: bb.y, w: 1.38, h: 0.62,
      margin: 0, fontSize: 13.5, align: "right", valign: "middle",
      color: sobreClaro ? HEX.tinta : HEX.blanco });
    s.addText(umbral, { isTextBox: true, x: bb.x + 0.32, y: bb.y + 0.76, w: 1.9, h: 0.6,
      margin: 0, fontSize: 32, bold: true, color: col, valign: "middle",
      fontFace: THEME.headFontFace });
    txt(s, nota, { x: bb.x + 2.3, y: bb.y + 0.76, w: bb.w - 2.62, h: 0.86,
      valign: "middle", fontSize: CUERPO_G - 1, color: HEX.apagado });
  });
  remate(s, "Si a una clase no le alcanzan los datos, la etiqueta entra siempre: es la forma honesta de decir que no alcanza.",
    { y: CY + 2.72, color: HEX.ambar });
  remate(s, "La garantía pasa de ser un promedio a valer dentro de cada clase.",
    { y: CY + 3.68, color: HEX.verde });
  notas(s, "Mondrian: una vara por clase");
}

// =================================================== 30 · la vara injusta
{
  const s = hoja("La vara única era injusta con los inactivos");
  tabla(s, ["Para que entre la etiqueta", "Una sola vara", "Mondrian", ""], [
    ["activo", "0,317", { text: "0,455", color: HEX.azul, bold: true },
      { text: "más exigente", color: HEX.apagado, opts: { align: "left", italic: true } }],
    ["inactivo", "0,317", { text: "0,222", color: HEX.ambar, bold: true },
      { text: "más permisivo", color: HEX.apagado, opts: { align: "left", italic: true } }],
  ], { x: M, y: CY, w: CW, anchos: [3.6, 2.5, 2.5, 3.37], rowH: 0.5, fs: 16,
       alinea: "center" });
  const b = fila(2, { y: CY + 1.72, h: 1.88 });
  bloque(s, b[0], { titulo: "Con una sola vara", color: HEX.coral,
    cuerpo: "Estricta con los inactivos, generosa con los activos." });
  bloque(s, b[1], { titulo: "Con una por clase", color: HEX.verde,
    cuerpo: "Cada vara mide la dificultad de su clase." });
  remate(s, "El promedio salía bien porque una clase compensaba a la otra.",
    { y: CY + 3.72, color: HEX.ambar });
  notas(s, "La vara única era injusta con los inactivos");
}

// =================================================== 31 · seccion 3
pres.addSection({ title: "Parte 3 · Resultados" });
{
  const s = pres.addSlide({ masterName: "SECCION", sectionTitle: "Parte 3 · Resultados" });
  s.addText("03", { placeholder: "num" });
  s.addText("¿Se cumple la garantía?", { placeholder: "title" });
  s.addText("Cuatro escenarios, los dos modelos, 25 particiones cada uno, y tres desvíos que resultaron ser de medición",
    { placeholder: "sub" });
  s.addNotes("Separador. Tercera parte: el experimento y los resultados.");
}

// =================================================== 32 · se parte en tres
{
  const s = hoja("Se parte en tres, no en dos", "Parte 3 · Resultados");
  pasos(s, [
    { t: "52%  entrena", d: "El modelo aprende.", color: HEX.azul },
    { t: "23%  calibra", d: "De acá sale la vara.", color: HEX.verde },
    { t: "25%  prueba", d: "Se verifica la promesa.", color: HEX.coral },
  ], { y: CY + 0.2, h: 1.9 });
  remate(s, "La vara mide cuánto se equivoca el modelo: con datos que ya vio, saldría demasiado corta.",
    { y: CY + 2.46, color: HEX.ambar });
  remate(s, "Ese es el precio estructural: resignás datos que podrías haber usado para entrenar.",
    { y: CY + 3.42, color: HEX.coral });
  notas(s, "Se parte en tres, no en dos");
}

// =================================================== 33 · la escalera
{
  const s = hoja("La escalera: cuatro peldaños");
  const esc = [
    [HEX.azul, "al azar", "¿Funciona con otra fila de esta misma tabla?"],
    [HEX.verde, "por compuesto", "¿Funciona con un péptido que nunca vi?"],
    [HEX.ambar, "por publicación", "¿Y con uno de otro laboratorio, con otras cepas?"],
    [HEX.coral, "+ calibración aparte", "¿Y si además calibro con publicaciones que tampoco vi?"],
  ];
  let yy = CY;
  esc.forEach(([col, nom, preg], i) => {
    tarjeta(s, { x: M, y: yy, w: CW, h: 0.9, fill: HEX.tinte });
    ficha(s, { x: M + 0.32, y: yy + 0.22, texto: i + 1, color: col, d: 0.46 });
    s.addText(nom, { isTextBox: true, x: M + 0.96, y: yy + 0.09, w: 3.3, h: 0.72,
      margin: 0, fontSize: 19, bold: true, color: HEX.tinta, valign: "middle",
      fontFace: THEME.headFontFace });
    txt(s, preg, { x: M + 4.4, y: yy + 0.09, w: CW - 4.72, h: 0.72, valign: "middle",
      color: HEX.apagado, fontSize: CUERPO_G });
    yy += 0.98;
  });
  remate(s, "Cada peldaño pregunta algo más difícil, y se corrió entero con los dos modelos y 25 particiones: 600 resultados.",
    { y: yy + 0.2, color: HEX.verde });
  notas(s, "La escalera: cuatro peldaños");
}

// =================================================== 34 · cada peldano cumple
{
  const s = hoja("Cada peldaño hace lo que promete");
  const ce = (n, bueno) => ({ text: String(n), bold: bueno,
    color: bueno ? HEX.verde : HEX.tinta });
  tabla(s, ["Peldaño", "Compuestos\nentrena ↔ prueba", "Publicaciones\nentrena ↔ prueba",
            "Publicaciones\nentrena ↔ CALIBRA"], [
    ["al azar", ce(444), ce(123), ce(121)],
    ["por compuesto", ce(0, true), ce(71), ce(119)],
    ["por publicación", ce(19), ce(0, true), ce(92)],
    ["+ calibración aparte", ce(19), ce(0, true), ce(0, true)],
  ], { x: M, y: CY, w: CW, anchos: [3.57, 2.8, 2.8, 2.8], rowH: 0.52, fs: 16,
       fsCab: 12.5, alinea: "center" });
  remate(s, "Los peldaños 2 y 3 hacen exactamente lo que dicen: apartan compuestos, después publicaciones.",
    { y: CY + 2.9, color: HEX.verde });
  remate(s, "Pero mirá la última: calibrábamos con publicaciones que el modelo ya conocía.",
    { y: CY + 3.86, color: HEX.coral });
  notas(s, "Cada peldaño hace lo que promete");
}

// =================================================== 35 · cubrir es trivial
{
  const s = hoja("Cubrir el 90% es trivial si contestás siempre “no sé”");
  panel(s, { y: CY, h: 1.6, frase: "Contestar siempre {activo, inactivo} da cobertura 100%",
    fs: 25, abajo: "Cumple la promesa a la perfección y es completamente inútil." });
  const b = fila(2, { y: CY + 1.94, h: 1.84 });
  bloque(s, b[0], { titulo: "La cobertura", color: HEX.verde,
    cuerpo: "Cuántas veces la verdad quedó adentro." });
  bloque(s, b[1], { titulo: "El tamaño del conjunto", color: HEX.coral,
    cuerpo: "Cuántas veces hubo que decir “no sé”." });
  remate(s, "Se leen juntas, siempre. Un 0,90 sin el tamaño al lado es media información.",
    { y: CY + 3.88, color: HEX.azul });
  notas(s, "Cubrir el 90% es trivial si contestás siempre \"no sé\"");
}

// =================================================== 36 · el modelo malo llega
{
  const s = hoja("El modelo malo también llega al 90%");
  txt(s, "Peldaño al azar, donde el supuesto se cumple por construcción.",
    { x: M, y: CY - 0.06, w: CW, h: 0.3, color: HEX.apagado, fontSize: SUB + 1 });
  const et = ["Regresión logística", "Random Forest"];
  s.addChart([
    { type: pres.ChartType.bar, data: [
      { name: "el modelo solo", labels: et,
        values: [cob[L + "modelo solo"][0], cob[R + "modelo solo"][0]] },
      { name: "con predicción conforme", labels: et,
        values: [cob[L + "conforme"][0], cob[R + "conforme"][0]] },
    ] },
    { type: pres.ChartType.line, data: [
      { name: "objetivo 0,90", labels: et, values: [0.9, 0.9] },
    ], options: { chartColors: [HEX.apagado], lineSize: 1.5, lineDash: "dash",
                  showValue: false, lineDataSymbol: "none", dataLabelPosition: "t" } },
  ], ejes({
    x: M, y: CY + 0.34, w: CW, h: CH - 0.34,
    barGapWidthPct: 150, chartColors: [HEX.coral, HEX.verde],
    valAxisMinVal: 0, valAxisMaxVal: 1, valAxisLabelFormatCode: "0%",
    dataLabelFormatCode: "0.0%", dataLabelFontSize: 14,
    dataLabelPosition: "ctr", dataLabelColor: HEX.blanco,
    catAxisLabelFontSize: 14,
  }));
  notas(s, "El modelo malo también llega al 90%");
}

// =================================================== 37 · el precio
{
  const s = hoja("Un modelo peor paga su error en ambigüedad");
  txt(s, "Casos donde el conjunto trae las dos etiquetas, o sea “no sé”.",
    { x: M, y: CY - 0.06, w: CW, h: 0.3, color: HEX.apagado, fontSize: SUB + 1 });
  s.addChart([
    { type: pres.ChartType.bar, data: [
      { name: "Regresión logística", labels: PE, values: nose[L + "conforme"] },
      { name: "Random Forest", labels: PE, values: nose[R + "conforme"] },
    ] },
  ], ejes({
    x: M, y: CY + 0.34, w: CW, h: CH - 0.34,
    barGapWidthPct: 110, chartColors: [HEX.coral, HEX.azul],
    valAxisMinVal: 0, valAxisMaxVal: 0.8, valAxisLabelFormatCode: "0%",
    dataLabelFormatCode: "0%", dataLabelFontSize: 13,
    dataLabelPosition: "ctr", dataLabelColor: HEX.blanco,
    catAxisLabelFontSize: 13.5,
  }));
  notas(s, "Un modelo peor paga su error en ambigüedad");
}

// =================================================== 38 · por clase
{
  const s = hoja("El promedio esconde a la clase minoritaria");
  txt(s, "Random Forest, peldaño por publicación. La cobertura global da 0,837.",
    { x: M, y: CY - 0.06, w: CW, h: 0.3, color: HEX.apagado, fontSize: SUB + 1 });
  const et = ["conforme (una sola vara)", "Mondrian (una vara por clase)"];
  s.addChart([
    { type: pres.ChartType.bar, data: [
      { name: "activo", labels: et, values: [act[R + "conforme"][2], act[R + "Mondrian"][2]] },
      { name: "inactivo", labels: et, values: [ina[R + "conforme"][2], ina[R + "Mondrian"][2]] },
    ] },
    { type: pres.ChartType.line, data: [
      { name: "objetivo 0,90", labels: et, values: [0.9, 0.9] },
    ], options: { chartColors: [HEX.apagado], lineSize: 1.5, lineDash: "dash",
                  showValue: false, lineDataSymbol: "none", dataLabelPosition: "t" } },
  ], ejes({
    x: M, y: CY + 0.34, w: CW, h: CH - 0.34,
    barGapWidthPct: 150, chartColors: [HEX.azul, HEX.ambar],
    valAxisMinVal: 0, valAxisMaxVal: 1, valAxisLabelFormatCode: "0%",
    dataLabelFormatCode: "0.0%", dataLabelFontSize: 14,
    dataLabelPosition: "ctr", dataLabelColor: HEX.blanco,
    catAxisLabelFontSize: 13.5,
  }));
  notas(s, "El promedio esconde a la clase minoritaria");
}

// =================================================== 39 · la caida
{
  const s = hoja("La cobertura se cae de 0,903 a 0,838");
  txt(s, "Cobertura del método conforme a lo largo de la escalera, promedio de 25 particiones.",
    { x: M, y: CY - 0.06, w: CW, h: 0.3, color: HEX.apagado, fontSize: SUB + 1 });
  s.addChart([
    // separadas para mandar una etiqueta arriba y la otra abajo: en "al azar"
    // los dos valores casi coinciden y se pisarian
    { type: pres.ChartType.line, data: [
      { name: "Regresión logística", labels: PE, values: cob[L + "conforme"] },
    ], options: { chartColors: [HEX.coral], lineSize: 2.5, lineDataSymbolSize: 9,
                  dataLabelPosition: "t" } },
    { type: pres.ChartType.line, data: [
      { name: "Random Forest", labels: PE, values: cob[R + "conforme"] },
    ], options: { chartColors: [HEX.azul], lineSize: 2.5, lineDataSymbolSize: 9,
                  dataLabelPosition: "b" } },
    { type: pres.ChartType.line, data: [
      { name: "objetivo 0,90", labels: PE, values: [0.9, 0.9, 0.9, 0.9] },
    ], options: { chartColors: [HEX.apagado], lineSize: 1.5, lineDash: "dash",
                  showValue: false, lineDataSymbol: "none", dataLabelPosition: "t" } },
  ], ejes({
    x: M, y: CY + 0.34, w: CW, h: CH - 0.34,
    valAxisMinVal: 0.8, valAxisMaxVal: 0.95, valAxisLabelFormatCode: "0.00",
    dataLabelFormatCode: "0.000", dataLabelPosition: "t", dataLabelFontSize: 13,
    catAxisLabelFontSize: 13.5,
  }));
  notas(s, "La cobertura se cae de 0,903 a 0,838");
}

// =================================================== 40 · era la calibracion
{
  const s = hoja("El desvío venía de la calibración");
  tabla(s, ["Random Forest, conforme", "Peldaño 3\npor publicación",
            "Peldaño 4\n+ calibración aparte"], [
    ["Error medio en CALIBRACIÓN", { text: "0,257", color: HEX.coral, bold: true },
      { text: "0,393", color: HEX.verde, bold: true }],
    ["Error medio en PRUEBA", "0,387", "0,390"],
    ["La vara que sale de ahí", { text: "0,618", color: HEX.coral },
      { text: "0,700", color: HEX.verde }],
    ["Cobertura", { text: co(cob[R + "conforme"][2]), color: HEX.coral, bold: true },
      { text: co(cob[R + "conforme"][3]), color: HEX.verde, bold: true }],
    ["Precio: casos “no sé”", { text: pc(nose[R + "conforme"][2]), color: HEX.apagado },
      { text: pc(nose[R + "conforme"][3]), color: HEX.apagado }],
  ], { x: M, y: CY, w: CW, anchos: [5.97, 3.0, 3.0], rowH: 0.46, fs: 15,
       fsCab: 12.5, alinea: "center" });
  remate(s, "En el peldaño 3 el error en calibración es un 50% menor que en prueba.",
    { y: CY + 3.08, color: HEX.coral });
  remate(s, "Calibrando con publicaciones que el modelo no vio, la cobertura vuelve a 0,901.",
    { y: CY + 4.16, color: HEX.verde });
  notas(s, "El desvío venía de la calibración");
}

// =================================================== 41 · el decil
{
  const s = hoja("En el decil superior no está garantizada");
  txt(s, "Random Forest con conforme: todos los casos contra el 10% mejor ranqueado.",
    { x: M, y: CY - 0.06, w: CW, h: 0.3, color: HEX.apagado, fontSize: SUB + 1 });
  s.addChart([
    { type: pres.ChartType.bar, data: [
      { name: "todos los casos", labels: PE, values: cob[R + "conforme"] },
      { name: "decil superior", labels: PE, values: dec[R + "conforme"] },
    ] },
    { type: pres.ChartType.line, data: [
      { name: "objetivo 0,90", labels: PE, values: [0.9, 0.9, 0.9, 0.9] },
    ], options: { chartColors: [HEX.apagado], lineSize: 1.5, lineDash: "dash",
                  showValue: false, lineDataSymbol: "none", dataLabelPosition: "t" } },
  ], ejes({
    x: M, y: CY + 0.34, w: CW, h: CH - 0.34,
    barGapWidthPct: 110, chartColors: [HEX.azul, HEX.verde],
    valAxisMinVal: 0, valAxisMaxVal: 1.05, valAxisLabelFormatCode: "0%",
    dataLabelFormatCode: "0.000", dataLabelFontSize: 12.5,
    dataLabelPosition: "ctr", dataLabelColor: HEX.blanco,
    catAxisLabelFontSize: 13.5,
  }));
  notas(s, "En el decil superior no está garantizada");
}

// =================================================== 42 · el mismo error
{
  const s = hoja("El mismo sesgo de selección, tres veces");
  const b = fila(3, { y: CY, h: 2.6 });
  [[HEX.azul, "Hiperparámetros", "búsqueda no anidada",
    "Parecía ganar 2 puntos de AUC. Medida bien, no ganaba nada."],
   [HEX.ambar, "Estandarización", "media y desvío antes de partir",
    "Filtraba la prueba al ajuste. Efecto medido: tercer decimal."],
   [HEX.coral, "Calibración", "calibrar por filas",
    "La vara salía 0,082 corta: la diferencia entre 0,838 y 0,901."],
  ].forEach(([col, tit, err, cuerpo], i) => {
    tarjeta(s, { x: b[i].x, y: b[i].y, w: b[i].w, h: b[i].h, fill: HEX.tinte });
    ficha(s, { x: b[i].x + 0.32, y: b[i].y + 0.3, texto: i + 1, color: col });
    s.addText(tit, { isTextBox: true, x: b[i].x + 0.32, y: b[i].y + 0.94, w: b[i].w - 0.64,
      h: 0.38, margin: 0, fontSize: 19, bold: true, color: HEX.tinta,
      fontFace: THEME.headFontFace });
    txt(s, err, { x: b[i].x + 0.32, y: b[i].y + 1.34, w: b[i].w - 0.64, h: 0.3,
      fontSize: CHICO + 1, italic: true, color: col });
    txt(s, cuerpo, { x: b[i].x + 0.32, y: b[i].y + 1.72, w: b[i].w - 0.64, h: 0.74,
      fontSize: CUERPO_G - 1 });
  });
  remate(s, "En los tres casos, una parte del procedimiento mira datos que después se usan para medirlo.",
    { y: CY + 2.9, color: HEX.coral });
  remate(s, "El mismo problema que el conforme resuelve en el nivel de la predicción.",
    { y: CY + 3.86, color: HEX.verde });
  notas(s, "El mismo sesgo de selección, tres veces");
}

// =================================================== 43 · la variabilidad
{
  const s = hoja("El 97% de la variabilidad viene de cómo se parte");
  const b = fila(2, { y: CY, h: 2.0, hueco: 0.4 });
  tarjeta(s, { x: b[0].x, y: b[0].y, w: b[0].w, h: b[0].h, fill: HEX.tinte });
  cifra(s, { x: b[0].x + 0.36, y: b[0].y + 0.3, w: b[0].w - 0.72, num: "97%", fs: 60,
    lab: "de la varianza la explica la partición, no el azar del bosque",
    color: HEX.azul, fsl: SUB + 1 });
  tabla(s, ["Random Forest, conforme", "Media", "Mín.", "Máx."], [
    ["por publicación", { text: co(cob[R + "conforme"][2]), bold: true },
      co(mn[R + "conforme"][2]), co(mx[R + "conforme"][2])],
    ["+ calibración aparte", { text: co(cob[R + "conforme"][3]), bold: true },
      co(mn[R + "conforme"][3]), co(mx[R + "conforme"][3])],
  ], { x: b[1].x, y: b[1].y, w: b[1].w, anchos: [2.6, 1.08, 1.08, 1.08],
       rowH: 0.5, fs: 14, fsCab: 12, alinea: "center", name: "rangos" });
  txt(s, "Cada escenario se corrió 25 veces, con particiones distintas. Los rangos se pisan.",
    { x: b[1].x, y: b[1].y + 1.58, w: b[1].w, h: 0.42, fontSize: CHICO + 2,
      italic: true, color: HEX.apagado });
  remate(s, "Una sola corrida del peldaño 3 puede dar 0,882 y una del 4 puede dar 0,830.",
    { y: CY + 2.34, color: HEX.coral });
  remate(s, "Si vas a gastar cómputo, gastalo en más particiones.", { y: CY + 3.3,
    color: HEX.verde });
  notas(s, "El 97% de la variabilidad viene de cómo se parte");
}

// =================================================== 44 · que nos llevamos
{
  const s = hoja("Qué nos llevamos");
  let yy = CY;
  [[HEX.verde, "La garantía se verifica",
    "Donde vale la intercambiabilidad, la cobertura observada fue 0,903 contra un 0,90 nominal."],
   [HEX.azul, "La validez no depende del modelo",
    "Con 69% de acierto se alcanza la misma cobertura: el menor desempeño se paga en conjuntos más amplios."],
   [HEX.ambar, "Cada garantía adicional tiene un costo",
    "Pasar de cobertura marginal a cobertura por clase aumenta la proporción de conjuntos ambiguos."],
   [HEX.coral, "Los desvíos provienen del diseño",
    "Los tres apartamientos del 0,90 se explican por fugas en la evaluación, no por el método."],
  ].forEach(([col, tit, cuerpo], i) => {
    tarjeta(s, { x: M, y: yy, w: CW, h: 1.08, fill: HEX.tinte });
    ficha(s, { x: M + 0.32, y: yy + 0.31, texto: i + 1, color: col });
    s.addText(tit, { isTextBox: true, x: M + 0.96, y: yy + 0.14, w: 4.6, h: 0.8,
      margin: 0, fontSize: 16.5, bold: true, color: HEX.tinta, valign: "middle",
      fontFace: THEME.headFontFace, lineSpacingMultiple: 1.0 });
    txt(s, cuerpo, { x: M + 5.76, y: yy + 0.14, w: CW - 6.08, h: 0.8, valign: "middle",
      fontSize: CUERPO_G - 1 });
    yy += 1.18;
  });
  notas(s, "Qué nos llevamos");
}

// =================================================== 45 · cierre
{
  const s = pres.addSlide({ masterName: "CIERRE", sectionTitle: "Parte 3 · Resultados" });
  [2.9, 2.1, 1.3].forEach((d, i) => s.addShape("ellipse", {
    x: 10.9 - d / 2, y: 3.75 - d / 2, w: d, h: d, fill: { type: "none" },
    line: { color: [HEX.verde, HEX.azul, HEX.coral][i], width: 1.5 },
    objectName: `anillo ${i + 1}` }));
  s.addText("Gracias", { placeholder: "title" });
  // La URL va entera y visible porque esto se mira en video, donde nadie puede
  // hacer clic; el hipervinculo es para el .pptx y el PDF.
  s.addText([
    { text: "Código, datos y documentación\n", options: { bold: true, color: "FFFFFF", fontSize: 18, breakLine: true } },
    { text: "github.com/mmfiora/tp-eea-prediccion-conforme\n", options: { color: HEX.verde, fontSize: 18, fontFace: "Consolas", breakLine: true,
        hyperlink: { url: "https://github.com/mmfiora/tp-eea-prediccion-conforme" } } },
    { text: "El experimento completo en R, el notebook con los resultados, el marco teórico con las demostraciones y el pipeline de datos reproducible de punta a punta.\n\n", options: { color: HEX.celeste, fontSize: 15, breakLine: true } },
    { text: "Datos: DBAASP (dbaasp.org), Nucleic Acids Research 49(D1), D288–D297, doi:10.1093/nar/gkaa991", options: { color: HEX.apagado, fontSize: 12,
        hyperlink: { url: "https://doi.org/10.1093/nar/gkaa991" } } },
  ], { placeholder: "sub" });
  s.addNotes("Gracias.\n\nTodo está en el repositorio: el script de R con el experimento completo, el notebook con los resultados y los gráficos, un documento con el marco teórico y las demostraciones, y el pipeline de preparación de datos que va de la base cruda al CSV final.");
}

// ---------------------------------------------------------------- escribir
(async () => {
  const salida = path.join(AQUI, process.env.RANGO ? "trozo.pptx" : "presentacion.pptx");
  await pres.writeFile({ fileName: salida });
  // pptxgenjs no sabe escribir los colores del tema: hasta que corre esto, los
  // colores de esquema resuelven a la paleta de fabrica de Office. Si el modulo
  // no esta, el mazo igual sale bien porque todos los colores van en hexadecimal.
  const temaJs = process.env.APPLY_THEME_JS;
  if (temaJs && !process.env.SIN_TEMA) {
    const { applyTheme } = require(temaJs);
    await applyTheme(salida, B.THEME);
  }
  if (AVISOS.length) {
    console.log(`\n${AVISOS.length} cajas donde el texto puede no entrar:`);
    AVISOS.forEach((a) => console.log("  - " + a));
  } else {
    console.log("sin avisos de desborde");
  }
  console.log("listo:", salida);
})().catch((e) => { console.error("ERROR:", e.message); process.exit(1); });
