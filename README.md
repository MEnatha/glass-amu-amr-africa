# Antibiotic use and bloodstream resistance in the WHO African Region

Analysis code for the manuscript:

> Mukantwari E, Nkurikiyeyezu K, Rujeni N. *High resistance to empirically used antibiotics against bloodstream infections in the WHO African Region: a multi-country ecological analysis of surveillance data.* Manuscript in preparation, 2026.

The study uses country-level data from the WHO Global Antimicrobial Resistance and Use Surveillance System (GLASS). The results describe surveillance patterns. **They must not be used to choose treatment for individual patients.**

## Data

The WHO files, and the record-level datasets made from them (cleaned and linked), are **not included**, because WHO's terms restrict passing its data to third parties. Notebook 01 rebuilds the datasets from the WHO files. Please get the files from WHO:

| Data | Where to get them | Where to put them |
|---|---|---|
| Bloodstream resistance, 2020 to 2023 (16 files) | [WHO GLASS dashboard](https://worldhealthorg.shinyapps.io/glass-dashboard/) | `data/glass_resistance/` ([file names and filters](data/glass_resistance/README.md)) |
| Antibiotic use, 2016 to 2023 (1 file) | [WHO GLASS dashboard](https://worldhealthorg.shinyapps.io/glass-dashboard/) | `data/glass_antibiotic_use/` ([columns needed](data/glass_antibiotic_use/README.md)) |
| Total antibiotic use by country | [WHO data service, indicator GLASSAMC_TC](https://ghoapi.azureedge.net/api/GLASSAMC_TC) | Run `python get_who_totals.py` ([details](data/who_totals/README.md)) |

More about GLASS: https://www.who.int/initiatives/glass. WHO's terms for using its data: https://www.who.int/about/policies/publishing/data-policy/terms-and-conditions

The two GLASS datasets were downloaded on 5 November 2025, and the WHO totals on 24 December 2026. WHO may update them. Files downloaded later may give slightly different results.

The map borders in `data/map/` come from [Natural Earth](https://www.naturalearthdata.com/) (public domain).

## How to run

Python 3.11 or 3.12.

```
python -m pip install -r requirements.txt
python get_who_totals.py
python run_all.py
```

Or open the notebooks in Jupyter and run them in order, from 01 to 05.

| Notebook | What it makes |
|---|---|
| `01_prepare_data.ipynb` | Cleaned and linked datasets, Table S1 |
| `02_resistance_tables.ipynb` | Tables 1 to 5, Tables S2 to S4, time trends |
| `03_use_and_resistance.ipynb` | Class-level comparison, Table 6, Tables S5 and S6, Figure 7, Figure S1 |
| `04_figures.ipynb` | Figures 1 to 6 |
| `05_check_against_manuscript.ipynb` | Compares your results with the tables and main numbers in the manuscript |

`notebooks/m1_common.py` holds the antibiotic classification and shared functions. `expected/` holds the manuscript's tables, used by notebook 05.

## Results

| Folder or file | What it holds |
|---|---|
| `outputs/figures/` | Figures 1 to 7 and Supplementary Figure S1 (PNG; Figures 1 to 7 also as TIFF) |
| `outputs/tables/` | Tables 1 to 6, Supplementary Tables S1 to S6, and the country totals shown in Figure 3 |
| `outputs/text_values.csv` | Main numbers quoted in the text |
| `outputs/check_result.csv` | Result of notebook 05: all values match the manuscript |

Running the notebooks writes these files again. It also makes `outputs/data/` (cleaned and linked datasets), which stays on your computer. Figures may differ slightly in layout from the published ones.

## Licence

The code is under the MIT licence (`LICENSE`). The licence does not cover WHO data. The use of WHO data does not imply that WHO endorses this work.

## Funding

Artificial Intelligence for Development (AI4D) programme, supported by the UK government and Canada's International Development Research Centre (IDRC).
