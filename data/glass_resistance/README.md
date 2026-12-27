# Resistance files (not included)

Source: WHO GLASS dashboard, https://worldhealthorg.shinyapps.io/glass-dashboard/

The study used files downloaded on 5 November 2025. Download one CSV file for each pathogen and year (16 files) with these filters:

- Region: African Region
- Infection type: Bloodstream
- Pathogen: *Acinetobacter* spp., *Escherichia coli*, *Klebsiella pneumoniae* or *Salmonella* spp.
- Year: 2020, 2021, 2022 or 2023

The year is not written inside the file, so it must be in the file name. Save the files in this folder as:

| Year | Files |
|---|---|
| 2020 | `Resistance_to_antibiotics_2020_Acinetobacterspp.csv`, `..._2020_EColi.csv`, `..._2020_KPneumoniae.csv`, `..._2020_Salmonellaspp.csv` |
| 2021 | the same four names with `2021` |
| 2022 | the same four names with `2022` |
| 2023 | the same four names with `2023` |

Do not edit the files. The code skips the notes and summary tables at the top, and reads the country table that starts with these columns:

`Specimen, PathogenName, AntibioticName, Iso3, CountryTerritoryArea, WHORegionName, InterpretableAST, Resistant, ResistancePercentage`
