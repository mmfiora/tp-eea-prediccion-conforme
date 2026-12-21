# =============================================================================
# TP final EEA
# Regresion logistica vs Random Forest, con y sin prediccion conforme
#
# Pregunta: la prediccion conforme promete que la etiqueta verdadera va a estar
# adentro del conjunto el 90% de las veces. Es una promesa PROMEDIO, no sobre una
# prediccion individual. Se cumple ese promedio? Se cumple adentro de cada clase?
# Y se cumple entre los candidatos que el modelo ranquea mas arriba, que son los
# unicos que uno sintetizaria?
#
# Correr con:  source("R/prototipo_conforme.R")
# Da igual desde que carpeta: el script busca solo el CSV.
# =============================================================================

## ---- preparacion ----
if (!requireNamespace("ranger", quietly = TRUE)) {
  stop("Falta el paquete ranger. Instalalo con:  install.packages(\"ranger\")",
       call. = FALSE)
}
suppressPackageStartupMessages({
  library(ranger)    # random forest
})

ALPHA <- 0.10       # queremos 90% de cobertura
N_SEM <- 25         # primigenias: particiones por peldano
N_BOSQ<- 10         # semillero: bosques por primigenia
CAL   <- 0.30       # del lado de entrenamiento, cuanto va a calibracion

# Busca datos/peptidos_mic.csv sin depender del directorio de trabajo. Hace falta
# porque RStudio no siempre lo deja en la raiz del repositorio: con el archivo
# abierto y apretando Source, suele quedar parado en R/.
## ---- busca-csv ----
busca_csv <- function() {
  cand <- c("datos/peptidos_mic.csv", "../datos/peptidos_mic.csv")
  arg <- grep("^--file=", commandArgs(FALSE), value = TRUE)   # si corre con Rscript
  if (length(arg)) {
    aqui <- dirname(normalizePath(sub("^--file=", "", arg[1]), mustWork = FALSE))
    cand <- c(cand, file.path(dirname(aqui), "datos", "peptidos_mic.csv"))
  }
  hay <- cand[file.exists(cand)]
  if (!length(hay)) {
    stop("No encuentro datos/peptidos_mic.csv.\n",
         "  Estoy parado en: ", getwd(), "\n",
         "  Abri el repositorio como proyecto en RStudio, o corre antes:\n",
         "    setwd(\"<la carpeta del repositorio>\")",
         call. = FALSE)
  }
  hay[1]
}

CSV <- busca_csv()
SALIDA <- file.path(dirname(dirname(normalizePath(CSV))), "datos")

# ================================================================= datos
## ---- datos ----
d <- read.csv(CSV, stringsAsFactors = FALSE)
# "activo" primero: asi la columna 1 de las probabilidades es P(activo), que es
# por la que se ordena el ranking de candidatos.
d$actividad <- factor(d$actividad, levels = c("activo", "inactivo"))

# Descriptores fisicoquimicos: todo lo que no es identificador ni respuesta.
desc <- setdiff(names(d), c("especie", "compuesto", "publicacion", "actividad"))

# La especie entra como factor con los nueve niveles del panel. El CSV ya viene
# recortado a esas nueve bacterias, que son contra las que se decide un candidato;
# el recorte se hace en preparacion/exporta_csv.py y no aca.
d$sp <- factor(d$especie)

# La matriz entra SIN estandarizar. La media y el desvio se calculan mas tarde,
# adentro de cada particion y solo con el entrenamiento: estandarizar sobre la
# tabla entera filtra los momentos marginales de la prueba al ajuste.
X <- as.data.frame(cbind(as.matrix(d[, desc]),
                         model.matrix(~ sp - 1, data = d)[, -1, drop = FALSE]))
names(X) <- make.names(names(X))
DESC <- names(X)[seq_along(desc)]   # las columnas que se estandarizan
y   <- d$actividad
y01 <- as.integer(y == "activo")

## ---- estandariza ----
# Centra y escala los descriptores con la media y el desvio DEL ENTRENAMIENTO, y
# aplica esos mismos numeros a calibracion y prueba. Ayuda a que la logistica
# converja; al bosque le da igual, porque los arboles no miran la escala.
estandariza <- function(Z, idx_tr) {
  m <- colMeans(Z[idx_tr, DESC, drop = FALSE])
  s <- apply(Z[idx_tr, DESC, drop = FALSE], 2, sd)
  s[!is.finite(s) | s == 0] <- 1
  Z[, DESC] <- sweep(sweep(Z[, DESC, drop = FALSE], 2, m, "-"), 2, s, "/")
  Z
}

cat(sprintf("%d filas | %d predictores | %d compuestos | %d publicaciones\n",
            nrow(X), ncol(X), length(unique(d$compuesto)), length(unique(d$publicacion))))
print(table(y))

# ===================================================================== metodos
# Las tres formas de pasar de probabilidades a una decision.

# (a) El modelo solo: se queda con la clase mas probable. Es lo que se hace
#     siempre, y no viene con ninguna promesa sobre la tasa de error.
## ---- metodo-modelo ----
conj_modelo <- function(P) {
  S <- matrix(FALSE, nrow(P), ncol(P), dimnames = dimnames(P))
  S[cbind(seq_len(nrow(P)), max.col(P))] <- TRUE
  S
}

# El cuantil conforme: el valor que deja (1-alpha) de los puntajes por debajo.
# El +1 del numerador es lo que hace valida la garantia con muestra finita.
## ---- cuantil ----
cuantil <- function(s) {
  n <- length(s)
  if (n == 0) return(NA_real_)
  k <- ceiling((n + 1) * (1 - ALPHA))
  if (k > n) NA_real_ else sort(s)[k]
}

# (b) Conforme por division. El puntaje de un caso de calibracion es cuanta
#     probabilidad le NEGO el modelo a la etiqueta verdadera: si le erro feo,
#     el puntaje es alto. La vara sale del cuantil de esos puntajes.
## ---- metodo-conforme ----
conj_conforme <- function(P_cal, y_cal, P_te) {
  q <- cuantil(1 - P_cal[cbind(seq_along(y_cal), as.integer(y_cal))])
  P_te >= (1 - q)
}

# (c) Mondrian: una vara por clase, calculada solo con los casos de ESA clase.
#     Corrige el desbalance -- con una vara sola, la clase mayoritaria se lleva
#     puesta a la otra -- y garantiza el 90% dentro de cada clase, no en promedio.
## ---- metodo-mondrian ----
conj_mondrian <- function(P_cal, y_cal, P_te) {
  S <- matrix(FALSE, nrow(P_te), ncol(P_te), dimnames = dimnames(P_te))
  for (k in seq_len(ncol(P_te))) {
    m <- as.integer(y_cal) == k
    q <- cuantil(1 - P_cal[m, k])
    # Sin casos suficientes no hay vara: la etiqueta entra siempre, que es la
    # forma correcta de decir "no me alcanza para descartarla".
    S[, k] <- if (is.na(q)) TRUE else P_te[, k] >= (1 - q)
  }
  S
}

# =============================================================== las metricas
# cobertura: cuantas veces la verdad quedo adentro del conjunto. Es la promesa.
# tamano:    cuantas etiquetas trae. En binario 1 es una respuesta, 2 es "no se",
#            0 es "este caso no se parece a nada de lo que vi".
# Las dos se leen juntas: cubrir el 90% es trivial si contestas siempre "no se".
## ---- metricas ----
metricas <- function(S, y_true, m = NULL) {
  if (!is.null(m)) { S <- S[m, , drop = FALSE]; y_true <- y_true[m] }
  tam <- rowSums(S)
  cub <- S[cbind(seq_along(y_true), as.integer(y_true))]
  # La cobertura global puede cumplirse tapando a una clase con la otra, asi que
  # se mide tambien adentro de cada clase. Es lo que Mondrian promete y lo que la
  # cobertura global no deja ver.
  por_clase <- function(k) if (any(y_true == k)) mean(cub[y_true == k]) else NA_real_
  c(cobertura = mean(cub),
    cob_activo = por_clase("activo"), cob_inactivo = por_clase("inactivo"),
    tamano = mean(tam), unico = mean(tam == 1),
    no_se = mean(tam == 2), vacio = mean(tam == 0))
}

# ==================================================================== escalera
# Los tres primeros peldanos rompen cada vez un poco mas la intercambiabilidad,
# que es el supuesto del que depende la garantia conforme, y el cuarto repara la
# calibracion:
#   al azar         -- calibracion y prueba salen del mismo monton
#   por compuesto   -- los peptidos de prueba no estuvieron en entrenamiento
#   por publicacion -- ademas vienen de otro laboratorio, con otro medio y otras cepas
#   + cal. aparte   -- ademas la calibracion sale de publicaciones que el modelo
#                      tampoco vio
#
# En los tres primeros la calibracion se sortea por filas del lado de
# entrenamiento, que es lo que uno hace por defecto. El cuarto muestra que eso
# era justamente el problema: esas filas vienen de publicaciones que el modelo ya
# habia visto, asi que los puntajes salen optimistas y la vara queda corta.
# Apartando publicaciones enteras para calibrar, la cobertura del bosque en el
# peldano por publicacion vuelve de 0.838 a 0.900.
## ---- particiona ----
CAL_GRUPO <- "por publicacion, cal. aparte"

particiona <- function(peldano, semilla) {
  set.seed(semilla); n <- nrow(X)
  g <- switch(peldano, "al azar" = NULL, "por compuesto" = d$compuesto, d$publicacion)

  if (is.null(g)) {
    te  <- sample(n, round(0.25 * n))
    tr  <- setdiff(seq_len(n), te)
    cal <- sample(tr, round(CAL * length(tr)))
    return(list(tr = setdiff(tr, cal), cal = cal, te = te))
  }

  gs    <- sample(unique(g))
  acum  <- cumsum(table(g)[gs]) / n
  te    <- which(g %in% gs[acum <= 0.25])
  resto <- gs[acum > 0.25]
  tr    <- setdiff(seq_len(n), te)

  cal <- if (peldano == CAL_GRUPO) {
    # La calibracion sale de publicaciones que el modelo tampoco vio. Asi los
    # puntajes de calibracion dejan de ser optimistas: en los otros peldanos la
    # calibracion comparte publicaciones con el entrenamiento, y entonces la vara
    # sale mas corta de lo que corresponde al caso nuevo.
    acum2 <- cumsum(table(g)[resto]) / length(tr)
    which(g %in% resto[acum2 <= CAL])
  } else {
    sample(tr, round(CAL * length(tr)))
  }
  list(tr = setdiff(tr, cal), cal = cal, te = te)
}

## ---- experimento ----
res <- list()
PELDANOS <- c("al azar", "por compuesto", "por publicacion", CAL_GRUPO)

METODOS <- c("modelo solo", "conforme", "Mondrian")

# Aplica las tres formas de decidir a un mismo juego de probabilidades y
# devuelve las metricas de cada una.
mide <- function(P, y_cal, y_te) {
  # el decil de arriba del ranking: los que uno mandaria a sintetizar
  top10 <- P$te[, "activo"] >= quantile(P$te[, "activo"], 0.90)
  sapply(METODOS, function(met) {
    S <- switch(met,
                "modelo solo" = conj_modelo(P$te),
                "conforme"    = conj_conforme(P$cal, y_cal, P$te),
                "Mondrian"    = conj_mondrian(P$cal, y_cal, P$te))
    c(metricas(S, y_te), cob_top = metricas(S, y_te, top10)[["cobertura"]])
  }, simplify = FALSE)
}

for (peldano in PELDANOS) {
  for (sem in seq_len(N_SEM)) {              # las primigenias
    p <- particiona(peldano, sem)
    if (length(p$te) < 100 || length(p$cal) < 100) next

    # Estandarizacion con los momentos del entrenamiento de ESTA particion.
    Xs <- estandariza(X, p$tr)
    yc <- y[p$cal]; yt <- y[p$te]

    # --- regresion logistica (el GLM de la materia) -----------------------
    # Se ajusta UNA sola vez por primigenia: el IRLS no tiene azar interno, asi
    # que correrla N_BOSQ veces daria N_BOSQ copias identicas. Medido: 30
    # corridas sobre la misma particion dan 1 solo valor distinto.
    m   <- glm(y01 ~ ., data = cbind(Xs[p$tr, ], y01 = y01[p$tr]), family = binomial)
    pa  <- predict(m, Xs[p$cal, ], type = "response")
    pb  <- predict(m, Xs[p$te, ],  type = "response")
    M_glm <- mide(list(cal = cbind(activo = pa, inactivo = 1 - pa),
                       te  = cbind(activo = pb, inactivo = 1 - pb)), yc, yt)

    # --- random forest ----------------------------------------------------
    # Los hiperparametros no se ajustan, y es una decision medida y no comodidad.
    # ml_MIC corrio una busqueda bayesiana de 50 pruebas sobre seis dimensiones
    # y, anidada, no le gana al bosque sin ajustar: el AUC honesto se mueve 0.002
    # a lo sumo, y lo que parecia ganancia eran 0.5 a 2.0 puntos de optimismo de
    # seleccion (analysis/bayesian_rf_tuning.py; "nothing here is adopted"). Por
    # eso los numeros publicados de la escalera salen del bosque por defecto.
    # Ademas 300 arboles y hoja minima 3 son un punto de la grilla de 12 que ese
    # proyecto ya habia explorado. Ajustar aca agregaria otra fuga -- el mismo
    # error que la estandarizacion y que calibrar por filas -- sin aportar al
    # punto, que no es quien predice mejor sino si la garantia se cumple.
    #
    # El semillero: N_BOSQ bosques sobre la MISMA primigenia, y se promedian las
    # METRICAS de cada uno. No se promedian las probabilidades: eso seria otro
    # modelo, un ensamble de N_BOSQ bosques, y cambiaria lo que se esta midiendo.
    # Promediar metricas solo saca el ruido del bosque y deja el de la particion,
    # que es el que domina (94% a 96% de la varianza segun el peldano; el
    # reparto se calcula en R/cifras_del_deck.R).
    bosques <- lapply(seq_len(N_BOSQ), function(sb) {
      rf <- ranger(y ~ ., data = cbind(Xs[p$tr, ], y = y[p$tr]), num.trees = 300,
                   min.node.size = 3, probability = TRUE, seed = 1000 * sem + sb,
                   num.threads = 0)
      mide(list(cal = predict(rf, Xs[p$cal, ])$predictions,
                te  = predict(rf, Xs[p$te, ])$predictions), yc, yt)
    })
    M_rf <- sapply(METODOS, function(met)
      rowMeans(sapply(bosques, function(z) z[[met]]), na.rm = TRUE),
      simplify = FALSE)

    for (nm in c("Logistica", "Random Forest")) {
      M <- if (nm == "Logistica") M_glm else M_rf
      for (met in METODOS)
        res[[length(res) + 1]] <- data.frame(
          peldano = peldano, semilla = sem, modelo = nm, metodo = met, t(M[[met]]))
    }
  }
  cat("  listo:", peldano, "\n")
}
res <- do.call(rbind, res)

# ===================================================================== salida
## ---- resumen ----
ee  <- function(v) sd(v) / sqrt(length(v))
tab <- do.call(rbind, by(res, list(res$peldano, res$modelo, res$metodo), function(z)
  data.frame(peldano = z$peldano[1], modelo = z$modelo[1], metodo = z$metodo[1],
             cobertura = mean(z$cobertura), ee = ee(z$cobertura),
             cob_activo = mean(z$cob_activo), cob_inactivo = mean(z$cob_inactivo),
             no_se = mean(z$no_se), vacio = mean(z$vacio),
             cob_top = mean(z$cob_top), ee_top = ee(z$cob_top))))
tab <- tab[order(match(tab$peldano, PELDANOS), tab$modelo,
                 match(tab$metodo, c("modelo solo", "conforme", "Mondrian"))), ]

# Se guardan los resultados crudos, una fila por particion, para que la
# presentacion y el notebook no tengan que volver a calcularlos.
saveRDS(res, file.path(SALIDA, "resultados_R.rds"))

## ---- impresion ----
cat(sprintf("\n%s\nOBJETIVO %.0f%%   %d particiones\n%s\n",
            strrep("=", 92), 100 * (1 - ALPHA), N_SEM, strrep("=", 92)))
print(tab[, c("peldano", "modelo", "metodo", "cobertura", "ee",
              "cob_activo", "cob_inactivo", "no_se", "cob_top")],
      row.names = FALSE, digits = 3)
cat('\ncob_activo / cob_inactivo = cobertura adentro de cada clase. La global puede\n',
    '            cumplirse tapando a una clase con la otra; esto no deja.\n',
    'no_se     = fraccion de casos donde el conjunto trae las dos etiquetas\n',
    'cob_top   = cobertura en el decil de arriba del ranking\n', sep = "")
