"""
Robust data cleaning pipeline for peptide antimicrobial activity data.

Each cleaning step is a pure function that accepts a DataFrame and returns
a cleaned DataFrame. The pipeline runner tracks row counts at every stage
and produces a quality report.
"""

import json
import logging
from collections import Counter
from dataclasses import dataclass, field
from typing import Optional

import numpy as np
import pandas as pd
from rdkit import Chem

logger = logging.getLogger(__name__)


# =============================================================================
# Quality Report
# =============================================================================

@dataclass
class CleaningStage:
    """Records the result of one cleaning step."""
    name: str
    rows_before: int
    rows_after: int
    rows_removed: int = field(init=False)
    notes: str = ""

    def __post_init__(self) -> None:
        self.rows_removed = self.rows_before - self.rows_after


def generate_quality_report(stages: list[CleaningStage]) -> pd.DataFrame:
    """
    Convert a list of cleaning stages into a readable quality report DataFrame.

    Args:
        stages: List of CleaningStage objects recorded during the pipeline.

    Returns:
        DataFrame with one row per cleaning step.
    """
    records = [
        {
            "Stage": s.name,
            "Rows Before": s.rows_before,
            "Rows Removed": s.rows_removed,
            "Rows After": s.rows_after,
            "% Removed": round(100 * s.rows_removed / s.rows_before, 2) if s.rows_before else 0,
            "Notes": s.notes,
        }
        for s in stages
    ]
    return pd.DataFrame(records)


# =============================================================================
# Individual Cleaning Steps
# =============================================================================

def filter_ambiguous_labels(df: pd.DataFrame) -> pd.DataFrame:
    """
    Remove rows with activity_label == -1 (ambiguous/unknown activity).

    These rows cannot be used for supervised classification because the
    ground truth label is undefined.

    Args:
        df: Raw DataFrame with 'activity_label' column.

    Returns:
        DataFrame with ambiguous labels removed.
    """
    before = len(df)
    df_clean = df[df["activity_label"] != -1].copy()
    after = len(df_clean)
    logger.info("Label filter: removed %d ambiguous rows (label == -1).", before - after)
    return df_clean


def remove_duplicates(df: pd.DataFrame, subset: list[str],
                      conflict_rule: str = "by_strain") -> pd.DataFrame:
    """
    Remove duplicate rows based on a subset of columns.

    Collapsed rows do not always agree on activity_label. On DBAASP v4, 224 of
    the 1,174 repeated keys disagree, and until this function was changed the
    disagreement was settled by keep="first", that is by the order sqlite
    happened to return the rows -- 224 labels of the final table decided by
    nothing. The rule is now stated and logged.

    conflict_rule:
        "by_strain" (default) -- two tiers, because the conflicts have two
            different causes and they do not deserve the same answer. 62% of them
            put different strains of one species on the two sides: the key does
            not carry the strain, so Escherichia coli ATCC 25922 and the
            permeability mutant MC4100 NR698 collapse into one row. That is not
            a disagreement, it is biology the key erased, and the literature's
            own sense of "active against E. coli" is that the compound inhibited
            some tested strain of it. So: a label is taken per strain first, and
            the compound counts as active against the species if any strain was
            inhibited. Replicate measurements on the SAME strain that still
            disagree are the genuine contradictions, and those are settled as
            inactive, which is the conservative side.
        "conservative" -- any contested key is labelled inactive, with no
            distinction by strain. This is the error cost of the problem taken
            literally: a false positive is paid with a synthesis and an assay, a
            false negative with an opportunity among tens of thousands of
            remaining candidates.
        "first" -- the previous behaviour, kept so the sensitivity of the
            scores to this choice can be measured rather than assumed.
        "optimistic" -- any contested key is labelled active, the mirror of
            "conservative". Note that this is the rule that gives the highest
            AUC, which is exactly why the choice must be made on the error cost
            and not on the score.
        "drop" -- contested keys are removed altogether.

    analysis/duplicate_label_sensitivity.py reports what each rule does to the
    scores, and analysis/duplicate_conflict_protocol.py reports where the
    conflicts come from.

    Args:
        df: Input DataFrame.
        subset: Column names that together identify a unique peptide entry.
        conflict_rule: How to settle keys whose rows disagree on the label.

    Returns:
        DataFrame with duplicates removed.
    """
    # Only use columns that actually exist in the dataframe
    existing_cols = [c for c in subset if c in df.columns]
    before = len(df)
    df = df.copy()

    contested = 0
    if existing_cols and "activity_label" in df.columns:
        determined = df["activity_label"].isin([0, 1])
        distinct = (df[determined].groupby(existing_cols, dropna=False)
                    ["activity_label"].transform("nunique"))
        en_conflicto = pd.Series(False, index=df.index)
        en_conflicto.loc[distinct.index] = distinct > 1
        contested = int(df.loc[en_conflicto]
                        .groupby(existing_cols, dropna=False).ngroups) if en_conflicto.any() else 0

        if contested:
            if conflict_rule == "by_strain":
                if "strain" not in df.columns:
                    raise ValueError(
                        "conflict_rule='by_strain' necesita la columna strain")
                # Primero una etiqueta por cepa, conservadora adentro de la cepa:
                # si dos mediciones de la MISMA cepa se contradicen, inactiva.
                por_cepa = (df.loc[en_conflicto]
                            .groupby(existing_cols + ["strain"], dropna=False)
                            ["activity_label"].transform("min"))
                df.loc[en_conflicto, "activity_label"] = por_cepa
                # Y despues activa contra la especie si alguna cepa fue inhibida.
                entre_cepas = (df.loc[en_conflicto]
                               .groupby(existing_cols, dropna=False)
                               ["activity_label"].transform("max"))
                df.loc[en_conflicto, "activity_label"] = entre_cepas
            elif conflict_rule == "conservative":
                df.loc[en_conflicto, "activity_label"] = 0
            elif conflict_rule == "optimistic":
                df.loc[en_conflicto, "activity_label"] = 1
            elif conflict_rule == "drop":
                df = df.loc[~en_conflicto]
            elif conflict_rule != "first":
                raise ValueError("conflict_rule desconocida: %r" % conflict_rule)
            logger.warning(
                "Duplicate conflicts: %d keys disagreed on the label, settled "
                "with rule %r.", contested, conflict_rule)

    df_clean = df.drop_duplicates(subset=existing_cols, keep="first")
    after = len(df_clean)
    removed = before - after
    if removed > 0:
        logger.warning("Duplicate removal: dropped %d rows using subset %s.", removed, existing_cols)
    else:
        logger.info("Duplicate removal: no duplicates found.")
    return df_clean


def validate_smiles(df: pd.DataFrame) -> pd.DataFrame:
    """
    Validate SMILES strings using RDKit and tag invalid ones.

    Rows with null SMILES are tagged separately from rows with invalid SMILES.
    This step TAGS rows — it does not drop them. Dropping happens in
    drop_critical_nulls().

    Adds columns:
        - smiles_valid (bool): True if SMILES parsed and sanitized correctly.
        - smiles_error (str): Error message if invalid, else empty string.

    Args:
        df: DataFrame with 'smiles' column.

    Returns:
        DataFrame with smiles_valid and smiles_error columns added.
    """
    def _check(smiles: object) -> tuple[bool, str]:
        if not isinstance(smiles, str) or not smiles.strip():
            return False, "null or empty"
        mol = Chem.MolFromSmiles(smiles, sanitize=False)
        if mol is None:
            return False, "RDKit could not parse"
        try:
            Chem.SanitizeMol(mol)
            return True, ""
        except Exception as e:
            return False, str(e)

    if "smiles" not in df.columns:
        logger.info("Column 'smiles' not found — skipping validation.")
        return df

    results = df["smiles"].apply(_check)
    df = df.copy()
    df["smiles_valid"] = results.apply(lambda x: x[0])
    df["smiles_error"] = results.apply(lambda x: x[1])

    invalid_count = (~df["smiles_valid"]).sum()
    null_count = df["smiles"].isna().sum()
    logger.info(
        "SMILES validation: %d invalid (including %d null).",
        invalid_count, null_count
    )
    return df


def drop_critical_nulls(df: pd.DataFrame, critical_columns: list[str]) -> pd.DataFrame:
    """
    Drop rows where any critical column is null or marked as invalid.

    Critical columns are those without which feature engineering cannot
    proceed (e.g., 'smiles' is required to compute LogP/LogD).

    Args:
        df: DataFrame, expected to have smiles_valid column if 'smiles' is critical.
        critical_columns: Columns that must not be null.

    Returns:
        DataFrame with critical-null rows removed.
    """
    before = len(df)

    # For SMILES, use the smiles_valid flag if it was computed
    if "smiles" in critical_columns and "smiles_valid" in df.columns:
        df = df[df["smiles_valid"]].copy()
        critical_columns = [c for c in critical_columns if c != "smiles"]

    # Drop remaining critical nulls
    if critical_columns:
        existing = [c for c in critical_columns if c in df.columns]
        df = df.dropna(subset=existing)

    after = len(df)
    logger.info("Critical null removal: dropped %d rows.", before - after)
    return df


def impute_missing(df: pd.DataFrame, columns: list[str]) -> pd.DataFrame:
    """
    Impute missing values with the column median.

    Median is preferred over mean for molecular descriptors, as distributions
    tend to be right-skewed.

    Args:
        df: Input DataFrame.
        columns: Column names to impute.

    Returns:
        DataFrame with missing values filled.
    """
    df = df.copy()
    for col in columns:
        if col not in df.columns:
            logger.warning("Imputation: column '%s' not found, skipping.", col)
            continue
        n_missing = df[col].isna().sum()
        if n_missing > 0:
            median_val = df[col].median()
            df[col] = df[col].fillna(median_val)
            logger.info(
                "Imputed %d missing values in '%s' with median=%.4f.",
                n_missing, col, median_val
            )
    return df


def add_peptide_head_length(df: pd.DataFrame) -> pd.DataFrame:
    """
    Add a 'peptide_head_length' column (number of amino acids).

    Args:
        df: DataFrame with 'sequence' column.

    Returns:
        DataFrame with 'peptide_head_length' column added.
    """
    df = df.copy()
    df["peptide_head_length"] = df["sequence"].apply(
        lambda s: len(str(s)) if isinstance(s, str) else 0
    )
    return df


def flag_nonstandard_sequences(df: pd.DataFrame) -> pd.DataFrame:
    """
    Flag sequences containing non-standard amino acids (e.g., 'X').

    Adds a boolean column 'has_nonstandard_aa'. These rows are NOT removed —
    the flag allows downstream analysis to handle them appropriately.

    Args:
        df: DataFrame with 'sequence' column.

    Returns:
        DataFrame with 'has_nonstandard_aa' column added.
    """
    standard_aa = set("ACDEFGHIKLMNPQRSTVWY")
    df = df.copy()
    df["has_nonstandard_aa"] = df["sequence"].apply(
        lambda s: bool(set(str(s).upper()) - standard_aa) if isinstance(s, str) else False
    )
    n_flagged = df["has_nonstandard_aa"].sum()
    logger.info("Flagged %d sequences with non-standard amino acids.", n_flagged)
    return df


def audit_unusual_residues(df: pd.DataFrame) -> pd.DataFrame:
    """
    Parse and audit the 'unusual_residues' JSON column.

    Counts each unique unusual residue type and logs the distribution.
    This is informational — no rows are removed.

    Args:
        df: DataFrame with optional 'unusual_residues' column.

    Returns:
        Original DataFrame (unchanged). Logs the residue audit.
    """
    if "unusual_residues" not in df.columns:
        logger.info("Column 'unusual_residues' not found — skipping audit.")
        return df

    all_residues: list[str] = []
    parse_errors = 0

    for item in df["unusual_residues"].dropna():
        try:
            parsed = json.loads(str(item).replace("'", '"'))
            all_residues.extend(parsed.values())
        except (json.JSONDecodeError, AttributeError):
            parse_errors += 1

    counts = Counter(all_residues)
    if counts:
        top = counts.most_common(10)
        logger.info(
            "Unusual residues audit — top 10: %s",
            ", ".join(f"{aa}={n}" for aa, n in top)
        )
    if parse_errors:
        logger.warning("Could not parse %d 'unusual_residues' entries.", parse_errors)

    return df


def remove_outliers_iqr(
    df: pd.DataFrame,
    columns: list[str],
    factor: float = 1.5,
) -> pd.DataFrame:
    """
    Remove rows with values outside [Q1 - factor*IQR, Q3 + factor*IQR].

    Applied to numerical columns only. Uses the standard Tukey fence method.
    factor=1.5 is standard; use 3.0 for a more conservative approach.

    Args:
        df: Input DataFrame.
        columns: Numerical columns to check for outliers.
        factor: IQR multiplier (default 1.5).

    Returns:
        DataFrame with outlier rows removed.
    """
    df = df.copy()
    before = len(df)
    mask = pd.Series(True, index=df.index)

    for col in columns:
        if col not in df.columns:
            logger.warning("Outlier removal: column '%s' not found, skipping.", col)
            continue
        q1 = df[col].quantile(0.25)
        q3 = df[col].quantile(0.75)
        iqr = q3 - q1
        lower = q1 - factor * iqr
        upper = q3 + factor * iqr
        col_mask = df[col].between(lower, upper, inclusive="both")
        removed_col = (~col_mask).sum()
        if removed_col > 0:
            logger.info(
                "Outlier removal '%s': %d rows outside [%.2f, %.2f].",
                col, removed_col, lower, upper
            )
        mask &= col_mask

    df = df[mask]
    after = len(df)
    logger.info("Outlier removal: dropped %d rows total.", before - after)
    return df


# =============================================================================
# Main Pipeline
# =============================================================================

def run_cleaning_pipeline(
    df: pd.DataFrame,
    config: dict,
) -> tuple[pd.DataFrame, pd.DataFrame]:
    """
    Run the full data cleaning pipeline in sequence.

    Steps:
        1. Filter ambiguous activity labels (-1)
        2. Remove duplicate peptide-species pairs
        2b. Rebuild every structure and molecular weight from the sequence;
            drop compounds that cannot be rebuilt
        3. Add sequence length column
        4. Flag non-standard amino acid sequences
        5. Audit unusual residues (informational)
        6. Validate SMILES with RDKit
        7. Drop rows with invalid/null SMILES (critical feature dependency)
        8. Impute missing values in secondary columns
        9. Remove outliers (IQR method)

    Args:
        df: Raw DataFrame from the database view.
        config: Full configuration dictionary.

    Returns:
        Tuple of (cleaned_df, quality_report_df).
    """
    cleaning_cfg = config.get("cleaning", {})
    stages: list[CleaningStage] = []

    def _record(name: str, before: int, after: pd.DataFrame, notes: str = "") -> pd.DataFrame:
        stage = CleaningStage(name=name, rows_before=before, rows_after=len(after), notes=notes)
        stages.append(stage)
        logger.info("[%s] %d -> %d rows (%d removed)", name, before, len(after), stage.rows_removed)
        return after

    logger.info("=" * 60)
    logger.info("Starting data cleaning pipeline on %d rows.", len(df))
    logger.info("=" * 60)

    # Step 1: Filter ambiguous labels
    n = len(df)
    df = filter_ambiguous_labels(df)
    df = _record("Filter ambiguous labels (activity=-1)", n, df)

    # Step 2: Remove duplicates
    n = len(df)
    dup_subset = cleaning_cfg.get("duplicate_subset", ["sequence", "species", "long_tail"])
    dup_rule = cleaning_cfg.get("duplicate_conflict_rule", "by_strain")
    df = remove_duplicates(df, dup_subset, dup_rule)
    df = _record("Remove duplicates", n, df,
                 notes=f"subset={dup_subset}, conflictos={dup_rule}")

    # Step 2b: Rebuild structures (database SMILES and molecular weight are unreliable)
    from src.data.smiles_builder import rebuild_structures
    n = len(df)
    df = rebuild_structures(df)
    n_unbuildable = int((df["structure_source"] == "unbuildable").sum())
    df = df[df["structure_source"] == "rebuilt"].copy()
    df = _record("Rebuild structures; drop unbuildable", n, df,
                 notes=f"{n_unbuildable} records have a residue or terminus without a tabulated structure")

    # Step 3: Add peptide head length
    df = add_peptide_head_length(df)
    logger.info("Added 'peptide_head_length' column.")

    # Step 4: Flag non-standard sequences
    df = flag_nonstandard_sequences(df)

    # Step 5: Audit unusual residues (no rows removed)
    df = audit_unusual_residues(df)

    # Step 6: Validate SMILES
    n = len(df)
    df = validate_smiles(df)
    df = _record("Validate SMILES (tag)", n, df, notes="Tags added: smiles_valid, smiles_error")

    # Step 7: Drop critical nulls (invalid SMILES + other critical cols)
    n = len(df)
    critical = cleaning_cfg.get("critical_columns", ["smiles"])
    df = drop_critical_nulls(df, critical)
    df = _record("Drop invalid/null SMILES", n, df, notes=f"critical={critical}")

    # Step 8: Impute missing values
    impute_cols = cleaning_cfg.get("impute_columns", ["molecular_weight"])
    df = impute_missing(df, impute_cols)
    stages.append(CleaningStage(
        name="Impute missing (median)",
        rows_before=len(df),
        rows_after=len(df),
        notes=f"columns={impute_cols}"
    ))

    # Step 9: Remove outliers
    n = len(df)
    outlier_cols = cleaning_cfg.get("outlier_columns", ["molecular_weight", "peptide_head_length"])
    iqr_factor = cleaning_cfg.get("iqr_factor", 1.5)
    df = remove_outliers_iqr(df, outlier_cols, iqr_factor)
    df = _record(
        "Remove outliers (IQR)",
        n, df,
        notes=f"columns={outlier_cols}, factor={iqr_factor}"
    )

    # Final summary
    logger.info("=" * 60)
    logger.info("Cleaning complete. Final dataset: %d rows.", len(df))
    logger.info("=" * 60)

    report = generate_quality_report(stages)
    return df, report
