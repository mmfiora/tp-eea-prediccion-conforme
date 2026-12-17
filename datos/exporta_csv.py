"""Exporta la tabla lista para R. Solo lee de ml_MIC."""
import sys, warnings, os
from pathlib import Path
import numpy as np, pandas as pd

warnings.filterwarnings("ignore")
REPO = Path(r"C:\Users\maria\Documents\Repos\ml_MIC")
sys.path.insert(0, str(REPO)); os.chdir(REPO)

from src.data.loader import connect_db, load_config, load_training_view
from src.data.cleaner import run_cleaning_pipeline
from src.features.engineering import add_features, peptide_groups

cfg = load_config()
raw = load_training_view(connect_db(cfg["database"]["path"]), cfg["database"]["view"])
clean, _ = run_cleaning_pipeline(raw, cfg)
feat = add_features(clean, ph=cfg["analysis"]["ph"])

def categoria(r):
    mic, gt = r["c_min_ugml"], r["conc_gt"]
    if pd.isna(mic) or mic <= 0: return np.nan
    if gt == 1: return 2 if mic >= 32 else np.nan
    return 0 if mic <= 8 else (1 if mic <= 32 else 2)

feat["y_ord"] = feat.apply(categoria, axis=1)
d = feat[feat["y_ord"].notna()].copy()
d["y_ord"] = d["y_ord"].astype(int)

desc = [c for c in cfg["features"]["base"] if c in d.columns]
out = d[desc].apply(pd.to_numeric, errors="coerce")
out["especie"] = d["species"].values
out["compuesto"] = peptide_groups(d).values
out["publicacion"] = d["references"].fillna("sin_ref").values
out["mic_cat"] = pd.Categorical.from_codes(d["y_ord"].values, ["A_le8", "B_8a32", "C_gt32"],
                                           ordered=True)
out = out[out[desc].notna().all(axis=1)].reset_index(drop=True)

dest = Path(r"C:\Users\maria\AppData\Local\Temp\claude\s\963788889805\scratchpad\peptidos_mic.csv")
out.to_csv(dest, index=False)
print(f"{len(out)} filas, {out.shape[1]} columnas -> {dest}")
print(out["mic_cat"].value_counts().sort_index().to_dict())
print(f"compuestos {out.compuesto.nunique()}  publicaciones {out.publicacion.nunique()}  especies {out.especie.nunique()}")
