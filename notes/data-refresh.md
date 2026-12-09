# Data refresh for the 2024/2025 addendum

Checked 2026-12-09 with curl and no credentials. Each value was checked against `original/data.csv`.

## The finding that matters most

**Do not splice new years onto the old file. Re-pull every column for all years from today's source.**

- Every source has revised its history since the 2024 pull.
- The 2023 rows in `data.csv` are **annualized partial-year pulls**. Back-solving shows two scale factors:
  - Scopus 2023 equals the raw count × 365/364.
  - OpenAlex 2023 equals the raw count × 365/353.
- Even after that scaling, 2023 Scopus is about 14% below today's complete count (median ratio 1.14).
- Preqin VC has been re-vintaged upward by about 35% for every year.

## 1. Scopus publications. Source identified: OECD.AI "Elsevier" data. Free, no key.

OECD.AI's chart backend has a public GraphQL endpoint at `https://observatory.oecd.ai/graphql/v1`. It is the same API the oecd.ai charts call.

The table is `o2__elsevier.country_qualityranking_type_time_series`. Use the row where `Quality_ranking == "All publications"` and `publication_type == "All types"`, and read the column `total_publications`.

```bash
curl -s -H 'Content-Type: application/json' https://observatory.oecd.ai/graphql/v1 -d '{"query":"{ o2__elsevier { country_qualityranking_type_time_series(filter:{year:{_eq:2024}}) { country Quality_ranking publication_type total_publications fractional_publications } } }"}'
```

The server returns nothing when more than about 2 string filters are combined. Filter on `year` only and select the rows in your own code. Country codes are ISO3. One query per year covers the whole panel.

**How well it matches the existing Scopus column** (new divided by old; logs correlated across countries):

| Year | n | Median ratio | p10 to p90 | log correlation |
|---|---|---|---|---|
| 2020 | 152 | 1.011 | 0.995 to 1.027 | 0.9996 |
| 2022 | 168 | 1.017 | 0.999 to 1.044 | 0.9997 |
| 2023 | 170 | 1.138 | 1.076 to 1.313 | 0.9943 (the old 2023 was incomplete) |

Example: Canada 2020 is 4,781 now against 4,701 in the file. Afghanistan 2020 is 4 in both.

**New values** (`total_publications`):

| | 2023 | 2024 | 2025 | 2026 (partial) |
|---|---|---|---|---|
| CAN | 7,525 | 8,290 | 10,284 | 7,703 |
| USA | 39,051 | 44,841 | 58,437 | 42,510 |
| DEU | 10,446 | 11,705 | 14,067 | 10,245 |
| IND | 43,486 | 58,281 | 85,590 | 64,116 |
| NGA | 832 | 1,252 | 1,598 | 1,246 |
| CHN | 85,231 | 106,384 | 140,574 | 112,857 |

About 196 countries have data for each of 2024 and 2025.

**Alternatives:**
- Elsevier's own Scopus Search API needs an institutional API key, so it is not usable here.
- The Scimago country-rank export (`https://www.scimagojr.com/countryrank.php?category=1702&year=2024&out=xls`) sits behind a Cloudflare challenge. Scripts cannot fetch it, and I did not check whether it matches this column.

**Verdict: FEASIBLE for 2024 and 2025.** 2025 is probably complete, since 2026 is already being indexed, but Scopus keeps adding late records. Re-pull 2011 to 2025 together.

## 2. OpenAlex publications. Reproducible from the public API, with a coverage caveat.

The closest match is the legacy concept "Artificial intelligence" (C154945302), counting distinct works per author country:

```
https://api.openalex.org/works?filter=concepts.id:C154945302,publication_year:2020&group_by=authorships.countries
```

One call per year returns every country, keyed by ISO2. Unauthenticated use works. It shares a $0.10/day budget per IP, which is enough for about 30 calls.

The API response suggests registering an API key with an email address. I did not do that, and it is not needed.

**How well it matches the existing column** (API divided by file):

| Year | n | Median ratio | p10 to p90 | log correlation |
|---|---|---|---|---|
| 2020 | 173 | 0.945 | 0.871 to 1.057 | 0.989 |
| 2022 | 171 | 0.972 | 0.890 to 1.099 | 0.987 |

Spot checks for 2020 (file, then API):

| Country | File | API |
|---|---|---|
| Canada | 21,251 | 19,651 |
| Germany | 30,901 | 27,506 |
| Nigeria | 2,054 | 1,916 |
| India | 39,808 | 40,226 |
| Afghanistan | 41 | 41 |

Other definitions match much worse:
- Topics subfield 1702 gives counts about 3 to 7 times too low.
- Restricting to `type:article` gives counts about half the file's.
- The OECD.AI OpenAlex table (`o2__openalex.ai_topic_country_timeseries`) uses fractional counting and does not match.

**New values** from the same query:

| | 2023 | 2024 | 2025 |
|---|---|---|---|
| CAN | 21,665 | 18,973 | 20,410 |
| USA | 113,334 | 105,714 | 121,177 |
| DEU | 33,559 | 28,817 | 32,157 |
| IND | 72,450 | 81,040 | 96,000 |
| NGA | 2,780 | 3,492 | 4,434 |
| CHN | 223,696 | 239,658 | 268,804 |

**Caveat: country attribution has broken down in recent years.** Total AI-concept works rose to 1.29M in 2024, yet per-country counts fell. The reason is the share of AI works with no country (`countries_distinct_count:0`):

| Year | Works with no country | Share |
|---|---|---|
| 2020 | 168,583 | 22% |
| 2023 | 154,829 | 17% |
| 2024 | 535,419 | 41% |
| 2025 | 396,609 | 31% |

The type mix has also drifted. 2025 includes 160k "dataset" records and more preprints and peer reviews. Concepts are deprecated in OpenAlex but are still being assigned.

The decline in 2024 counts for Canada and Germany is therefore likely an artifact of the data, not real.

**Verdict: OBTAINABLE BUT NOT CONSISTENT for 2024 and 2025.** If it is used at all, apply these mitigations:
- Re-pull every year from the same snapshot.
- Restrict to `type:article|conference-paper`.
- Consider a share outcome (country AI works divided by that country's total works).
- Present it as a robustness check, with Scopus as the primary publication outcome.

## 3. AI VC deals. Source identified: OECD.AI Preqin data. Free, no key, 2024 and 2025 available.

Same GraphQL endpoint. The chart "VC investments in AI by country" (config at `https://observatory.oecd.ai/api/v1/chart-cfg/9139`) reads the table `o2__preqin.ai_vc__country_industry_stage_time_series`.

Its fields are the original columns' source names:
- `Sum_of_deals`
- `Average_deal`
- `Median_deal`
- `Sum_of_deals_per_capita`
- `Sum_of_deals_per_gdp`
- `Deals`

The units match too. Per capita is USD millions per billion people, so Canada 2020 is 1,899/0.038 = 49,943.

```bash
curl -s -H 'Content-Type: application/json' https://observatory.oecd.ai/graphql/v1 -d '{"query":"{ o2__preqin { ai_vc__country_industry_stage_time_series(filter:{INDUSTRY:{_eq:\"-- All industries --\"}, STAGE:{_eq:\"VC\"}}) { CountryCode Year Deals Sum_of_deals Average_deal Median_deal Sum_of_deals_per_capita Sum_of_deals_per_gdp } } }"}'
```

This returns 1,085 rows covering 2012 to 2026 and 116 countries. I found no CSV download button. The GraphQL JSON is the practical export.

**There are two vintages, and they differ:**

| Table | Years | Ratio to the file (median, p10 to p90) | log correlation |
|---|---|---|---|
| `ai__country_industry_stage_time_series__without_2024` (old vintage) | 2012 to 2023 | 1.006 to 1.026 (0.92 to 1.25) | 0.994 to 0.998 |
| `ai_vc__country_industry_stage_time_series` (current) | 2012 to 2026 | 1.24 to 1.48 (0.84 to 3.2) | 0.95 to 0.98 |

The old vintage is almost exactly what the study used. Preqin's AI tagging has since been revised upward for every year.

**Current-vintage `Sum_of_deals` (USD millions):**

| | 2023 | 2024 | 2025 |
|---|---|---|---|
| CAN | 2,566 | 3,409 | 3,789 |
| USA | 74,700 | 108,595 | 206,527 |
| DEU | 3,692 | 4,321 | 4,592 |
| IND | 2,248 | 2,553 | 2,301 |
| FIN | 133 | 399 | 1,479 |
| NGA | 16.8 | 7.2 | 5.1 |

The chart note says 2025 "reflects data provided on the last update". 2026 is partial, and its per-capita values are 0 (missing population).

**Verdict: FEASIBLE for 2024 and 2025**, provided the whole series is taken from the current vintage. The old table has no 2024 or later, so the current vintage cannot be spliced onto it. Treat 2025 as provisional.

## 4. GII pillar scores (covariates). Free from WIPO as Excel.

| Edition | URL | Size | Economies |
|---|---|---|---|
| GII 2024 | `https://www.wipo.int/edocs/pubdocs/en/wipo-pub-2000-2024-tech1.xlsx` | 0.94 MB | 133 |
| GII 2025 | `https://www.wipo.int/edocs/pubdocs/en/wipo-pub-2000-2025-tech1.xlsx` | 0.94 MB | 139 |

Both are linked as "Download Data" from `https://www.wipo.int/en/web/global-innovation-index/2025/index` (and the `/2024/` page).

**Format:**
- Sheets: Index Structure, Economies, Data, Metadata.
- The Data sheet is long format with the columns `ISO3, ECONOMY_NAME, NUM, NAME, DATAYR, VALUE_SCREEN, SCORE, RANK, ...`.
- The pillar rows have `NUM` = IN.1 to IN.5 and OUT.6 to OUT.7, and NAME values "Institutions" through "Creative outputs". The overall row has NAME "Global Innovation Index".

Example, Canada 2025: Institutions 75.25 (rank 15), Human capital 58.30 (10), Infrastructure 55.78 (24), Market sophistication 59.49 (8), Business sophistication 49.49 (19), Knowledge and technology outputs 40.44 (18), Creative outputs 44.49 (24), GII 51.06 (17).

In `data.csv`, the year column equals the edition year. Canada 2023 Institutions is 78.02, which is the GII 2023 value.

**Comparability across editions:**
- WIPO revises indicators and the framework each edition, and states that scores and ranks are not strictly comparable across editions.
- The panel already mixes editions from 2011 to 2023, so adding the 2024 and 2025 editions is methodologically the same as before. It is not cleaner.
- Visible jumps: Canada Market sophistication went 68.09 (2023), 67.24 (2024), 59.49 (2025). Business sophistication went 56.02, 56.84, 49.49.
- Market sophistication includes VC indicators, so this covariate partly overlaps the VC outcome. That was already true in the original study.

**Verdict: FEASIBLE.** Consider a sensitivity run without the 2025 edition's covariates, or one holding covariates at pre-treatment means.

## 5. Treatment: new national AI strategies in 2024 and 2025

The original coding came from the Stanford AI Index 2024. The panel has 64 treated countries, first treated between 2017 and 2023. The latest adopters are Bahrain, Ethiopia, Ghana, Italy, Rwanda and Thailand.

**Machine-readable sources checked:**
- **OECD.AI GraphQL `o2__ai_index.Policy_Environment_indicators`**, variable `AI_national_startegy` (sic), covers 2023 and 2024. It holds only 38 OECD members: 34 have a strategy and CHE, GRC, SVK and TUR have none. No country switched 0 to 1 in 2024. This is not useful for new adopters.
- **EC-OECD STIP Compass bulk CSV** (the database behind the OECD.AI policy navigator): `https://stip.oecd.org/assets/downloads/STIP_Survey.csv`. It is pipe-delimited, 37 MB, and was last modified 2026-09-08. Its columns include `CountryCode, NameEnglish, StartDateYear, Tags` and theme codes `TH*`. I read only the header (a byte-range request), not the full file. Filter it to the national strategy instrument with the AI theme, and read `StartDateYear`.
- **Stanford AI Index 2025**, policy chapter: it has the chart "national AI strategies by year", which is the same source family as the original coding. The 2026 edition should cover 2025.

**Candidate new adopters to verify against those sources.** These come from my own knowledge, not from a source fetched today:

| Year | Countries |
|---|---|
| 2024 | Kazakhstan (AI concept 2024 to 2029), Uzbekistan (AI strategy to 2030), Zambia, Nigeria (national AI strategy draft), Costa Rica, Morocco (Digital Morocco 2030), Greece (AI blueprint), Bangladesh and Sri Lanka (drafts) |
| 2025 | Kenya (AI strategy 2025 to 2030), Azerbaijan (AI strategy 2025 to 2028), Pakistan (National AI Policy) |

Several countries already coded as treated issued new or updated plans in 2025, for example the UK AI Opportunities Action Plan, the US AI Action Plan, Japan's AI Basic Plan and Australia's National AI Plan. Under staggered absorbing treatment these do not change D.

**Verdict: PARTLY FEASIBLE.**
- 2024 adopters can be coded from STIP Compass and AI Index 2025.
- 2025 adopters will have short or zero post-treatment windows inside 2025 data, so they add little to the effect estimates.
- Keep the "well-documented" rule and apply it to drafts consistently.

## Summary table

| Column family | Source today | 2024 | 2025 | Consistent with the old file? |
|---|---|---|---|---|
| Scopus publications | OECD.AI Elsevier via GraphQL | Yes | Yes (near complete) | Yes for 2011 to 2022 (about 1 to 2%). Replace 2023. |
| OpenAlex publications | OpenAlex API, concept C154945302 | Yes | Yes | Roughly (about 5%); attribution gaps in 2024 and 2025 bias counts down |
| VC sums, average, median, per capita, per GDP | OECD.AI Preqin via GraphQL | Yes | Provisional | Only by re-pulling all years from the current vintage |
| GII pillars and ranks | WIPO tech1.xlsx | Yes | Yes | Same cross-edition caveat as before |
| Treatment | STIP Compass CSV, AI Index 2025 | Codable | Codable, short post-period | Needs manual coding |

Pulled JSON files are in this session's scratchpad (temporary): `elsevier_all.json`, `oa_concept_<year>.json`, `ai_vc__country_industry_stage_time_series.json`, `ai__country_industry_stage_time_series__without_2024.json`.
