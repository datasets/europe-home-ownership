In Germany, 47% of people live in a home their household owns, the lowest share in the EU. In Slovakia and Romania more than nine in ten do. This dataset gives the share of people who own or rent their home in 35 European countries, every year since 2003 where there are figures.

Updated annually. The latest figures are for 2025.

## What stands out

- **Across the EU, about seven in ten people own their home.** Most of them, 44% of everyone, have no mortgage. Another 25% are still paying one.
- **In parts of the east, almost all homes are owned outright.** In Romania 93% own and only 1% have a mortgage. Albania, Bulgaria and Serbia look much the same. In Slovakia, though, a quarter of people live in a home with a mortgage.
- **In the north, most owners have a mortgage.** In the Netherlands and Norway, about six in ten people live in a home with a mortgage. In Denmark and Sweden it is nearly half.
- **Being poor matters far more in some countries than others.** In Finland, 73% of people above the poverty line own their home, and 25% of those below it. In Greece it is 70% and 68%.
- **Fewer people own than in 2010 in Greece, Finland and Spain.** Greece went from 77% to 69%, Finland from 74% to 67% and Spain from 80% to 74%. Poland went the other way, from 81% to 87%, and Italy from 73% to 77%.

## Data

### data/home-ownership.csv

One row per country and year, with the share of people who:

- own their home, split into those with and without a mortgage
- rent at market price, or pay less than that or nothing
- own their home, among people above and below the poverty line

`new_method` is `yes` in a year when Eurostat marks a change of method for the share of owners.

## Caveats

- **People are counted, not homes.** Everyone in a household counts, children included. A 25-year-old living with parents who own their home counts as living in an owned home.
- **Look for `new_method` before comparing years.** Germany's survey changed in 2020, so its fall from 53% in 2010 to 47% in 2025 isn't like for like. The countries named above for 2010 and 2025 have no such change in between.
- **"Reduced rent or free" covers different things.** It includes social housing, homes that come with a job and homes lent by family. Countries draw the line between market and reduced rent differently: Denmark and Sweden put almost every tenant under market rent. Compare those two columns with care.
- **The poverty line is relative.** It is 60% of the median income in each country, so it is a much higher income in Finland than in Romania.
- **These are survey estimates.** People in care homes, prisons and other institutions are left out. A change of a point or two in one year may be chance.
- **Some countries stop earlier.** Switzerland, where only 42% own their home, North Macedonia and Montenegro have figures to 2024, and Iceland to 2020. The United Kingdom (figures to 2018) and Kosovo (2018 only) are left out, because Eurostat doesn't allow commercial reuse of data for countries outside the EU, its candidates and the European Free Trade Association.

For the US, see [US Homeownership Rate](https://datahub.io/core/us-homeownership-rate). For the cost of a mortgage, see [Euro Area Mortgage Rates](https://datahub.io/core/euro-area-mortgage-rates).

## Source and licence

Source: Eurostat, EU statistics on income and living conditions, table [ilc_lvho02](https://ec.europa.eu/eurostat/databrowser/view/ilc_lvho02/default/table?lang=en) (all household types together), updated 16 December 2026 and retrieved 23 December 2026. How the survey works is in its [reference metadata](https://ec.europa.eu/eurostat/cache/metadata/en/ilc_sieusilc.htm).

Licence: free to reuse with credit. [Eurostat's notice](https://ec.europa.eu/eurostat/help/copyright-notice) says: "Reuse of statistical data, metadata, publications, and other dissemination tools published on this website for commercial or non-commercial purposes is authorised provided the source is acknowledged." The percentages are exactly as published. We chose the groups and renamed them; Eurostat is not responsible for this version. DataHub's own work is offered under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

## Upkeep

Living: a [GitHub Actions workflow](https://github.com/datasets/europe-home-ownership/blob/main/.github/workflows/update.yml) downloads the table on the 17th of January, June, October and December. The build stops if the table's layout changes, or if owners and tenants don't add up to 100%. To refresh by hand, run `scripts/fetch.py` and then `scripts/build.py` (Python 3, standard library only).
