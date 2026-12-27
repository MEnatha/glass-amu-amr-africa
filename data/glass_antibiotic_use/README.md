# Antibiotic use file (not included)

Source: WHO GLASS dashboard, antimicrobial use section, https://worldhealthorg.shinyapps.io/glass-dashboard/

Download the antimicrobial use dataset as one CSV file and save it in this folder as `Master_AMU_dataset.csv`. The study used the file downloaded on 5 November 2025, which covers all WHO regions and 2016 to 2023. The code selects the African Region. It holds, in each row, the use of one ATC4 class and the use of one AWaRe category for the same country, year and route.

The code needs these columns:

| Column | Meaning |
|---|---|
| `WHORegionCode` | WHO region (`AFR` is used) |
| `CountryIso3` | Three-letter country code |
| `Year` | Year |
| `AntimicrobialClass` | Rows that start with `Antibacterials` are used |
| `ATC4` | ATC4 class, for example `J01CA` |
| `RouteOfAdministration` | Route |
| `DID_ATC4` | Use of the ATC4 class (defined daily doses per 1000 inhabitants per day) |
| `AWaRe` | AWaRe category: `A` Access, `W` Watch, `R` Reserve, `O` not classified or not recommended |
| `DID_AWaRe` | Use of the AWaRe category (same unit) |

Each class value may be repeated for every AWaRe category. The code counts it once.

WHO may change the layout of the download. If a column has another name, rename it to match this table.
