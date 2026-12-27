<a className="gh-badge" href="https://datahub.io/core/political_geography"><img src="https://badgen.net/badge/icon/View%20on%20datahub.io/orange?icon=https://datahub.io/datahub-cube-badge-icon.svg&label&scale=1.25" alt="badge" /></a>

# Political geography

The UK has 361 local council areas, and South East England has more than any other region, 64. The main file lists every one as of May 2026, with its official code, type, county, region and nation, from the Office for National Statistics. An older, partial list adds council websites and links to boundary files; some of the councils in it have since been abolished.

## Files

- `data/uk-council-areas.csv`: all 361 council areas in May 2026. County councils sit above the English districts, so they appear in the `county` column, not as rows of their own. Built by `scripts/councils.py`.
- `data/uk_eng.csv`: the older list, put together by hand around 2020. About 115 of today's council areas are missing from it, and nearly 80 more are there only as a county or under a shorter name. It still lists the districts of Northamptonshire (abolished in 2021), and of Cumbria, North Yorkshire and Somerset (abolished in 2023), and Dyfed, abolished in 1996. Its `tag` column calls many ordinary districts boroughs. Use the first file for a current list.

The council areas file contains public sector information from the Office for National Statistics licensed under the [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/).

## About the project

Intent of this project is to reduce the complexity in ISO_3166-2 and provide code/data that may support that effort.

When submitting files, please use format:
- Country
CcTLD-Latin [here](https://en.wikipedia.org/wiki/Country_code_top-level_domain#Lists)
- Language
ISO 639-2

e.g. es_spa.csv

Maybe refined later to dialectal forms like eg. en_AU

Project is live so subject to change / refinement, submissions invited
