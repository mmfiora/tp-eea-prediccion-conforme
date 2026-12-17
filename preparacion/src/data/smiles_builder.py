"""
Rebuild SMILES for peptide amphiphiles that the database left without one.

DBAASP gives no SMILES for amphiphiles containing non-standard residues, so
every descriptor computed from the structure (LogP, TPSA, hydrogen-bond counts,
...) is undefined for them. This module assembles the structure from the
information that is stored: the acyl tail (N-terminus), the sequence, the map of
non-standard residues and the C-terminus.

A residue or terminus that is not tabulated here makes the builder return None,
and the compound is left without a structure rather than guessed. Stereochemistry
is ignored: D- and L-forms have the same constitution and the same descriptors.

What the builder cannot do is close a ring. Nothing in the fields it reads says
which compounds are cyclic -- ``complexity`` is 'Monomer' for every compound and
``synthesis_type`` says 'Synthetic' even for the polymyxins -- and the ring of a
polymyxin is not head-to-tail anyway: it closes from the C-terminal carbonyl onto
the side-chain amine of a Dab residue, leaving three of the ten residues outside
it. Those compounds come out as the open chain, one water heavier.

The rebuilt mass is NOT checked against the mass the database reports: that field
is empty in release 4. Compare against the mass of the distributed SMILES instead
when one is available; that is what turned up the leucinol case below.
"""

# Necesario para el Python 3.9 del cluster: sin esto, las anotaciones
# `str | None` se evaluan al definir la funcion y PEP 604 es 3.10+.
from __future__ import annotations

import json
import logging

import pandas as pd
from rdkit import Chem
from rdkit.Chem import Descriptors

logger = logging.getLogger(__name__)

# Side chains of the 20 standard residues, attached to the alpha carbon.
SIDE_CHAIN: dict[str, str] = {
    "A": "C", "V": "C(C)C", "L": "CC(C)C", "I": "C(C)CC",
    "F": "Cc1ccccc1", "W": "Cc1c[nH]c2ccccc12", "M": "CCSC",
    "S": "CO", "T": "C(C)O", "C": "CS", "Y": "Cc1ccc(O)cc1",
    "N": "CC(N)=O", "Q": "CCC(N)=O", "D": "CC(=O)O", "E": "CCC(=O)O",
    "K": "CCCCN", "R": "CCCNC(N)=N", "H": "Cc1c[nH]cn1",
}

# Non-standard residues that keep the usual N-C(side)-C(=O) backbone.
UNUSUAL_SIDE_CHAIN: dict[str, str] = {
    "DAB": "CCN", "ORN": "CCCN", "DAP": "CN",
    "AIB": None,                      # two methyls, handled below
    "NLE": "CCCC", "NLEU": "CCCC", "ABU": "CC",
    "4-F-PHE": "Cc1ccc(F)cc1", "PHE(NH2)": "Cc1ccc(N)cc1",
    "BIP": "Cc1ccc(cc1)-c1ccccc1",
    "ACM-CYS": "CSCNC(C)=O", "DAB(AC)": "CCNC(C)=O",
}

# Residues with a different backbone, as complete fragments.
UNUSUAL_FRAGMENT: dict[str, str] = {
    "AIB": "NC(C)(C)C(=O)",
    "NLYS": "N(CCCCN)CC(=O)",        # peptoid lysine: the side chain sits on N
    "BALA": "NCCC(=O)",               # beta-alanine
    "4-HYP": "N1CC(O)CC1C(=O)",
    "12-NH2-C12": "N" + "C" * 11 + "C(=O)",
}

THREE_LETTER: dict[str, str] = {
    "ALA": "A", "ARG": "R", "ASN": "N", "ASP": "D", "CYS": "C", "GLN": "Q",
    "GLU": "E", "GLY": "G", "HIS": "H", "ILE": "I", "LEU": "L", "LYS": "K",
    "MET": "M", "PHE": "F", "PRO": "P", "SER": "S", "THR": "T", "TRP": "W",
    "TYR": "Y", "VAL": "V",
}

# Acylated lysine, e.g. LYS-C14: the epsilon amine carries an acyl chain whose
# length is the number after "C" (carbonyl carbon included).
_LYS_ACYL_PREFIX = "LYS-C"

C_TERMINUS: dict[str, str] = {
    "AMD": "N", "": "O", "NAN": "O",
    "OME": "OC", "PEA": "NCCc1ccccc1", "SPRD": "NCCCNCCCCN",
}


def _normalize(name: str) -> tuple[str, bool]:
    """Strip stereo/N-methyl prefixes; return (core name, n_methylated)."""
    res = str(name).upper().strip().replace("Β", "B").replace("Γ", "G")
    n_methyl = False
    while True:
        for prefix in ("D-", "L-"):
            if res.startswith(prefix):
                res = res[len(prefix):]
                break
        else:
            if res.startswith("ME-"):
                res, n_methyl = res[3:], True
                continue
            break
    return THREE_LETTER.get(res, res), n_methyl


def _residue_fragment(core: str, n_methyl: bool = False) -> str | None:
    """Fragment N-C(side)-C(=O) for one residue, or None if it is not tabulated."""
    if core in UNUSUAL_FRAGMENT:
        return UNUSUAL_FRAGMENT[core]
    nitrogen = "N(C)" if n_methyl else "N"
    if core == "G":
        return f"{nitrogen}CC(=O)"
    if core == "P":
        return "N1CCCC1C(=O)"
    side = SIDE_CHAIN.get(core)
    if side is None and UNUSUAL_SIDE_CHAIN.get(core):
        side = UNUSUAL_SIDE_CHAIN[core]
    if side is None and core.startswith(_LYS_ACYL_PREFIX) and core[len(_LYS_ACYL_PREFIX):].isdigit():
        # epsilon-acylated lysine: the number is the acyl chain length, carbonyl included
        side = "CCCCNC(=O)" + "C" * (int(core[len(_LYS_ACYL_PREFIX):]) - 1)
    if side is None:
        return None
    return f"{nitrogen}C({side})C(=O)"


def build_smiles(
    sequence: str,
    unusual_residues: str | None,
    n_terminus: str | None,
    c_terminus: str | None,
) -> str | None:
    """SMILES of an N-acylated peptide, or None if any part is not tabulated."""
    if not isinstance(sequence, str) or not sequence:
        return None
    unusual: dict[int, str] = {}
    if isinstance(unusual_residues, str) and unusual_residues.strip():
        try:
            unusual = {int(k): v for k, v in json.loads(unusual_residues.replace("'", '"')).items()}
        except Exception:
            return None

    fragments = []
    for i, ch in enumerate(sequence, start=1):
        if i in unusual:
            core, n_methyl = _normalize(unusual[i])
            frag = _residue_fragment(core, n_methyl)
        else:
            frag = _residue_fragment(ch.upper())
        if frag is None:
            return None
        fragments.append(frag)

    cap_key = "" if not isinstance(c_terminus, str) else c_terminus.upper().strip()
    if cap_key == "LEUOL":
        # A leucinol residue follows the sequence: the last carbonyl of the chain
        # bonds to its nitrogen, and in place of its own carbonyl it carries a
        # CH2OH. Reading it instead as "turn the last residue into an alcohol"
        # loses one whole leucine (113.2 Da).
        if not fragments[-1].endswith("C(=O)"):
            return None
        fragments.append("NC(CC(C)C)CO")
        cap = ""
    elif cap_key in C_TERMINUS:
        cap = C_TERMINUS[cap_key]
    else:
        return None

    acyl = ""
    if isinstance(n_terminus, str) and n_terminus.strip():
        nt = n_terminus.strip().upper()
        if nt.startswith("C") and nt[1:].isdigit():
            acyl = "C" * int(nt[1:]) + "(=O)"
        else:
            return None
    return acyl + "".join(fragments) + cap


def rebuild_structures(df: pd.DataFrame) -> pd.DataFrame:
    """Rebuild the structure of every compound with one method.

    Two database fields cannot be trusted for this dataset: SMILES is empty for
    every amphiphile with a non-standard residue, and ``molecular_weight`` includes
    the acyl tail for C16 compounds but not for most other tails (the stored value
    matches the full molecule for 86% of C16 compounds and the tail-less peptide
    for 74-100% of C10, C12, C14, C18 and C20 ones). Descriptors built from them
    would therefore encode the tail class and, for 28% of the records, be undefined.

    Every compound whose residues and termini are tabulated gets ``smiles`` and
    ``molecular_weight`` recomputed from the rebuilt structure
    (``structure_source`` = 'rebuilt'); the others are marked 'unbuildable' so the
    caller can drop them instead of guessing a structure.
    """
    df = df.copy()
    keys = ["sequence", "unusual_residues", "n_terminus", "c_terminus"]
    cache: dict[tuple, tuple[str, float] | None] = {}
    for key, _ in df.groupby(keys, dropna=False):
        smi = build_smiles(*[None if (isinstance(k, float) and pd.isna(k)) else k for k in key])
        mol = Chem.MolFromSmiles(smi) if smi else None
        cache[key] = (smi, Descriptors.MolWt(mol)) if mol is not None else None

    smiles, mw, source = [], [], []
    for key, orig_smiles, orig_mw in zip(
        zip(*(df[k] for k in keys)), df["smiles"], df["molecular_weight"]
    ):
        hit = cache.get(key)
        if hit is None:
            smiles.append(orig_smiles); mw.append(orig_mw); source.append("unbuildable")
        else:
            smiles.append(hit[0]); mw.append(hit[1]); source.append("rebuilt")
    df["smiles"], df["molecular_weight"], df["structure_source"] = smiles, mw, source
    n_ok = sum(1 for v in cache.values() if v)
    logger.info("Rebuilt the structure of %d of %d distinct compounds.", n_ok, len(cache))
    return df
