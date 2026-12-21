# =============================================================================
# TP final EEA -- respaldo de las cifras que aparecen en las diapositivas
#
# prototipo_conforme.R guarda cobertura, tamano y companía en
# datos/resultados_R.rds, pero tres numeros del deck no salian de ningun lado:
#
#   (a) la tabla de la diapositiva "El desvio venia de la calibracion":
#       el error medio del modelo en calibracion y en prueba, por peldano
#       (0,257 / 0,387 en el peldano 3 y 0,393 / 0,390 en el cuarto)
#   (b) las varas de esos dos peldanos (0,618 y 0,700)
#   (c) el 97% de la varianza de la cobertura que se explica por la particion
#   (f) la vara unica y las varas por clase de Mondrian, en los cuatro peldanos,
#       que son los umbrales que muestran las diapositivas del metodo
#
# y dos que agregamos despues de la revision interna:
#
#   (d) el bosque mejora en las 25 de 25 particiones al calibrar aparte
#   (e) entre el peldano 3 y el 4 los entrenamientos comparten el 72% de las filas
#
# Este script los recalcula y los deja en datos/cifras_del_deck.json.
#
# No duplica el pipeline: evalua los mismos trozos de prototipo_conforme.R,
# identificados por sus marcas "## ---- nombre ----", de modo que particiona(),
# cuantil(), conj_conforme() y estandariza() son literalmente el mismo codigo.
#
# Correr con:  source("R/cifras_del_deck.R")
# =============================================================================

## ---- trozos ----
# Devuelve el texto de un trozo de un script marcado con "## ---- nombre ----".
# El trozo llega hasta la marca siguiente o hasta el final del archivo.
trozos <- function(archivo, nombres) {
  lineas <- readLines(archivo, warn = FALSE)
  marca  <- grep("^## ---- .+ ----\\s*$", lineas)
  if (!length(marca)) stop("ese archivo no tiene marcas de trozo", call. = FALSE)
  etiq <- sub("^## ---- (.+) ----\\s*$", "\\1", lineas[marca])
  fin  <- c(marca[-1] - 1L, length(lineas))
  falta <- setdiff(nombres, etiq)
  if (length(falta)) {
    stop("no encuentro el trozo: ", paste(falta, collapse = ", "), call. = FALSE)
  }
  # en el orden del archivo, no en el del pedido: las definiciones dependen
  # unas de otras
  orden <- which(etiq %in% nombres)
  unlist(lapply(orden, function(i) lineas[marca[i]:fin[i]]))
}

aqui <- tryCatch({
  arg <- grep("^--file=", commandArgs(FALSE), value = TRUE)
  if (length(arg)) dirname(normalizePath(sub("^--file=", "", arg[1]))) else getwd()
}, error = function(e) getwd())

PRINCIPAL <- c("R/prototipo_conforme.R", "prototipo_conforme.R",
               file.path(aqui, "prototipo_conforme.R"))
PRINCIPAL <- PRINCIPAL[file.exists(PRINCIPAL)][1]
if (is.na(PRINCIPAL)) stop("No encuentro R/prototipo_conforme.R", call. = FALSE)

cat("reusando trozos de", PRINCIPAL, "\n")
eval(parse(text = trozos(PRINCIPAL,
  c("preparacion", "busca-csv", "datos", "estandariza",
    "cuantil", "metodo-conforme", "metodo-mondrian", "metricas", "particiona"))),
  envir = globalenv())

SALIDA <- file.path(dirname(dirname(normalizePath(CSV))), "datos")
P1 <- "al azar"
P2 <- "por compuesto"
P3 <- "por publicacion"
P4 <- CAL_GRUPO
PELDANOS <- c(P1, P2, P3, P4)
cifras <- list()

# ============================================================== (e) el solape
# Lo mas barato primero, porque no necesita ajustar ningun modelo: cuanto
# comparten los entrenamientos del peldano 3 y del 4 para una misma semilla.
## ---- solape ----
cat("\n== entrenamiento compartido entre el peldano 3 y el 4 ==\n")
sol <- do.call(rbind, lapply(seq_len(N_SEM), function(s) {
  a <- particiona(P3, s); b <- particiona(P4, s)
  data.frame(
    sem        = s,
    te_igual   = identical(sort(a$te), sort(b$te)),
    tr_p3      = length(a$tr),
    tr_p4      = length(b$tr),
    pubs_p3    = length(unique(d$publicacion[a$tr])),
    pubs_p4    = length(unique(d$publicacion[b$tr])),
    compartido = length(intersect(a$tr, b$tr)))
}))
sol$frac <- sol$compartido / sol$tr_p3

cat(sprintf("  prueba identica en %d de %d semillas\n", sum(sol$te_igual), N_SEM))
cat(sprintf("  entrenamiento p3: %.0f filas de %.1f publicaciones\n",
            mean(sol$tr_p3), mean(sol$pubs_p3)))
cat(sprintf("  entrenamiento p4: %.0f filas de %.1f publicaciones\n",
            mean(sol$tr_p4), mean(sol$pubs_p4)))
cat(sprintf("  filas compartidas: %.0f%%\n", 100 * mean(sol$frac)))

cifras$solape <- list(
  prueba_identica = sum(sol$te_igual), semillas = N_SEM,
  tr_filas_p3 = mean(sol$tr_p3), tr_filas_p4 = mean(sol$tr_p4),
  tr_pubs_p3 = mean(sol$pubs_p3), tr_pubs_p4 = mean(sol$pubs_p4),
  frac_compartida = mean(sol$frac))

# ===================================================== (d) comparacion pareada
# Sale del rds que ya dejo el script principal, sin recalcular nada. Es legitimo
# parear porque, como acaba de verificar el bloque anterior, para una misma
# semilla el conjunto de prueba es el mismo en los dos peldanos.
## ---- pareado ----
RDS <- file.path(SALIDA, "resultados_R.rds")
if (file.exists(RDS)) {
  cat("\n== mejora pareada del bosque al calibrar aparte (conforme) ==\n")
  res <- readRDS(RDS)
  sub <- function(p) {
    z <- subset(res, modelo == "Random Forest" & metodo == "conforme" & peldano == p)
    z[order(z$semilla), ]
  }
  a <- sub(P3); b <- sub(P4)
  com <- intersect(a$semilla, b$semilla)
  a <- a[a$semilla %in% com, ]; b <- b[b$semilla %in% com, ]
  dif <- b$cobertura - a$cobertura
  cat(sprintf("  mejora en %d de %d particiones\n", sum(dif > 0), length(dif)))
  cat(sprintf("  minima %.4f | media %.4f | maxima %.4f\n",
              min(dif), mean(dif), max(dif)))
  cifras$pareado <- list(
    mejoran = sum(dif > 0), empatan = sum(dif == 0), empeoran = sum(dif < 0),
    n = length(dif), min = min(dif), media = mean(dif), max = max(dif),
    rango_p3 = range(a$cobertura), rango_p4 = range(b$cobertura))
} else {
  cat("\n(sin", RDS, ": la comparacion pareada se saltea)\n")
}

# =========================================== (a) y (b) error de ajuste y varas
# El "error medio" de la tabla es el puntaje de disconformidad promedio, es
# decir cuanta probabilidad le nego el modelo a la etiqueta verdadera. La vara
# es el cuantil conforme de esos mismos puntajes del lado de calibracion.
## ---- error-y-vara ----
err <- function(P, yy) mean(1 - P[cbind(seq_along(yy), as.integer(yy))])

una_corrida <- function(peldano, sem) {
  p  <- particiona(peldano, sem)
  if (length(p$te) < 100 || length(p$cal) < 100) return(NULL)
  Xs <- estandariza(X, p$tr)
  yc <- y[p$cal]; yt <- y[p$te]
  do.call(rbind, lapply(seq_len(N_BOSQ), function(sb) {
    rf <- ranger(y ~ ., data = cbind(Xs[p$tr, ], y = y[p$tr]), num.trees = 300,
                 min.node.size = 3, probability = TRUE, seed = 1000 * sem + sb,
                 num.threads = 0)
    Pc <- predict(rf, Xs[p$cal, ])$predictions
    Pt <- predict(rf, Xs[p$te, ])$predictions
    # la vara por clase de Mondrian, igual que conj_mondrian(): el cuantil se
    # calcula solo con los casos de esa clase, y el umbral es 1 - q
    por_clase <- vapply(seq_len(ncol(Pc)), function(k)
      cuantil(1 - Pc[as.integer(yc) == k, k]), numeric(1))
    n_clase <- as.integer(table(factor(as.integer(yc), levels = seq_len(ncol(Pc)))))
    data.frame(peldano = peldano, semilla = sem, bosque = sb,
               err_cal = err(Pc, yc), err_te = err(Pt, yt),
               vara = cuantil(1 - Pc[cbind(seq_along(yc), as.integer(yc))]),
               cobertura = metricas(conj_conforme(Pc, yc, Pt), yt)[["cobertura"]],
               q_activo = por_clase[1], q_inactivo = por_clase[2],
               n_cal = length(p$cal), n_activo = n_clase[1], n_inactivo = n_clase[2])
  }))
}

cat("\n== error de ajuste y vara, por peldano (Random Forest) ==\n")
cat("   (", N_SEM, "particiones x", N_BOSQ, "bosques x", length(PELDANOS),
    "peldanos; tarda un rato )\n")
grilla <- list()
for (peldano in PELDANOS) {
  for (sem in seq_len(N_SEM)) {
    g <- una_corrida(peldano, sem)
    if (!is.null(g)) grilla[[length(grilla) + 1]] <- g
  }
  cat("  listo:", peldano, "\n")
}
grilla <- do.call(rbind, grilla)

tab <- do.call(rbind, by(grilla, grilla$peldano, function(z) data.frame(
  peldano = z$peldano[1], err_cal = mean(z$err_cal), err_te = mean(z$err_te),
  vara = mean(z$vara), cobertura = mean(z$cobertura))))
tab <- tab[match(c(P3, P4), tab$peldano), ]   # el argumento vive en estos dos
print(tab, row.names = FALSE, digits = 4)

cifras$tabla_calibracion <- lapply(split(tab, tab$peldano), function(z) list(
  err_cal = z$err_cal, err_te = z$err_te, vara = z$vara, cobertura = z$cobertura))

# ========================================= (f) las varas, en los cuatro peldanos
# Las diapositivas del metodo muestran la vara unica y, al lado, las dos de
# Mondrian. Lo que se ve en pantalla es el UMBRAL de probabilidad, 1 - q: el
# conjunto admite la etiqueta k cuando la probabilidad que le da el modelo lo
# supera. Una vara mas alta es mas exigente.
## ---- varas ----
cat("\n== la vara unica y las dos de Mondrian, por peldano ==\n")
cat("   (en umbral de probabilidad, 1 - q)\n")
cifras$varas <- list()
for (pel in PELDANOS) {
  z <- grilla[grilla$peldano == pel, ]
  u  <- 1 - mean(z$vara)
  ua <- 1 - mean(z$q_activo); ui <- 1 - mean(z$q_inactivo)
  cat(sprintf("  %-28s n_cal = %.0f (%.0f act / %.0f ina) | unica %.3f | Mondrian: act %.3f, ina %.3f\n",
              pel, mean(z$n_cal), mean(z$n_activo), mean(z$n_inactivo), u, ua, ui))
  cifras$varas[[pel]] <- list(
    n_cal = mean(z$n_cal), n_activo = mean(z$n_activo), n_inactivo = mean(z$n_inactivo),
    q_unica = mean(z$vara), umbral_unico = u,
    umbral_activo = ua, umbral_inactivo = ui)
}

# ============================================== (c) de donde viene la varianza
# Dos fuentes de azar: como se parte la tabla y la semilla interna del bosque.
# Con la grilla completa de particiones x bosques se separan las dos:
#   dentro  = varianza entre bosques, promediada sobre particiones
#   entre   = varianza de las medias por particion, descontando dentro/N_BOSQ
## ---- varianza ----
cat("\n== de donde viene la variabilidad de la cobertura ==\n")
cifras$varianza <- list()
for (pel in c(P3, P4)) {
  z <- grilla[grilla$peldano == pel, ]
  por_part <- tapply(z$cobertura, z$semilla, mean)
  v_dentro <- mean(tapply(z$cobertura, z$semilla, var))
  v_entre  <- max(0, var(por_part) - v_dentro / N_BOSQ)
  frac     <- v_entre / (v_entre + v_dentro)
  # "se desplaza N puntos": recorrido en puntos porcentuales
  r_bosque <- mean(tapply(z$cobertura, z$semilla, function(v) diff(range(v))))
  r_part   <- diff(range(por_part))
  cat(sprintf("  %-28s particion %4.1f%% de la varianza | recorrido: bosque %.1f pts, particion %.1f pts\n",
              pel, 100 * frac, 100 * r_bosque, 100 * r_part))
  cifras$varianza[[pel]] <- list(
    frac_particion = frac, var_entre = v_entre, var_dentro = v_dentro,
    recorrido_bosque = r_bosque, recorrido_particion = r_part)
}

# ===================================================================== salida
## ---- escribe ----
escalar <- function(v) {
  if (is.logical(v)) tolower(as.character(v))
  else if (is.character(v)) paste0('"', v, '"')
  else format(round(v, 6), scientific = FALSE, trim = TRUE)
}
json <- function(x, ind = 0) {
  pad <- strrep("  ", ind)
  if (is.list(x)) {
    if (!length(x)) return("{}")
    piezas <- vapply(seq_along(x), function(i)
      sprintf('%s  "%s": %s', pad, names(x)[i], json(x[[i]], ind + 1)), "")
    paste0("{\n", paste(piezas, collapse = ",\n"), "\n", pad, "}")
  } else if (length(x) == 1) {
    escalar(unname(x))
  } else {
    paste0("[", paste(vapply(unname(x), escalar, ""), collapse = ", "), "]")
  }
}

destino <- file.path(SALIDA, "cifras_del_deck.json")
writeLines(json(cifras), destino)
cat("\nescrito:", destino, "\n")
