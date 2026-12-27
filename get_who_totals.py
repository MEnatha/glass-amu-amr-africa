"""Download WHO's total antibiotic use by country and year (indicator GLASSAMC_TC). Run once:  python get_who_totals.py"""
import urllib.request
from pathlib import Path

URL = "https://ghoapi.azureedge.net/api/GLASSAMC_TC"
target = Path(__file__).resolve().parent / "data" / "who_totals" / "WHO_GLASSAMC_TC.json"
target.parent.mkdir(parents=True, exist_ok=True)
with urllib.request.urlopen(URL, timeout=60) as r:
    target.write_bytes(r.read())
print("Saved:", target)
