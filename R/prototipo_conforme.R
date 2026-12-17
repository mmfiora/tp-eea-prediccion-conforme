# =============================================================================
# TP final EEA - Prototipo
# GLM ordinal vs Random Forest, con y sin prediccion conforme
#
# Objetivo de esta prueba: ver si el GLM de odds proporcionales converge en R,
# si la conforme reproduce los numeros que dio Python, y como queda el codigo.
# =============================================================================

suppressPackageStartupMessages({
  library(MASS)      # polr: modelo de odds proporcionales (GLM ordinal)
  library(ranger)    # random forest
})

# Ruta relativa a la raiz del repositorio: corre el script desde ahi.
CSV   <- "datos/peptidos_mic.csv"
ALPHA <- 0.10       # queremos 90% de cobertura
N_SEM <- 25         # particiones por peldano
CAL   <- 0.30       # del lado de entrenamiento, cuanto va a calibracion

# ----------------------------------------------------------------- datos
d <- read.csv(CSV, stringsAsFactors = FALSE)
d$mic_cat <- factor(d$mic_cat, levels = c("A_le8", "B_8a32", "C_gt32"), ordered = TRUE)

# Descriptores fisicoquimicos: todo lo que no es identificador ni respuesta
desc <- setdiff(names(d), c("especie", "compuesto", "publicacion", "mic_cat"))

# La especie entra como factor, agrupando la cola larga en "otras": son 151
# especies y la mayoria aporta un punado de filas.
top <- names(sort(table(d$especie), decreasing = TRUE))[1:8]
d$sp <- factor(ifelse(d$especie %in% top, d$especie, "otras"))

# Estandarizo los descriptores: polr converge mucho mejor y no cambia el ajuste.
X <- scale(as.matrix(d[, desc]))
X <- cbind(X, model.matrix(~ sp - 1, data = d)[, -1, drop = FALSE])
X <- as.data.frame(X)
names(X) <- make.names(names(X))
y <- d$mic_cat
K <- nlevels(y)

cat(sprintf("%d filas, %d predictores, %d categorias\n", nrow(X), ncol(X), K))
print(table(y))

# ----------------------------------------------------- conjuntos de prediccion
# (a) El modelo solo: agrega categorias de mayor a menor probabilidad hasta
#     acumular 1-alpha. Confia en las probabilidades tal como vienen.
conj_modelo <- function(P, alpha = ALPHA) {
  t(apply(P, 1, function(p) {
    o <- order(p, decreasing = TRUE); s <- 0; keep <- logical(length(p))
    for (j in o) { keep[j] <- TRUE; s <- s + p[j]; if (s >= 1 - alpha) break }
    keep
  }))
}

# (b) Conforme por division. El puntaje de un caso de calibracion es cuanta
#     probabilidad le NEGO el modelo a la categoria verdadera. El umbral es el
#     cuantil (n+1)(1-alpha)/n de esos puntajes.
conj_conforme <- function(P_cal, y_cal, P_test, alpha = ALPHA) {
  s <- 1 - P_cal[cbind(seq_along(y_cal), as.integer(y_cal))]
  n <- length(s)
  q <- sort(s)[min(ceiling((n + 1) * (1 - alpha)), n)]
  P_test >= (1 - q)
}

metricas <- function(S, y_true, top_mask = NULL) {
  if (!is.null(top_mask)) { S <- S[top_mask, , drop = FALSE]; y_true <- y_true[top_mask] }
  hit <- S[cbind(seq_along(y_true), as.integer(y_true))]
  c(cobertura = mean(hit), tamano = mean(rowSums(S)), unico = mean(rowSums(S) == 1))
}

# ----------------------------------------------------------------- escalera
# La calibracion sale SIEMPRE del lado de entrenamiento: es el escenario real,
# calibras con lo que tenes y predecis sobre un grupo que no viste.
particiona <- function(peldano, semilla) {
  set.seed(semilla); n <- nrow(X)
  if (peldano == "al azar") {
    te <- sample(n, round(0.25 * n))
  } else {
    g  <- if (peldano == "por compuesto") d$compuesto else d$publicacion
    gs <- sample(unique(g))
    acum <- cumsum(table(g)[gs]) / n
    te <- which(g %in% gs[acum <= 0.25])
  }
  tr <- setdiff(seq_len(n), te)
  cal <- sample(tr, round(CAL * length(tr)))
  list(tr = setdiff(tr, cal), cal = cal, te = te)
}

res <- list()
for (peldano in c("al azar", "por compuesto", "por publicacion")) {
  for (sem in seq_len(N_SEM)) {
    p <- particiona(peldano, sem)
    if (length(p$te) < 100 || length(p$cal) < 100) next

    dtr <- data.frame(X[p$tr, ], y = y[p$tr])

    # --- GLM ordinal (odds proporcionales) -------------------------------
    P_glm <- tryCatch({
      m <- polr(y ~ ., data = dtr, method = "logistic", Hess = FALSE)
      list(cal = predict(m, X[p$cal, ], type = "probs"),
           te  = predict(m, X[p$te, ],  type = "probs"))
    }, error = function(e) { cat("  polr fallo:", conditionMessage(e), "\n"); NULL })

    # --- Random Forest ----------------------------------------------------
    rf <- ranger(y ~ ., data = dtr, num.trees = 300, min.node.size = 3,
                 probability = TRUE, seed = sem, num.threads = 0)
    P_rf <- list(cal = predict(rf, X[p$cal, ])$predictions,
                 te  = predict(rf, X[p$te, ])$predictions)

    for (nm in c("GLM ordinal", "Random Forest")) {
      P <- if (nm == "GLM ordinal") P_glm else P_rf
      if (is.null(P)) next
      yte <- y[p$te]
      # decil de arriba del ranking: los que se sintetizarian
      top_mask <- P$te[, 1] >= quantile(P$te[, 1], 0.90)

      S_mod <- conj_modelo(P$te)
      S_con <- conj_conforme(P$cal, y[p$cal], P$te)
      res[[length(res) + 1]] <- data.frame(
        peldano = peldano, semilla = sem, modelo = nm, metodo = "modelo solo",
        t(metricas(S_mod, yte)), cob_top = metricas(S_mod, yte, top_mask)[["cobertura"]])
      res[[length(res) + 1]] <- data.frame(
        peldano = peldano, semilla = sem, modelo = nm, metodo = "conforme",
        t(metricas(S_con, yte)), cob_top = metricas(S_con, yte, top_mask)[["cobertura"]])
    }
  }
  cat("  listo:", peldano, "\n")
}

res <- do.call(rbind, res)

# ----------------------------------------------------------------- salida
ee <- function(v) sd(v) / sqrt(length(v))   # error estandar entre particiones
tab <- do.call(rbind, by(res, list(res$peldano, res$modelo, res$metodo), function(z)
  data.frame(peldano = z$peldano[1], modelo = z$modelo[1], metodo = z$metodo[1],
             cobertura = mean(z$cobertura), ee_cob = ee(z$cobertura),
             tamano = mean(z$tamano), unico = mean(z$unico),
             cob_top = mean(z$cob_top), ee_top = ee(z$cob_top))))
tab <- tab[order(match(tab$peldano, c("al azar", "por compuesto", "por publicacion")),
                 tab$modelo, tab$metodo), ]
cat(sprintf("\n%s\nOBJETIVO %.0f%%   %d particiones   (ee = error estandar entre particiones)\n%s\n",
            strrep("=", 92), 100 * (1 - ALPHA), N_SEM, strrep("=", 92)))
print(tab, row.names = FALSE, digits = 3)
cat("\ncob_top = cobertura en el decil de arriba del ranking\n")
saveRDS(res, "datos/resultados_R.rds")
