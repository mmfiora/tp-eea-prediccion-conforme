"""
Chemistry feature calculations for peptide antimicrobial activity.

All functions here are pure (no side effects, no class state). They operate
on individual peptide records and return scalar values. Constants (pKa values,
terminus modifications) are defined at module level.

References:
    - LogD calculation: Mannhold et al. (2009), JCIM
    - Charge calculation: Henderson-Hasselbalch equation
"""

# Necesario para el Python 3.9 del cluster: sin esto, las anotaciones
# `str | None` se evaluan al definir la funcion y PEP 604 es 3.10+.
from __future__ import annotations

import json
import logging
import math

import numpy as np
from rdkit import Chem
from rdkit.Chem import Descriptors

logger = logging.getLogger(__name__)

# Suppress RDKit warnings globally for this module
try:
    from rdkit import RDLogger
    RDLogger.DisableLog("rdApp.*")
except ImportError:
    pass


# =============================================================================
# pKa Constants
# =============================================================================

# Side-chain pKa values for ionizable amino acids
ACIDIC_AA_PKA: dict[str, float] = {
    "D": 3.90,   # Aspartate
    "C": 8.37,   # Cysteine
    "E": 4.07,   # Glutamate
    "Y": 10.50,  # Tyrosine
}

BASIC_AA_PKA: dict[str, float] = {
    "K": 10.53,  # Lysine
    "R": 12.48,  # Arginine
    "H": 6.00,   # Histidine
    "ORN": 10.76, # Ornithine
    "DAB": 10.00, # 2,4-diaminobutyric acid
    "DAP": 9.50,  # 2,3-diaminopropionic acid
    "NLYS": 10.53, # peptoid lysine — primary amine, treated as lysine
}

# Terminus pKa values (free terminus, unmodified)
N_TERMINUS_PKA: float = 9.0
C_TERMINUS_PKA: float = 3.5

# N-terminus modifications that block the free amine
# Key: modification code, Value: SMILES fragment (informational)
N_TERMINUS_MODIFICATIONS: dict[str, str] = {
    f"C{i}": "C" * i + "(=O)" for i in range(4, 21)
}


# =============================================================================
# Biological Indices Constants
# =============================================================================
KYTE_DOOLITTLE: dict[str, float] = {
    "A": 1.8, "R": -4.5, "N": -3.5, "D": -3.5, "C": 2.5,
    "Q": -3.5, "E": -3.5, "G": -0.4, "H": -3.2, "I": 4.5,
    "L": 3.8, "K": -3.9, "M": 1.9, "F": 2.8, "P": -1.6,
    "S": -0.8, "T": -0.7, "W": -0.9, "Y": -1.3, "V": 4.2,
    # Treat basic unusuals similar to Lysine
    "ORN": -3.9, "DAB": -3.9, "DAP": -3.9, "NLYS": -3.9,
}

BOMAN_INDEX: dict[str, float] = {
    "L": -4.92, "I": -4.92, "V": -4.04, "F": -2.98, "M": -2.35,
    "W": -2.33, "A": -0.31, "C": -0.13, "G": 0.0, "Y": 0.71,
    "T": 1.08, "S": 1.17, "H": 1.57, "Q": 1.63, "N": 1.76,
    "K": 2.84, "D": 2.91, "E": 2.91, "R": 3.01, "P": 4.23,
    "ORN": 2.84, "DAB": 2.84, "DAP": 2.84, "NLYS": 2.84,
}

# Alternative hydrophobicity scales. Each one measures a different physical
# process, so they are not interchangeable: Kyte-Doolittle is a transfer free
# energy plus accessibility consensus, Eisenberg a normalised consensus,
# Hopp-Woods a hydrophilicity scale (sign: high = polar), Fauchere-Pliska an
# octanol/water side-chain partition (pi), and Wimley-White a whole-residue
# octanol transfer free energy in kcal/mol (sign: high = polar).
EISENBERG: dict[str, float] = {
    "A": 0.62, "R": -2.53, "N": -0.78, "D": -0.90, "C": 0.29,
    "Q": -0.85, "E": -0.74, "G": 0.48, "H": -0.40, "I": 1.38,
    "L": 1.06, "K": -1.50, "M": 0.64, "F": 1.19, "P": 0.12,
    "S": -0.18, "T": -0.05, "W": 0.81, "Y": 0.26, "V": 1.08,
    "ORN": -1.50, "DAB": -1.50, "DAP": -1.50, "NLYS": -1.50,
}

HOPP_WOODS: dict[str, float] = {
    "A": -0.5, "R": 3.0, "N": 0.2, "D": 3.0, "C": -1.0,
    "Q": 0.2, "E": 3.0, "G": 0.0, "H": -0.5, "I": -1.8,
    "L": -1.8, "K": 3.0, "M": -1.3, "F": -2.5, "P": 0.0,
    "S": 0.3, "T": -0.4, "W": -3.4, "Y": -2.3, "V": -1.5,
    "ORN": 3.0, "DAB": 3.0, "DAP": 3.0, "NLYS": 3.0,
}

FAUCHERE_PLISKA: dict[str, float] = {
    "A": 0.31, "R": -1.01, "N": -0.60, "D": -0.77, "C": 1.54,
    "Q": -0.22, "E": -0.64, "G": 0.0, "H": 0.13, "I": 1.80,
    "L": 1.70, "K": -0.99, "M": 1.23, "F": 1.79, "P": 0.72,
    "S": -0.04, "T": 0.26, "W": 2.25, "Y": 0.96, "V": 1.22,
    "ORN": -0.99, "DAB": -0.99, "DAP": -0.99, "NLYS": -0.99,
}

WIMLEY_WHITE: dict[str, float] = {
    "A": 0.50, "R": 1.81, "N": 0.85, "D": 3.64, "C": -0.02,
    "Q": 0.77, "E": 3.63, "G": 1.15, "H": 2.33, "I": -1.12,
    "L": -1.25, "K": 2.80, "M": -0.67, "F": -1.71, "P": 0.14,
    "S": 0.46, "T": 0.25, "W": -2.09, "Y": -0.71, "V": -0.46,
    "ORN": 2.80, "DAB": 2.80, "DAP": 2.80, "NLYS": 2.80,
}

AROMATIC_AAS = {"F", "Y", "W"}

# Side chains that sit in the hydrophobic core of a membrane-bound peptide.
HYDROPHOBIC_AAS = {"A", "V", "I", "L", "M", "F", "W", "C"}

# More per-residue scales. Janin is a side-chain transfer scale (high = buried,
# hydrophobic); the volumes are Zamyatnin partial specific volumes (cubic
# angstroms); helix propensity is the Pace-Scholtz free energy relative to
# alanine in kcal/mol (high = disfavours a helix). Unusual cationic residues
# take the lysine value; any other unknown residue is skipped by the mean.
JANIN: dict[str, float] = {
    "A": 0.3, "R": -1.4, "N": -0.5, "D": -0.6, "C": 0.9,
    "Q": -0.7, "E": -0.7, "G": 0.3, "H": -0.1, "I": 0.7,
    "L": 0.5, "K": -1.8, "M": 0.4, "F": 0.5, "P": -0.3,
    "S": -0.1, "T": -0.2, "W": 0.3, "Y": -0.4, "V": 0.6,
    "ORN": -1.8, "DAB": -1.8, "DAP": -1.8, "NLYS": -1.8,
}

RESIDUE_VOLUME: dict[str, float] = {
    "A": 88.6, "R": 173.4, "N": 114.1, "D": 111.1, "C": 108.5,
    "Q": 143.8, "E": 138.4, "G": 60.1, "H": 153.2, "I": 166.7,
    "L": 166.7, "K": 168.6, "M": 162.9, "F": 189.9, "P": 112.7,
    "S": 89.0, "T": 116.1, "W": 227.8, "Y": 193.6, "V": 140.0,
    "ORN": 150.0, "DAB": 130.0, "DAP": 110.0, "NLYS": 168.6,
}

def _published_hydrophobicity_scales() -> dict[str, dict[str, float]]:
    """Every hydrophobicity scale shipped by the ``peptides`` package.

    Taking the whole published collection, minus the scales defined above
    (Kyte-Doolittle, Eisenberg, Hopp-Woods, Fauchere-Pliska, Janin), gives a pool
    that is defined by availability and not by what we thought would work. A scale
    is kept only if it covers all 20 standard residues: six of the collection (the
    pH-dependent Wimley-White octanol / interface scales) list only the ionisable
    residues, and a mean over those would measure charged-residue content, not
    hydrophobicity.
    """
    from peptides.tables import HYDROPHOBICITY

    already = {"KyteDoolittle", "Eisenberg", "HoppWoods", "Fauchere", "Janin"}
    return {
        name.replace(".", "_"): dict(scale)
        for name, scale in sorted(HYDROPHOBICITY.items())
        if name not in already and set("ACDEFGHIKLMNPQRSTVWY") <= set(scale)
    }


PUBLISHED_HYDROPHOBICITY: dict[str, dict[str, float]] = _published_hydrophobicity_scales()


HELIX_PROPENSITY: dict[str, float] = {
    "A": 0.00, "L": 0.21, "R": 0.21, "M": 0.24, "K": 0.26,
    "Q": 0.39, "E": 0.40, "I": 0.41, "W": 0.49, "S": 0.50,
    "Y": 0.53, "F": 0.54, "H": 0.61, "V": 0.61, "N": 0.65,
    "T": 0.66, "C": 0.68, "D": 0.69, "G": 1.00, "P": 3.16,
    "ORN": 0.26, "DAB": 0.26, "DAP": 0.26, "NLYS": 0.26,
}

# Residue classes for composition fractions.
POLAR_UNCHARGED_AAS = {"S", "T", "N", "Q"}
SMALL_AAS = {"G", "A", "S"}
ANIONIC_AAS = {"D", "E"}

# Angle between consecutive residues of an alpha helix (degrees); the
# hydrophobic moment is the vector sum of the residue hydrophobicities around
# the helical wheel at this angle.
HELIX_ANGLE_DEG: float = 100.0

# Non-standard residues are named in three-letter form in the database, while
# every property table here is keyed by single letter.
THREE_LETTER_CODE: dict[str, str] = {
    "ALA": "A", "ARG": "R", "ASN": "N", "ASP": "D", "CYS": "C",
    "GLN": "Q", "GLU": "E", "GLY": "G", "HIS": "H", "ILE": "I",
    "LEU": "L", "LYS": "K", "MET": "M", "PHE": "F", "PRO": "P",
    "SER": "S", "THR": "T", "TRP": "W", "TYR": "Y", "VAL": "V",
}


# =============================================================================
# Core Chemistry Functions
# =============================================================================

def _normalize_residue(name: str) -> str:
    """Strip stereochemistry/N-methylation prefixes before a property lookup.

    'D-' is stereochemistry and 'ME-' is N-methylation; neither changes a side
    chain's charge or polarity, so D-Orn and Me-Arg must resolve to Orn and Arg.
    Only leading prefixes are stripped: a *suffix* such as in 'Lys-C14' marks an
    acylated side chain, whose amine is no longer protonatable, so that residue
    must not resolve to lysine.
    """
    res = str(name).upper().strip()
    while True:
        for prefix in ("D-", "L-", "ME-", "N-ME-"):
            if res.startswith(prefix):
                res = res[len(prefix):]
                break
        else:
            break
    return THREE_LETTER_CODE.get(res, res)


def _parse_sequence_and_unusual(sequence: str, unusual_residues: str | None) -> list[str]:
    """Residue list with non-standard residues resolved to their real identity.

    The database stores a non-standard residue as 'X' in the sequence and its
    identity in a separate {position: name} map (1-indexed into the sequence).
    The named residue therefore *replaces* the placeholder rather than being
    appended: appending counts the residue twice and halves every per-residue
    average computed from this list.
    """
    seq = str(sequence).upper() if isinstance(sequence, str) else ""
    residues = list(seq)

    if isinstance(unusual_residues, str) and unusual_residues.strip():
        try:
            parsed = json.loads(unusual_residues.replace("'", '"'))
            for pos, res in parsed.items():
                idx = int(pos) - 1
                if 0 <= idx < len(residues):
                    residues[idx] = _normalize_residue(res)
                else:
                    residues.append(_normalize_residue(res))
        except Exception:
            pass
    return residues


def count_positive_residues(sequence: str, unusual_residues: str | None = None) -> int:
    """Number of cationic residues, including non-standard ones (Orn, Dab, ...)."""
    return sum(
        1 for r in _parse_sequence_and_unusual(sequence, unusual_residues)
        if r in BASIC_AA_PKA
    )


def count_negative_residues(sequence: str, unusual_residues: str | None = None) -> int:
    """Number of anionic residues (Asp, Glu), including non-standard ones."""
    return sum(
        1 for r in _parse_sequence_and_unusual(sequence, unusual_residues)
        if r in ("D", "E")
    )


def count_ionizable_groups(sequence: str, unusual_residues: str | None = None) -> dict[str, dict[str, int]]:
    """
    Count the number of acidic and basic groups in a peptide sequence,
    including unusual amino acids parsed from the JSON string.
    """
    seq = str(sequence).upper() if isinstance(sequence, str) else ""
    
    counts = {
        "acidic": {aa: seq.count(aa) for aa in ACIDIC_AA_PKA if len(aa) == 1},
        "basic": {aa: seq.count(aa) for aa in BASIC_AA_PKA if len(aa) == 1},
    }
    
    # Initialize multi-letter keys to 0
    for aa in ACIDIC_AA_PKA:
        if len(aa) > 1: counts["acidic"][aa] = 0
    for aa in BASIC_AA_PKA:
        if len(aa) > 1: counts["basic"][aa] = 0

    if isinstance(unusual_residues, str) and unusual_residues.strip():
        try:
            parsed = json.loads(unusual_residues.replace("'", '"'))
            for _, res in parsed.items():
                res = _normalize_residue(res)
                if res in ACIDIC_AA_PKA:
                    counts["acidic"][res] = counts["acidic"].get(res, 0) + 1
                elif res in BASIC_AA_PKA:
                    counts["basic"][res] = counts["basic"].get(res, 0) + 1
        except Exception:
            pass

    return counts


def calculate_total_charge(
    sequence: str,
    n_terminus: str | float | None = None,
    c_terminus: str | float | None = None,
    unusual_residues: str | None = None,
    ph: float = 7.4,
) -> float:
    """
    Calculate the net charge of a peptide at a given pH using
    the Henderson-Hasselbalch equation.

    Terminal modifications are accounted for:
      - Acylated N-terminus (e.g., "C12"): no free amine → removes +1 contribution.
      - Amidated C-terminus ("AMD"): no free carboxyl → removes -1 contribution.

    Args:
        sequence: Amino acid sequence (single-letter code).
        n_terminus: N-terminus modification code or None for free terminus.
        c_terminus: C-terminus modification code or None for free terminus.
        ph: pH for charge calculation (default 7.4, physiological).

    Returns:
        Net charge as a float. Positive = cationic, negative = anionic.
    """
    if not isinstance(sequence, str) or not sequence:
        return 0.0

    ionizable = count_ionizable_groups(sequence, unusual_residues)
    charge = 0.0

    # Acidic side chains (deprotonated at high pH → negative)
    for aa, count in ionizable["acidic"].items():
        charge -= count / (1 + 10 ** (ACIDIC_AA_PKA[aa] - ph))

    # Basic side chains (protonated at low pH → positive)
    for aa, count in ionizable["basic"].items():
        charge += count / (1 + 10 ** (ph - BASIC_AA_PKA[aa]))

    # N-terminus: free amine adds +1 unless acylated
    n_is_modified = isinstance(n_terminus, str) and n_terminus in N_TERMINUS_MODIFICATIONS
    if not n_is_modified:
        charge += 1 / (1 + 10 ** (ph - N_TERMINUS_PKA))

    # C-terminus: free carboxyl adds -1 unless amidated
    c_is_amidated = isinstance(c_terminus, str) and c_terminus.upper() == "AMD"
    if not c_is_amidated:
        charge -= 1 / (1 + 10 ** (C_TERMINUS_PKA - ph))

    return charge


def calculate_positive_charge(
    sequence: str,
    n_terminus: str | float | None = None,
    unusual_residues: str | None = None,
    ph: float = 7.4,
) -> float:
    """
    Positive charge at a given pH: the cationic half of calculate_total_charge.

    Every basic group is weighted by the fraction of it that is protonated at
    that pH (Henderson-Hasselbalch), so a lysine or arginine counts ~1 and a
    histidine counts ~0.04 at pH 7.4, and a free N-terminal amine is included
    (an acylated one is not). Acidic groups and the C-terminus are left out, so
    aspartate and glutamate do not cancel lysine and arginine.

    This replaces the plain count of K/R/H residues, which treated histidine
    like lysine although it is almost uncharged at physiological pH.
    """
    if not isinstance(sequence, str) or not sequence:
        return 0.0
    charge = sum(
        count / (1 + 10 ** (ph - BASIC_AA_PKA[aa]))
        for aa, count in count_ionizable_groups(sequence, unusual_residues)["basic"].items()
    )
    if not (isinstance(n_terminus, str) and n_terminus in N_TERMINUS_MODIFICATIONS):
        charge += 1 / (1 + 10 ** (ph - N_TERMINUS_PKA))
    return charge


def calculate_logp_logd(
    smiles: str,
    sequence: str,
    n_terminus: str | float | None = None,
    c_terminus: str | float | None = None,
    unusual_residues: str | None = None,
    ph: float = 7.4,
) -> tuple[float, float]:
    """
    Calculate LogP (partition coefficient) and LogD (distribution coefficient)
    for a peptide from its SMILES representation.

    LogP is computed via RDKit (Crippen method).
    LogD adjusts LogP for ionization state at the given pH using
    Henderson-Hasselbalch corrections for each ionizable group.
    A fixed empirical correction of -0.8 is applied for peptide backbone
    hydrogen bonding (Mannhold et al., 2009).

    Args:
        smiles: SMILES string of the molecule.
        sequence: Amino acid sequence (for ionization correction).
        n_terminus: N-terminus modification or None.
        c_terminus: C-terminus modification or None.
        ph: pH for LogD calculation (default 7.4).

    Returns:
        Tuple (logp, logd). Returns (nan, nan) if SMILES is invalid.
    """
    if not isinstance(smiles, str) or not smiles.strip():
        return np.nan, np.nan

    mol = Chem.MolFromSmiles(smiles)
    if mol is None:
        return np.nan, np.nan

    try:
        Chem.SanitizeMol(mol)
        logp = Descriptors.MolLogP(mol)
    except Exception:
        return np.nan, np.nan

    if not isinstance(sequence, str) or not sequence:
        return logp, logp

    # Ionization correction for LogD
    ionizable = count_ionizable_groups(sequence, unusual_residues)
    correction = 0.0

    for aa, count in ionizable["acidic"].items():
        correction -= count * math.log10(1 + 10 ** (ph - ACIDIC_AA_PKA[aa]))

    for aa, count in ionizable["basic"].items():
        correction -= count * math.log10(1 + 10 ** (BASIC_AA_PKA[aa] - ph))

    # Terminal corrections
    n_is_modified = isinstance(n_terminus, str) and n_terminus in N_TERMINUS_MODIFICATIONS
    if not n_is_modified:
        correction -= math.log10(1 + 10 ** (N_TERMINUS_PKA - ph))

    c_is_amidated = isinstance(c_terminus, str) and c_terminus.upper() == "AMD"
    if not c_is_amidated:
        correction -= math.log10(1 + 10 ** (ph - C_TERMINUS_PKA))

    # Empirical backbone hydrogen-bonding correction
    logd = logp + correction - 0.8

    return logp, logd


def calculate_hydrophobicity(sequence: str, unusual_residues: str | None = None) -> float:
    """Calculate mean Kyte-Doolittle hydrophobicity."""
    residues = _parse_sequence_and_unusual(sequence, unusual_residues)
    if not residues:
        return 0.0
    total = sum(KYTE_DOOLITTLE.get(r, 0.0) for r in residues)
    return total / len(residues)


def calculate_boman_index(sequence: str, unusual_residues: str | None = None) -> float:
    """Calculate the Boman index (protein binding potential)."""
    residues = _parse_sequence_and_unusual(sequence, unusual_residues)
    if not residues:
        return 0.0
    total = sum(BOMAN_INDEX.get(r, 0.0) for r in residues)
    return total / len(residues)


def calculate_aromaticity(sequence: str, unusual_residues: str | None = None) -> float:
    """Calculate the fraction of aromatic residues."""
    residues = _parse_sequence_and_unusual(sequence, unusual_residues)
    if not residues:
        return 0.0
    aromatic_count = sum(1 for r in residues if r in AROMATIC_AAS)
    return aromatic_count / len(residues)


def calculate_mean_scale(
    sequence: str, scale: dict[str, float], unusual_residues: str | None = None
) -> float:
    """Mean per-residue value of an arbitrary property scale."""
    residues = _parse_sequence_and_unusual(sequence, unusual_residues)
    if not residues:
        return 0.0
    return sum(scale.get(r, 0.0) for r in residues) / len(residues)


def calculate_hydrophobic_moment(
    sequence: str,
    unusual_residues: str | None = None,
    scale: dict[str, float] = EISENBERG,
    angle_deg: float = HELIX_ANGLE_DEG,
) -> float:
    """Mean hydrophobic moment (Eisenberg) of the sequence as an ideal helix.

    Measures amphipathicity: how strongly the hydrophobic residues cluster on
    one face of the helix. Two peptides with the same mean hydrophobicity can
    differ widely here, and it is the property that lets a cationic peptide
    partition into a membrane.
    """
    residues = _parse_sequence_and_unusual(sequence, unusual_residues)
    if not residues:
        return 0.0
    angles = np.deg2rad(angle_deg) * np.arange(len(residues))
    h = np.array([scale.get(r, 0.0) for r in residues])
    return float(np.hypot((h * np.cos(angles)).sum(), (h * np.sin(angles)).sum()) / len(residues))


def calculate_fraction_hydrophobic(sequence: str, unusual_residues: str | None = None) -> float:
    """Fraction of residues with a hydrophobic side chain (A, V, I, L, M, F, W, C)."""
    residues = _parse_sequence_and_unusual(sequence, unusual_residues)
    if not residues:
        return 0.0
    return sum(1 for r in residues if r in HYDROPHOBIC_AAS) / len(residues)


def calculate_aliphatic_index(sequence: str, unusual_residues: str | None = None) -> float:
    """Aliphatic index (Ikai, 1980): volume of aliphatic side chains, per 100 residues."""
    residues = _parse_sequence_and_unusual(sequence, unusual_residues)
    if not residues:
        return 0.0
    n = len(residues)
    pct = lambda aa: 100.0 * sum(1 for r in residues if r == aa) / n
    return pct("A") + 2.9 * pct("V") + 3.9 * (pct("I") + pct("L"))


def calculate_polarity_descriptors(smiles: str) -> tuple[float, float, float]:
    """TPSA, H-bond donors and H-bond acceptors from the SMILES (RDKit).

    These complement LogP: LogP says how much of the molecule is greasy, TPSA
    and the H-bond counts say how much is available to interact with water or
    lipid headgroups. Returns (nan, nan, nan) if the SMILES is invalid.
    """
    if not isinstance(smiles, str) or not smiles.strip():
        return np.nan, np.nan, np.nan
    mol = Chem.MolFromSmiles(smiles)
    if mol is None:
        return np.nan, np.nan, np.nan
    try:
        return (
            Descriptors.TPSA(mol),
            float(Descriptors.NumHDonors(mol)),
            float(Descriptors.NumHAcceptors(mol)),
        )
    except Exception:
        return np.nan, np.nan, np.nan



def calculate_residue_fraction(
    sequence: str, residue_set: set[str], unusual_residues: str | None = None
) -> float:
    """Fraction of residues that belong to ``residue_set``."""
    residues = _parse_sequence_and_unusual(sequence, unusual_residues)
    if not residues:
        return 0.0
    return sum(1 for r in residues if r in residue_set) / len(residues)


def calculate_known_mean_scale(
    sequence: str, scale: dict[str, float], unusual_residues: str | None = None
) -> float:
    """Mean of a scale over the residues it covers, skipping unknown ones.

    ``calculate_mean_scale`` counts an unknown residue as 0, which is neutral
    for a centred hydrophobicity scale but would bias a volume towards zero.
    """
    values = [scale[r] for r in _parse_sequence_and_unusual(sequence, unusual_residues) if r in scale]
    return float(np.mean(values)) if values else 0.0


def calculate_fraction_nonstandard(sequence: str, unusual_residues: str | None = None) -> float:
    """Fraction of residues that are not one of the 20 standard amino acids."""
    residues = _parse_sequence_and_unusual(sequence, unusual_residues)
    if not residues:
        return 0.0
    return sum(1 for r in residues if r not in KYTE_DOOLITTLE or len(r) > 1) / len(residues)


def calculate_isoelectric_point(
    sequence: str,
    n_terminus: str | float | None = None,
    c_terminus: str | float | None = None,
    unusual_residues: str | None = None,
) -> float:
    """pH at which the net charge is zero, by bisection on the charge function."""
    lo, hi = 0.0, 14.0
    for _ in range(30):
        mid = (lo + hi) / 2
        if calculate_total_charge(sequence, n_terminus, c_terminus, unusual_residues, ph=mid) > 0:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def calculate_shape_descriptors(smiles: str) -> tuple[float, float, float, float, float]:
    """Molar refractivity, rotatable bonds, Csp3 fraction, Labute ASA, heavy atoms.

    Returns five NaN if the SMILES is invalid.
    """
    bad = (np.nan,) * 5
    if not isinstance(smiles, str) or not smiles.strip():
        return bad
    mol = Chem.MolFromSmiles(smiles)
    if mol is None:
        return bad
    try:
        from rdkit.Chem import Crippen, Lipinski, rdMolDescriptors
        return (
            Crippen.MolMR(mol),
            float(Lipinski.NumRotatableBonds(mol)),
            rdMolDescriptors.CalcFractionCSP3(mol),
            rdMolDescriptors.CalcLabuteASA(mol),
            float(mol.GetNumHeavyAtoms()),
        )
    except Exception:
        return bad
