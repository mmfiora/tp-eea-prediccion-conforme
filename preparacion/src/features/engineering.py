"""
Feature engineering for peptide antimicrobial activity modeling.

Builds the feature matrix from a cleaned DataFrame by applying chemistry
calculations and encoding categorical variables for model training.
"""

# Necesario para el Python 3.9 del cluster: sin esto, las anotaciones
# `str | None` se evaluan al definir la funcion y PEP 604 es 3.10+.
from __future__ import annotations

import logging

import numpy as np
import pandas as pd

from src.features.chemistry import (
    ANIONIC_AAS,
    EISENBERG,
    FAUCHERE_PLISKA,
    HELIX_PROPENSITY,
    HOPP_WOODS,
    JANIN,
    POLAR_UNCHARGED_AAS,
    PUBLISHED_HYDROPHOBICITY,
    RESIDUE_VOLUME,
    SMALL_AAS,
    WIMLEY_WHITE,
    calculate_aliphatic_index,
    calculate_positive_charge,
    calculate_aromaticity,
    calculate_boman_index,
    calculate_fraction_hydrophobic,
    calculate_fraction_nonstandard,
    calculate_hydrophobic_moment,
    calculate_hydrophobicity,
    calculate_isoelectric_point,
    calculate_known_mean_scale,
    calculate_logp_logd,
    calculate_mean_scale,
    calculate_polarity_descriptors,
    calculate_residue_fraction,
    calculate_shape_descriptors,
    calculate_total_charge,
    count_negative_residues,
    count_positive_residues,
)

logger = logging.getLogger(__name__)

# Candidate pool for the statistical feature-selection method: every descriptor
# with a physicochemical rationale for membrane-active peptides, grouped by the
# property it measures. The selection (correlation, VIF, PCA, drop-one-out) is
# run over this whole list; the groups are only for reporting.
PHYSCHEM_POOL: dict[str, list[str]] = {
    "hydrophobicity (published scales)": [f"hyd_{name.lower()}" for name in PUBLISHED_HYDROPHOBICITY],
    "hydrophobicity (residue scales)": [
        "seq_hydrophobicity",             # Kyte-Doolittle
        "eisenberg_hydrophobicity",
        "hopp_woods_hydrophilicity",
        "fauchere_pliska_hydrophobicity",
        "wimley_white_octanol",
        "janin_hydrophobicity",
        "boman_index",
        "fraction_hydrophobic",
        "aliphatic_index",
    ],
    "hydrophobicity (whole molecule)": [
        "calculated_logp",
        "calculated_logd",
        "long_tail_numeric",
        "tail_mass_fraction",
    ],
    "amphipathicity": [
        "hydrophobic_moment",
        "hydrophobic_moment_beta",
        "aromaticity",
    ],
    "charge": [
        "total_charge_calculated",
        "number_of_positive_charges",
        "number_of_negative_charges",
        "fraction_cationic",
        "fraction_anionic",
        "charge_density",
        "charge_to_tail_ratio",
        "isoelectric_point",
    ],
    "polarity / H-bonding": [
        "tpsa",
        "h_bond_donors",
        "h_bond_acceptors",
        "fraction_polar_uncharged",
    ],
    "composition": [
        "fraction_lys",
        "fraction_arg",
        "fraction_trp",
        "fraction_gly",
        "fraction_pro",
        "fraction_small",
        "fraction_nonstandard",
        "helix_propensity",
    ],
    "size and shape": [
        "peptide_head_length",
        "molecular_weight",
        "mean_molecular_weight",
        "mean_residue_volume",
        "molar_refractivity",
        "heavy_atom_count",
        "rotatable_bonds",
        "fraction_csp3",
        "labute_asa",
        "c_term_amidated",
    ],
}
PHYSCHEM_POOL_FEATURES: list[str] = [f for group in PHYSCHEM_POOL.values() for f in group]

RESISTANT_STRAINS = {
    "ATCC 700603",   # K. pneumoniae (ESBL)
    "ATCC 43300",    # S. aureus (MRSA)
    "ATCC 33591",    # S. aureus (MRSA)
    "ATCC 33592",    # S. aureus (MRSA)
    "USA 300 LAC",   # S. aureus (MRSA)
    "ATCC BAA-1605", # A. baumannii (MDR)
    "ATCC 700221",   # E. faecium (VRE)
}

# Columns that together identify a distinct peptide (same convention used for
# duplicate removal and species-coverage counts elsewhere in the project).
PEPTIDE_ID_COLS = ["sequence", "n_terminus", "c_terminus", "long_tail", "unusual_residues"]


def count_unique_peptides(df: pd.DataFrame) -> int:
    """
    Count unique peptides in a DataFrame of peptide-species assay rows.

    Args:
        df: DataFrame with some subset of PEPTIDE_ID_COLS.

    Returns:
        Number of distinct peptides (rows collapsed on PEPTIDE_ID_COLS).
    """
    cols = [c for c in PEPTIDE_ID_COLS if c in df.columns]
    if not cols:
        return len(df)
    return df.drop_duplicates(subset=cols).shape[0]


def bacterial_only(df: pd.DataFrame, config: dict) -> pd.DataFrame:
    """Keep only rows assayed against a bacterium named in config's gram_map.

    A third of the raw records are not antibacterial measurements at all. The
    database carries 675 rows against fungi (Candida, Aspergillus,
    Cryptococcus), 156 against human and animal cell lines, 16 against
    viruses, and one against a parasite. The cell-line rows are the damaging
    ones: an "active" label there means the compound kills human cells, so
    training on them teaches the model to reward cytotoxicity under the name
    of antimicrobial activity.

    A further 376 rows are genuine bacteria that gram_map does not list, 54
    species of which most contribute fewer than five rows. They are dropped
    too, for consistency: the global, Gram and per-species analyses have
    always filtered to gram_map, and including them here but not there is what
    let the discrepancy go unnoticed. Adding them means assigning each a Gram
    status by hand.
    """
    gram_map = config.get("gram_map", {})
    if not gram_map:
        raise ValueError("config has no gram_map; cannot identify bacterial rows.")
    keep = df["species"].isin(gram_map.keys())
    if not keep.all():
        logger.info(
            "Bacterial filter: %d -> %d rows (%d dropped, %d non-bacterial species).",
            len(df), int(keep.sum()), int((~keep).sum()),
            df.loc[~keep, "species"].nunique(),
        )
    return df[keep].copy()


def peptide_groups(df: pd.DataFrame) -> pd.Series:
    """
    Peptide identity per row, for grouped cross-validation.

    A peptide appears once per bacterial species it was assayed against
    (~6 rows per peptide), and every descriptor is a property of the peptide
    alone -- the rows of one peptide differ only in which bacterium was
    tested. A split that sends some of a peptide's rows to train and the rest
    to test therefore measures recall of a compound already seen rather than
    generalization to a new one, and inflates accuracy accordingly. Passing
    these groups to the splitter keeps every peptide wholly on one side.

    Args:
        df: DataFrame of peptide-species assay rows.

    Returns:
        Series of peptide identity strings, indexed like df.
    """
    cols = [c for c in PEPTIDE_ID_COLS if c in df.columns]
    if not cols:
        logger.warning("No peptide identity columns found; grouping by row.")
        return pd.Series(df.index.astype(str), index=df.index)
    # fillna before astype: pandas leaves NaN untouched in astype(str) on
    # object columns, and "|".join then fails on the float.
    return df[cols].fillna("").astype(str).agg("|".join, axis=1)

# =============================================================================
# Feature Engineering
# =============================================================================

def add_features(df: pd.DataFrame, ph: float = 7.4) -> pd.DataFrame:
    """
    Compute and add all physicochemical features to the DataFrame.

    Features added:
        - calculated_logp: LogP from SMILES via RDKit Crippen method.
        - calculated_logd: LogD adjusted for ionization at given pH.
        - total_charge_calculated: Net charge at given pH (Henderson-Hasselbalch).
        - long_tail_numeric: Lipid tail length as integer (0 if absent/invalid).
        - total_physical_length: Sequence length + lipid tail length.

    Note:
        - molecular_weight is expected to already be imputed in the cleaning step.
        - Rows where LogD cannot be computed (invalid SMILES) should have been
          removed in the cleaning pipeline before this step.

    Args:
        df: Cleaned DataFrame with columns: smiles, sequence, n_terminus,
            c_terminus, molecular_weight, long_tail.
        ph: pH for charge and LogD calculations (default 7.4).

    Returns:
        DataFrame with feature columns added.
    """
    df = df.copy()
    logger.info("Computing physicochemical features (pH=%.1f)...", ph)

    if "strain" in df.columns:
        df["is_resistant"] = df["strain"].apply(lambda s: 1 if pd.notnull(s) and str(s).strip() in RESISTANT_STRAINS else 0)
    else:
        df["is_resistant"] = 0

    # Non-standard residues are stored as 'X' in the sequence, with their real
    # identity in a separate map, so every sequence-derived descriptor below has
    # to be given that map. Most of them are cationic (Orn, Dab): without it a
    # polymyxin reads as an uncharged peptide.

    # LogP and LogD
    logp_logd = df.apply(
        lambda row: pd.Series(
            calculate_logp_logd(
                row.get("smiles"),
                row.get("sequence"),
                row.get("n_terminus"),
                row.get("c_terminus"),
                row.get("unusual_residues"),
                ph=ph,
            ),
            index=["calculated_logp", "calculated_logd"],
        ),
        axis=1,
    )
    df = pd.concat([df, logp_logd], axis=1)

    # Total charge
    df["total_charge_calculated"] = df.apply(
        lambda row: calculate_total_charge(
            row.get("sequence", ""),
            row.get("n_terminus"),
            row.get("c_terminus"),
            row.get("unusual_residues"),
            ph=ph,
        ),
        axis=1,
    )

    # Count positive charges (Lys, Arg, His + cationic non-standard residues).
    # A plain count: histidine weighs the same as lysine. Kept as a column, but
    # the chemical descriptor set uses positive_charge_calculated below.
    df["number_of_positive_charges"] = df.apply(
        lambda row: count_positive_residues(
            row.get("sequence", ""), row.get("unusual_residues")
        ),
        axis=1,
    )

    # Positive charge at the pH: each basic group weighted by the fraction
    # protonated (lysine/arginine ~1, histidine ~0.04 at pH 7.4).
    df["positive_charge_calculated"] = df.apply(
        lambda row: calculate_positive_charge(
            row.get("sequence", ""),
            row.get("n_terminus"),
            row.get("unusual_residues"),
            ph=ph,
        ),
        axis=1,
    )

    # Count negative charges (Asp, Glu)
    df["number_of_negative_charges"] = df.apply(
        lambda row: count_negative_residues(
            row.get("sequence", ""), row.get("unusual_residues")
        ),
        axis=1,
    )

    # Lipid tail length (numeric)
    df["long_tail_numeric"] = pd.to_numeric(df["long_tail"], errors="coerce").fillna(0)

    # Total physical length: 3 backbone atoms per amino acid + 1 for C-terminus + carbon count of lipid tail
    head_len_col = "peptide_head_length" if "peptide_head_length" in df.columns else None
    if head_len_col:
        df["total_physical_length"] = (df["peptide_head_length"] * 3) + 1 + df["long_tail_numeric"]
        pep_len = df["peptide_head_length"]
    else:
        df["total_physical_length"] = (
            df["sequence"].apply(lambda s: len(str(s)) * 3 if isinstance(s, str) else 0)
            + 1 + df["long_tail_numeric"]
        )
        pep_len = df["sequence"].apply(lambda s: len(str(s)) if isinstance(s, str) else 0)

    # Calculate mean molecular weight (proxy for amino acid bulkiness)
    pep_len_clipped = pep_len.clip(lower=1)
    if "molecular_weight" in df.columns:
        df["mean_molecular_weight"] = df["molecular_weight"] / pep_len_clipped
    else:
        logger.warning("molecular_weight missing, skipping mean_molecular_weight computation.")

    # Charge density: net charge per amino acid residue.
    # Captures how densely packed the electrostatic charge is along the peptide backbone.
    # A peptide like KKKKK has very high charge density vs a longer, mixed peptide.
    df["charge_density"] = df["total_charge_calculated"] / pep_len_clipped

    # Charge-to-tail ratio: net charge relative to lipid tail length.
    # Captures the balance between cationic charge (for membrane binding)
    # and hydrophobicity (for membrane insertion) — key for lipopeptide activity.
    # Avoids division by zero: peptides with no tail get a large ratio (charge dominates).
    tail_clipped = df["long_tail_numeric"].clip(lower=1)
    df["charge_to_tail_ratio"] = df["total_charge_calculated"] / tail_clipped

    # Biological indices
    df["seq_hydrophobicity"] = df.apply(
        lambda row: calculate_hydrophobicity(
            row.get("sequence", ""), row.get("unusual_residues")
        ),
        axis=1,
    )
    # Hydrophobic moment: the only descriptor here that depends on residue
    # ORDER, not just composition. Every other one returns the same value for
    # any permutation of the same residues.
    df["hydrophobic_moment"] = df.apply(
        lambda row: calculate_hydrophobic_moment(
            row.get("sequence", ""), row.get("unusual_residues")
        ),
        axis=1,
    )
    df["boman_index"] = df.apply(
        lambda row: calculate_boman_index(
            row.get("sequence", ""), row.get("unusual_residues")
        ),
        axis=1,
    )
    df["aromaticity"] = df.apply(
        lambda row: calculate_aromaticity(
            row.get("sequence", ""), row.get("unusual_residues")
        ),
        axis=1,
    )

    # Extended hydrophobicity scales and amphipathicity indices
    def _seq_apply(fn, **kwargs):
        return df.apply(
            lambda row: fn(row.get("sequence", ""), unusual_residues=row.get("unusual_residues"), **kwargs),
            axis=1,
        )

    df["eisenberg_hydrophobicity"] = _seq_apply(calculate_mean_scale, scale=EISENBERG)
    df["hopp_woods_hydrophilicity"] = _seq_apply(calculate_mean_scale, scale=HOPP_WOODS)
    df["fauchere_pliska_hydrophobicity"] = _seq_apply(calculate_mean_scale, scale=FAUCHERE_PLISKA)
    df["wimley_white_octanol"] = _seq_apply(calculate_mean_scale, scale=WIMLEY_WHITE)
    df["hydrophobic_moment"] = _seq_apply(calculate_hydrophobic_moment)
    df["fraction_hydrophobic"] = _seq_apply(calculate_fraction_hydrophobic)
    df["aliphatic_index"] = _seq_apply(calculate_aliphatic_index)
    df["fraction_cationic"] = df["number_of_positive_charges"] / pep_len_clipped

    polarity = df["smiles"].apply(
        lambda s: pd.Series(
            calculate_polarity_descriptors(s), index=["tpsa", "h_bond_donors", "h_bond_acceptors"]
        )
    ) if "smiles" in df.columns else None
    if polarity is not None:
        df = pd.concat([df, polarity], axis=1)

    # Extended pool: further residue scales, composition, charge, shape
    df["janin_hydrophobicity"] = _seq_apply(calculate_mean_scale, scale=JANIN)
    for name, scale in PUBLISHED_HYDROPHOBICITY.items():
        df[f"hyd_{name.lower()}"] = _seq_apply(calculate_known_mean_scale, scale=scale)
    df["mean_residue_volume"] = _seq_apply(calculate_known_mean_scale, scale=RESIDUE_VOLUME)
    df["helix_propensity"] = _seq_apply(calculate_known_mean_scale, scale=HELIX_PROPENSITY)
    df["hydrophobic_moment_beta"] = _seq_apply(calculate_hydrophobic_moment, angle_deg=160.0)
    df["fraction_lys"] = _seq_apply(calculate_residue_fraction, residue_set={"K"})
    df["fraction_arg"] = _seq_apply(calculate_residue_fraction, residue_set={"R"})
    df["fraction_trp"] = _seq_apply(calculate_residue_fraction, residue_set={"W"})
    df["fraction_gly"] = _seq_apply(calculate_residue_fraction, residue_set={"G"})
    df["fraction_pro"] = _seq_apply(calculate_residue_fraction, residue_set={"P"})
    df["fraction_polar_uncharged"] = _seq_apply(calculate_residue_fraction, residue_set=POLAR_UNCHARGED_AAS)
    df["fraction_anionic"] = _seq_apply(calculate_residue_fraction, residue_set=ANIONIC_AAS)
    df["fraction_small"] = _seq_apply(calculate_residue_fraction, residue_set=SMALL_AAS)
    df["fraction_nonstandard"] = _seq_apply(calculate_fraction_nonstandard)
    df["isoelectric_point"] = df.apply(
        lambda row: calculate_isoelectric_point(
            row.get("sequence", ""), row.get("n_terminus"), row.get("c_terminus"),
            row.get("unusual_residues"),
        ),
        axis=1,
    )
    df["c_term_amidated"] = df["c_terminus"].apply(
        lambda c: 1 if isinstance(c, str) and c.upper() == "AMD" else 0
    ) if "c_terminus" in df.columns else 0
    if "molecular_weight" in df.columns:
        # CH2 mass: the share of the molecule that is the acyl tail.
        df["tail_mass_fraction"] = 14.027 * df["long_tail_numeric"] / df["molecular_weight"]

    if "smiles" in df.columns:
        shape = df["smiles"].apply(
            lambda s: pd.Series(
                calculate_shape_descriptors(s),
                index=["molar_refractivity", "rotatable_bonds", "fraction_csp3",
                       "labute_asa", "heavy_atom_count"],
            )
        )
        df = pd.concat([df, shape], axis=1)

    n_logd_null = df["calculated_logd"].isna().sum()
    if n_logd_null > 0:
        logger.warning("%d rows have null calculated_logd after feature engineering.", n_logd_null)

    logger.info("Feature engineering complete.")
    return df


def prepare_feature_matrix(
    df: pd.DataFrame,
    feature_cols: list[str],
    target_col: str = "activity_label",
    dropna_on: list[str] | None = None,
) -> tuple[pd.DataFrame, pd.Series] | None:
    """
    Extract the feature matrix X and target vector y from a DataFrame.

    Drops rows with NaN in critical feature columns before extraction.
    Returns None if the resulting dataset has fewer than 2 classes or
    fewer than 10 samples (insufficient for modeling).

    Args:
        df: Feature-engineered DataFrame.
        feature_cols: List of column names to use as features.
        target_col: Column name for the target variable.
        dropna_on: Columns to check for NaN before extraction.
                   Defaults to ['mean_molecular_weight'].

    Returns:
        Tuple (X, y) or None if dataset is insufficient.
    """
    if dropna_on is None:
        dropna_on = ["mean_molecular_weight"]

    existing_dropna = [c for c in dropna_on if c in df.columns]
    df_clean = df.dropna(subset=existing_dropna)

    if len(df_clean) < 10:
        logger.warning("Insufficient samples (%d) after dropping NaN.", len(df_clean))
        return None

    y = df_clean[target_col]

    if y.nunique() < 2:
        logger.warning("Only one class present in target. Skipping.")
        return None

    missing_cols = [c for c in feature_cols if c not in df_clean.columns]
    if missing_cols:
        logger.error("Missing feature columns: %s", missing_cols)
        return None

    X = df_clean[feature_cols].fillna(0)
    return X, y


# =============================================================================
# Categorical Encoding
# =============================================================================



def encode_species(df: pd.DataFrame) -> pd.DataFrame:
    """
    One-hot encode the 'species' column.

    Args:
        df: DataFrame with 'species' column.

    Returns:
        DataFrame with one-hot encoded species_ columns.
    """
    return pd.get_dummies(df, columns=["species"], prefix="species", drop_first=False)


def balance_by_group(
    df: pd.DataFrame,
    group_col: str,
    random_seed: int = 42,
) -> pd.DataFrame:
    """
    Downsample groups to the size of the smallest group.

    Used to balance Gram-positive vs. Gram-negative sample counts before
    training a global model.

    Args:
        df: Input DataFrame.
        group_col: Column to use for grouping (e.g., 'gram_status').
        random_seed: Seed for reproducible sampling.

    Returns:
        Balanced DataFrame with equal samples per group.
    """
    counts = df[group_col].value_counts()
    min_count = counts.min()
    logger.info(
        "Balancing '%s': original counts %s → %d each.",
        group_col, counts.to_dict(), min_count,
    )
    groups = [
        df[df[group_col] == grp].sample(n=min_count, random_state=random_seed)
        for grp in counts.index
    ]
    return pd.concat(groups).sample(frac=1, random_state=random_seed).reset_index(drop=True)
