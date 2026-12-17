"""
De la base de DBAASP al CSV que lee R.

Este script hace TODO el trabajo de preparacion en una sola corrida:

    dbaasp_v4.sqlite  ->  limpieza  ->  descriptores  ->  ../datos/peptidos_mic.csv

No hay un paso de limpieza aparte: la limpieza pasa adentro de este script, en el
paso 2. Lo que si queda aparte es el REPORTE de la limpieza, que se escribe en
../datos/reporte_limpieza.csv y dice cuantas filas saca cada paso.

Uso, parado en esta carpeta:

    python exporta_csv.py
"""
import os
import sys
import warnings
from pathlib import Path

import numpy as np
import pandas as pd

warnings.filterwarnings("ignore")

# Todo el script trabaja relativo a esta carpeta, asi que corre igual desde
# cualquier lado.
AQUI = Path(__file__).resolve().parent
os.chdir(AQUI)
sys.path.insert(0, str(AQUI))

from src.data.cleaner import run_cleaning_pipeline
from src.data.loader import connect_db, load_config, load_training_view
from src.features.engineering import add_features, peptide_groups

SALIDA = AQUI.parent / "datos"

# --- 1. leer la base ---------------------------------------------------------
# config.yaml trae las reglas generales; config.local.yaml, la ruta de la base y
# la lista de descriptores.
cfg = load_config("config/config.yaml", "config/config.local.yaml")
con = connect_db(cfg["database"]["path"])
crudo = load_training_view(con, cfg["database"]["view"])
con.close()
print(f"1. base leida .................... {len(crudo):>5} filas")

# --- 2. limpiar --------------------------------------------------------------
# Saca mediciones indeterminadas, resuelve duplicados, reconstruye estructuras,
# valida SMILES, imputa faltantes y quita valores extremos. El detalle paso por
# paso queda en el reporte.
limpio, reporte = run_cleaning_pipeline(crudo, cfg)
print(f"2. limpieza ...................... {len(limpio):>5} filas")

# --- 3. calcular los descriptores -------------------------------------------
# LogP, LogD, carga a pH 7.4, largo de cola, momento hidrofobico y el resto.
feat = add_features(limpio, ph=cfg["analysis"]["ph"])
print(f"3. descriptores calculados ....... {feat.shape[1]:>5} columnas")

# --- 4. armar la tabla para R ------------------------------------------------
# activity_label vale 1 si el MIC llega a 32 ug/mL. La limpieza ya saco las
# indeterminadas (-1), asi que lo que queda esta decidido.
d = feat[feat["activity_label"].isin([0, 1])].copy()

desc = [c for c in cfg["features"]["base"] if c in d.columns]
out = d[desc].apply(pd.to_numeric, errors="coerce")
out["especie"] = d["species"].values              # la bacteria del ensayo
out["compuesto"] = peptide_groups(d).values       # identidad del peptido
out["publicacion"] = d["references"].fillna("sin_ref").values
out["actividad"] = np.where(d["activity_label"].values == 1, "activo", "inactivo")
out = out[out[desc].notna().all(axis=1)].reset_index(drop=True)

# --- 5. escribir -------------------------------------------------------------
SALIDA.mkdir(exist_ok=True)
out.to_csv(SALIDA / "peptidos_mic.csv", index=False)
reporte.to_csv(SALIDA / "reporte_limpieza.csv", index=False)

print(f"\n{len(out)} filas, {out.shape[1]} columnas -> {SALIDA / 'peptidos_mic.csv'}")
print("  ", out["actividad"].value_counts().to_dict())
print(f"   {out.compuesto.nunique()} compuestos | {out.publicacion.nunique()} publicaciones"
      f" | {out.especie.nunique()} especies")
print(f"\nreporte de la limpieza -> {SALIDA / 'reporte_limpieza.csv'}")
