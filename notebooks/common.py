"""Shared paths, mappings and helper functions for the Manuscript 1 notebooks."""
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.formula.api as smf
from statsmodels.stats.proportion import proportion_confint

ROOT = Path(__file__).resolve().parent.parent
RAW_AMR = ROOT / "data" / "raw" / "amr"
RAW_AMU = ROOT / "data" / "raw" / "amu"
PROCESSED = ROOT / "data" / "processed"
TABLES = ROOT / "outputs" / "tables"
FIGURES = ROOT / "outputs" / "figures"
for folder in (PROCESSED, TABLES, FIGURES):
    folder.mkdir(parents=True, exist_ok=True)

# Third-generation cephalosporin summary that GLASS reports for E. coli.
# It is built from several antibiotics that are also reported singly, so the analysis leaves it out.
COMPOSITE = "Third generation cephalosporins resistance"

PATHOGENS = ["Klebsiella pneumoniae", "Escherichia coli", "Acinetobacter spp.", "Salmonella spp."]
CLASSES = ["Penicillins", "Co-trimoxazole", "Aminoglycosides", "Tetracyclines", "Cephalosporins",
           "Fluoroquinolones", "Carbapenems", "Polymyxins", "Glycylcyclines"]
AWARE = dict(zip(CLASSES, ["Access"] * 4 + ["Watch"] * 3 + ["Reserve"] * 2))
AWARE_COLOUR = {"Access": "#1baf7a", "Watch": "#eda100", "Reserve": "#4a3aa7", "Not classified": "#898781"}

# Individual antibiotic -> therapeutic class and ATC4 code.
# Tigecycline and minocycline have no ATC4 class of their own in the matched analysis.
ANTIBIOTICS = pd.DataFrame(
    [("Ampicillin", "Penicillins", "J01CA"), ("Co-trimoxazole", "Co-trimoxazole", "J01EE"),
     ("Amikacin", "Aminoglycosides", "J01GB"), ("Gentamicin", "Aminoglycosides", "J01GB"),
     ("Minocycline", "Tetracyclines", None), ("Cefotaxime", "Cephalosporins", "J01DD"),
     ("Ceftazidime", "Cephalosporins", "J01DD"), ("Ceftriaxone", "Cephalosporins", "J01DD"),
     ("Cefepime", "Cephalosporins", "J01DE"), ("Ciprofloxacin", "Fluoroquinolones", "J01MA"),
     ("Levofloxacin", "Fluoroquinolones", "J01MA"), ("Ertapenem", "Carbapenems", "J01DH"),
     ("Imipenem", "Carbapenems", "J01DH"), ("Meropenem", "Carbapenems", "J01DH"),
     ("Colistin", "Polymyxins", "J01XB"), ("Tigecycline", "Glycylcyclines", None)],
    columns=["AntibioticName", "Class", "ATC4"])

# ATC4 consumption class -> therapeutic class. J01XA (glycopeptides) is not a glycylcycline.
ATC4_CLASS = {"J01CA": "Penicillins", "J01CE": "Penicillins", "J01CF": "Penicillins", "J01CR": "Penicillins",
              "J01DB": "Cephalosporins", "J01DC": "Cephalosporins", "J01DD": "Cephalosporins",
              "J01DE": "Cephalosporins", "J01DI": "Cephalosporins", "J01DH": "Carbapenems",
              "J01GA": "Aminoglycosides", "J01GB": "Aminoglycosides", "J01MA": "Fluoroquinolones",
              "J01EE": "Co-trimoxazole", "J01XB": "Polymyxins", "J01AA": "Tetracyclines"}

SUBREGION = {"DZA": "North", "CMR": "Central", "COD": "Central"}
SUBREGION.update({c: "West" for c in ["BEN", "BFA", "CIV", "GHA", "LBR", "MLI", "NGA"]})
SUBREGION.update({c: "East" for c in ["ETH", "KEN", "RWA", "TZA", "UGA"]})
SUBREGION.update({c: "Southern" for c in ["MDG", "MOZ", "MUS", "MWI", "NAM", "SWZ", "ZAF", "ZMB"]})


def load_amr(include_composite=False):
    """Clean AMR records of individual antibiotics (1,179), or all 1,241 with the composite indicator."""
    data = pd.read_csv(PROCESSED / "amr_clean.csv")
    return data if include_composite else data[data.AntibioticName != COMPOSITE].copy()


def load_amu():
    """Clean antibacterial consumption: one row per country, year, ATC4 class and route."""
    return pd.read_csv(PROCESSED / "amu_atc4_clean.csv")


def pooled(data, by):
    """Pooled (weighted) resistance with Wilson 95% confidence intervals."""
    out = data.groupby(by).agg(Countries=("Iso3", "nunique"), Years=("Year", "nunique"),
                               Records=("Iso3", "size"), AST=("InterpretableAST", "sum"),
                               Resistant=("Resistant", "sum"))
    out["Pct"] = 100 * out.Resistant / out.AST
    low, high = proportion_confint(out.Resistant, out.AST, method="wilson")
    out["Lower95"], out["Upper95"] = 100 * low, 100 * high
    return out


def ols(formula, data, **fit):
    """OLS with HC3 robust standard errors by default. Returns the fit and a tidy table."""
    result = smf.ols(formula, data).fit(**(fit or {"cov_type": "HC3"}))
    ci = result.conf_int()
    table = pd.DataFrame({"Beta": result.params, "SE": result.bse, "Lower95": ci[0], "Upper95": ci[1],
                          "P": result.pvalues}).drop(index="Intercept")
    table["N"], table["R2"] = int(result.nobs), result.rsquared
    return result, table.rename_axis("Term").reset_index()


def save_figure(fig, name):
    """Save a figure as PNG and PDF."""
    fig.savefig(FIGURES / f"{name}.png", dpi=300, facecolor="white", bbox_inches="tight")
    fig.savefig(FIGURES / f"{name}.pdf", facecolor="white", bbox_inches="tight")
