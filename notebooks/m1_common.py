"""Shared settings and functions for the notebooks."""
import csv
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm
import statsmodels.formula.api as smf
from scipy.stats import norm

# ---------------------------------------------------------------- folders
ROOT = next(p for p in [Path.cwd(), *Path.cwd().parents] if (p / "expected").is_dir() and (p / "data").is_dir())
DATA, OUT, EXPECTED = ROOT / "data", ROOT / "outputs", ROOT / "expected"
TABLES, FIGURES, CLEAN = OUT / "tables", OUT / "figures", OUT / "data"
for folder in (TABLES, FIGURES, CLEAN):
    folder.mkdir(parents=True, exist_ok=True)

# ---------------------------------------------------------------- classification
# antibiotic: (therapeutic class, WHO AWaRe 2023 category, ATC4 class used for linkage)
ANTIBIOTICS = {
    "Ampicillin": ("Penicillins", "Access", "J01CA"),
    "Co-trimoxazole": ("Co-trimoxazole", "Access", "J01EE"),
    "Gentamicin": ("Aminoglycosides", "Access", "J01GB"),
    "Amikacin": ("Aminoglycosides", "Access", "J01GB"),
    "Minocycline": ("Tetracyclines", "Watch", None),       # limited country coverage, not linked
    "Ceftriaxone": ("Cephalosporins", "Watch", "J01DD"),
    "Cefotaxime": ("Cephalosporins", "Watch", "J01DD"),
    "Ceftazidime": ("Cephalosporins", "Watch", "J01DD"),
    "Cefepime": ("Cephalosporins", "Watch", "J01DE"),
    "Ciprofloxacin": ("Fluoroquinolones", "Watch", "J01MA"),
    "Levofloxacin": ("Fluoroquinolones", "Watch", "J01MA"),
    "Imipenem": ("Carbapenems", "Watch", "J01DH"),
    "Meropenem": ("Carbapenems", "Watch", "J01DH"),
    "Ertapenem": ("Carbapenems", "Watch", "J01DH"),
    "Colistin": ("Polymyxins", "Reserve", "J01XB"),
    "Tigecycline": ("Glycylcyclines", "Reserve", None),    # no separate ATC4 class in the use data
}
CLASS_ORDER = ["Penicillins", "Co-trimoxazole", "Aminoglycosides", "Tetracyclines", "Cephalosporins",
               "Fluoroquinolones", "Carbapenems", "Polymyxins", "Glycylcyclines"]
LINKED_ATC4 = sorted({v[2] for v in ANTIBIOTICS.values() if v[2]})


def atc4_to_class(code):
    """Therapeutic class of an ATC4 code in the antibiotic-use file (None if not studied)."""
    single = {"J01EE": "Co-trimoxazole", "J01GB": "Aminoglycosides", "J01AA": "Tetracyclines",
              "J01MA": "Fluoroquinolones", "J01DH": "Carbapenems", "J01XB": "Polymyxins"}
    if code in single:
        return single[code]
    if code.startswith("J01C"):
        return "Penicillins"
    if code in ("J01DB", "J01DC", "J01DD", "J01DE"):
        return "Cephalosporins"
    return None


COUNTRY = {
    "BEN": "Benin", "BFA": "Burkina Faso", "CIV": "Côte d’Ivoire", "CMR": "Cameroon",
    "COD": "Democratic Republic of the Congo", "DZA": "Algeria", "ETH": "Ethiopia", "GAB": "Gabon",
    "GHA": "Ghana", "KEN": "Kenya", "LBR": "Liberia", "MDG": "Madagascar", "MLI": "Mali",
    "MOZ": "Mozambique", "MUS": "Mauritius", "MWI": "Malawi", "NAM": "Namibia", "NGA": "Nigeria",
    "RWA": "Rwanda", "SEN": "Senegal", "SWZ": "Eswatini", "TZA": "United Republic of Tanzania",
    "UGA": "Uganda", "ZAF": "South Africa", "ZMB": "Zambia"}
SUBREGION = {
    "West Africa": ["BEN", "BFA", "CIV", "GHA", "LBR", "MLI", "NGA"],
    "East Africa": ["ETH", "KEN", "RWA", "TZA", "UGA"],
    "Southern Africa": ["SWZ", "MDG", "MWI", "MUS", "MOZ", "NAM", "ZAF", "ZMB"],
    "Central Africa": ["CMR", "COD"],
    "North Africa": ["DZA"]}


# ---------------------------------------------------------------- small helpers
def wilson(x, n):
    """95% Wilson confidence interval of a proportion, in percent."""
    z = norm.ppf(0.975)
    p, d = x / n, 1 + z * z / n
    mid, half = p + z * z / (2 * n), z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return 100 * (mid - half) / d, 100 * (mid + half) / d


def pct_ci(x, n):
    low, high = wilson(x, n)
    return f"{100 * x / n:.1f} ({low:.1f}–{high:.1f})"


def p_text(p):
    return "<0.001" if p < 0.001 else f"{p:.3f}"


def minus(s):
    return s.replace("-", "−")


def save_table(name, header, rows):
    """Save as CSV (opens in Excel) and return it for display."""
    rows = [[str(v) for v in r] for r in rows]
    with open(TABLES / f"{name}.csv", "w", encoding="utf-8-sig", newline="") as f:
        csv.writer(f).writerows([header] + rows)
    return pd.DataFrame(rows, columns=header)


def save_text_values(values):
    """Add values quoted in the text to outputs/text_values.csv."""
    path = OUT / "text_values.csv"
    old = dict(pd.read_csv(path, dtype=str, encoding="utf-8-sig").values) if path.exists() else {}
    old.update({k: str(v) for k, v in values.items()})
    pd.DataFrame(sorted(old.items()), columns=["item", "value"]).to_csv(path, index=False, encoding="utf-8-sig")


# ---------------------------------------------------------------- models
def trend(d, adjusted):
    """Odds ratio of resistance per year: binomial GLM weighted by the number of tests,
    with country-clustered standard errors. Adjusted = country and pathogen–antibiotic combination."""
    z = d.reset_index(drop=True).copy()
    z["p"], z["t"], z["pair"] = z.Resistant / z.Tested, z.Year - 2020, z.Pathogen + "|" + z.Antibiotic
    formula = "p ~ t" + (" + C(Iso3) + C(pair)" if adjusted else "")
    m = smf.glm(formula, z, family=sm.families.Binomial(), var_weights=z.Tested).fit()
    X, w, mu = m.model.exog, z.Tested.values, np.asarray(m.mu)
    bread = np.linalg.pinv(X.T @ (X * (w * mu * (1 - mu))[:, None]))
    score = pd.DataFrame(X * (w * (z.p.values - mu))[:, None]).groupby(z.Iso3.values).sum().values
    g, n, k = len(score), len(z), np.linalg.matrix_rank(X)
    V = bread @ (score.T @ score) @ bread * g / (g - 1) * (n - 1) / (n - k)
    j = m.model.exog_names.index("t")
    b, se = m.params.iloc[j], np.sqrt(V[j, j])
    return dict(OR=np.exp(b), low=np.exp(b - 1.96 * se), high=np.exp(b + 1.96 * se), p=2 * norm.sf(abs(b / se)))


def or_text(t, digits=2):
    return f"{t['OR']:.{digits}f} ({t['low']:.{digits}f}–{t['high']:.{digits}f})"


MAIN_MODEL = "Resistance ~ logDID + Rep10 + C(Iso3)"


def ols(formula, data, cluster=False):
    m = smf.ols(formula, data)
    if cluster:
        return m.fit(cov_type="cluster", cov_kwds={"groups": pd.factorize(data.Iso3)[0]})
    return m.fit(cov_type="HC3")


def ci_text(result, term):
    low, high = result.conf_int().loc[term]
    return minus(f"{low:.2f}") + " to " + minus(f"{high:.2f}")


def load_clean():
    """Tables made by notebook 01."""
    need = [CLEAN / f for f in ("resistance_1179.csv", "use_by_class.csv", "linked_538.csv")]
    if not all(f.exists() for f in need):
        raise FileNotFoundError("Run 01_prepare_data.ipynb first.")
    return [pd.read_csv(f, encoding="utf-8-sig") for f in need]
