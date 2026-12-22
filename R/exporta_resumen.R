res <- readRDS("datos/resultados_R.rds")
ee  <- function(v) sd(v)/sqrt(length(v))
agg <- do.call(rbind, by(res, list(res$peldano, res$modelo, res$metodo), function(z)
  data.frame(peldano = z$peldano[1], modelo = z$modelo[1], metodo = z$metodo[1],
             cobertura = mean(z$cobertura), ee = ee(z$cobertura),
             cob_activo = mean(z$cob_activo), cob_inactivo = mean(z$cob_inactivo),
             no_se = mean(z$no_se), unico = mean(z$unico), cob_top = mean(z$cob_top),
             min = min(z$cobertura), max = max(z$cobertura))))
PELD <- c("al azar","por compuesto","por publicacion","por publicacion, cal. aparte")
v <- function(pe, mo, me, col) {
  r <- agg[agg$peldano == pe & agg$modelo == mo & agg$metodo == me, col]
  # 6 decimales, no 4: con 4, un valor terminado en 5 lo vuelve a redondear
  # quien lo lea (PowerPoint, el README) y el resultado se corre un milesimo.
  if (length(r) == 0) NA else round(unname(r), 6)
}
sal <- list(
  peldanos = c("al azar","por compuesto","por publicacion","pub. + cal. aparte"),
  metodos  = c("modelo solo","conforme","Mondrian"),
  modelos  = c("Logistica","Random Forest"))
for (col in c("cobertura","cob_activo","cob_inactivo","no_se","unico","cob_top","ee","min","max")) {
  m <- list()
  for (mo in c("Logistica","Random Forest"))
    for (me in c("modelo solo","conforme","Mondrian"))
      m[[paste(mo, me, sep = "|")]] <- sapply(PELD, function(pe) v(pe, mo, me, col),
                                              USE.NAMES = FALSE)
  sal[[col]] <- m
}
sal$n_filas <- nrow(res)
con <- file("datos/resumen.json", "w", encoding = "UTF-8")
writeLines(jsonlite::toJSON(sal, auto_unbox = TRUE, digits = 7, pretty = TRUE), con)
close(con)
cat("resumen.json escrito:", nrow(res), "filas agregadas en", nrow(agg), "combinaciones\n")
