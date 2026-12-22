# Data sources

The analysis uses aggregated surveillance data from the World Health Organization (WHO) Global Antimicrobial Resistance and Use Surveillance System (GLASS), downloaded from the GLASS dashboard: <https://worldhealthorg.shinyapps.io/glass-dashboard/>

**The WHO data are not included in this repository**, because we have not confirmed that WHO's terms allow the files and our cleaned versions to be republished.

## Files needed

Open the dashboard and use its top menu:

- **Global AMR data** for the resistance and testing coverage files
- **Global AMU data** for the consumption file

Use the dashboard address above. Addresses copied from an open page contain a `_w_...` part that changes between visits.

Create the folders if they do not exist, and use exactly these file names.

| File | Contents | Filters |
| --- | --- | --- |
| `data/raw/amr/Resistance_to_antibiotics_<year>_<pathogen>.csv` (16 files) | Susceptibility test results and resistant isolates, by country and antibiotic | African Region; bloodstream; one pathogen and one year per file |
| `data/raw/amr/AST_Regional_testing_Coverage.csv` | Bloodstream infections reported and tested, by year and pathogen | African Region; bloodstream |
| `data/raw/amu/Master_AMU_dataset.csv` | Antimicrobial consumption by country, year, ATC4 class, route and AWaRe category, 2016–2023 | All WHO regions |

- `<year>` is 2020, 2021, 2022 or 2023.
- `<pathogen>` is `Acinetobacterspp`, `EColi`, `KPneumoniae` or `Salmonellaspp`.

The resistance files were downloaded one by one. The consumption file was a single download.

## Dates

The exact download dates were not recorded. The authors' copies were last modified on these dates, which may be later than the download:

| File | Last modified |
| --- | --- |
| 16 resistance files | 5 November 2025 |
| Testing coverage file | 10 March 2026 |
| Consumption file | 5 December 2026 |

WHO updates the dashboard, so files downloaded now may differ from the ones used here. [CHECKSUMS.txt](CHECKSUMS.txt) lists the SHA-256 checksum of each file used. A file with the same checksum is identical.

## Terms of use

Check WHO's terms before you reuse the data: <https://www.who.int/about/policies/publishing/data-policy/terms-and-conditions>. Questions about GLASS data can be sent to glass@who.int.
