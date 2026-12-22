# Antibiotic use and bloodstream pathogen resistance in the WHO African Region

Code and outputs for the article:

> Mukantwari E, Nkurikiyeyezu K, Rujeni N. *Integrated analysis of Antibiotic use and Pathogen Resistance trends reveals increasing Constrained Treatment Options for Severe Bloodstream infections in Africa.*

This is an ecological study of aggregated data from the WHO Global Antimicrobial Resistance and Use Surveillance System (GLASS). It covers antibiotic consumption in 2016–2023 and resistance in bloodstream infections in 2020–2023. The data contain no patient-level information.

## Folders

| Folder | Contents |
| --- | --- |
| `data/` | The list of WHO files needed, in [DATA_SOURCES.md](data/DATA_SOURCES.md). The data themselves are not included. |
| `notebooks/` | The analysis, in the order it runs |
| `outputs/` | Tables (CSV) and figures (PNG and PDF) made by the notebooks |

## Notebooks

| Notebook | Produces |
| --- | --- |
| `01_prepare_data.ipynb` | Clean resistance and consumption datasets |
| `02_resistance_and_trends.ipynb` | Tables 2–5, S2 and S3; Figures 4 and 5 |
| `03_consumption_and_resistance.ipynb` | Figures 3 and 6 |
| `04_ecological_models.ipynb` | Tables 6, S1 and S4–S14; Figure S1 |
| `05_check_against_manuscript.ipynb` | Compares the main calculated results with the numbers in the paper |

Table 1 and Figures 1 and 2 are not made by code. The counts shown in Figure 2 are in `outputs/tables/Table_S1.csv`. The layout of the figures here may differ from the published versions.

## How to run

The analysis for the article was done in Python 3.11.5. The notebooks also give the same results in Python 3.9 and 3.13.

1. Install [Anaconda](https://www.anaconda.com/download) or Python 3.9 or later.
2. Download this repository and open a terminal in its folder.
3. Get the WHO files and put them in the folders listed in [DATA_SOURCES.md](data/DATA_SOURCES.md).
4. Run `pip install -r requirements.txt`.
5. Run `jupyter notebook` and open the `notebooks` folder.
6. Run notebooks 1 to 5 in order. In each one, restart the kernel and run all cells. Notebook 1 makes the clean datasets in `data/processed/`, and notebook 4 adds the matched ones.

## Two sets of pathogen–antibiotic combinations

Notebook 4 runs the matched consumption–resistance models on two sets, because the result depends on which combinations are included:

- **All-combination set:** every pathogen–antibiotic combination.
- **High-resistance set:** 13 combinations with at least 30 susceptibility test results and pooled resistance of at least 50%, without minocycline in *Acinetobacter* spp.

`outputs/tables/Table_S13.csv` shows both results side by side.

## Points to know when reusing the data

- The raw consumption file repeats values across its rows. Adding up the raw rows inflates consumption, so notebook 1 keeps one value per country, year, ATC4 class and route.
- GLASS also reports a combined third-generation cephalosporin indicator for *E. coli*. It stays in `amr_clean.csv` (62 of 1,241 records) but left out of every analysis, because those antibiotics are also reported singly.
- Resistance is reported separately for each pathogen–antibiotic combination. The data cannot show whether the same isolates were resistant to several antibiotics.
- The countries reporting to GLASS changed from year to year.

## Licence and citation

The code is under the [MIT License](LICENSE). The licence does not cover WHO's data. See [DATA_SOURCES.md](data/DATA_SOURCES.md) for where to get them and WHO's terms. WHO has not reviewed or endorsed this work.

To cite this repository, use **Cite this repository** on its GitHub page.
