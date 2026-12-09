"""Build a refreshed country-year panel (2011-2025) for the post-2023 addendum.

Sources (all public, no credentials):
- Scopus AI publications: OECD.AI (Elsevier), GraphQL table o2__elsevier.country_qualityranking_type_time_series
- AI venture capital: OECD.AI (Preqin), GraphQL table o2__preqin.ai_vc__country_industry_stage_time_series
- Covariates: Global Innovation Index pillar scores. Editions 2011-2023 as in the original panel,
  2024 and 2025 editions from WIPO (data/raw/gii_2024.xlsx, gii_2025.xlsx)
- Treatment: original coding (Stanford AI Index 2024) plus 2024-2025 adopters found in the
  EC-OECD STIP Compass database (data/raw/stip_survey.csv)

Every source revised its history, so Scopus and VC series are re-pulled for all years rather than
appended. OpenAlex is kept only to 2023: after 2023 a large share of AI works carry no country.

Usage: .venv/bin/python analysis/00_build_refreshed_panel.py
"""
import json
import time
from pathlib import Path

import pandas as pd
import requests

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
GQL = "https://observatory.oecd.ai/graphql/v1"
YEARS = range(2011, 2026)

# Strategies adopted after the original coding, from STIP Compass (start year of the national
# AI strategy instrument). Kenya and New Zealand have at most one post-treatment year.
NEW_ADOPTERS = {"Costa Rica": 2024, "Kazakhstan": 2024, "Kenya": 2025, "New Zealand": 2025}

# Original panel names that differ from GII names
ALIASES = {
    "Republic of Korea (the)": "Republic of Korea",
    "Republic of Moldova (the)": "Republic of Moldova",
    "North Macedonia*": "North Macedonia",
    "Netherlands": "Netherlands (Kingdom of the)",
    "Hong Kong (China)": "Hong Kong, China",
    "Turkey": "Türkiye",
    "Vietnam": "Viet Nam",
    "Cote dIvoire": "Côte d'Ivoire",
    "United Republic of Tanzania (the)": "United Republic of Tanzania",
    "Venezuela, Bolivarian Republic of": "Venezuela (Bolivarian Republic of)",
}
PILLARS = {
    "Institutions": "Institutions",
    "Human capital and research": "Human capital and research",
    "Infrastructure": "Infrastructure",
    "Market sophistication": "Market sophistication",
    "Business sophistication": "Business sophistication",
    "Knowledge and technology outputs": "Knowledge and technology outputs",
    "Creative outputs": "Creative outputs",
    "Global Innovation Index": "Global Innovation Index",
}


def gql(query, tries=4):
    for i in range(tries):
        r = requests.post(GQL, json={"query": query}, timeout=120)
        if r.ok and "errors" not in r.json():
            return r.json()["data"]
        time.sleep(3 * (i + 1))
    raise RuntimeError(f"GraphQL failed: {r.status_code} {r.text[:300]}")


def scopus():
    rows = []
    for y in YEARS:
        d = gql("{ o2__elsevier { country_qualityranking_type_time_series(filter:{year:{_eq:%d}}) "
                "{ country Quality_ranking publication_type total_publications year } } }" % y)
        for r in d["o2__elsevier"]["country_qualityranking_type_time_series"]:
            if r["Quality_ranking"] == "All publications" and r["publication_type"] == "All types":
                rows.append({"ISO3": r["country"], "Year": y, "Scopus Publications": r["total_publications"]})
    return pd.DataFrame(rows)


def venture():
    d = gql('{ o2__preqin { ai_vc__country_industry_stage_time_series(filter:{INDUSTRY:{_eq:"-- All industries --"}, '
            'STAGE:{_eq:"VC"}}) { CountryCode Year Sum_of_deals Average_deal Median_deal '
            'Sum_of_deals_per_capita Sum_of_deals_per_gdp } } }')
    df = pd.DataFrame(d["o2__preqin"]["ai_vc__country_industry_stage_time_series"])
    df = df.rename(columns={
        "CountryCode": "ISO3",
        "Sum_of_deals": "Sum of Deals (USD millions)",
        "Average_deal": "Average Deal (USD millions)",
        "Median_deal": "Median Deal (USD millions)",
        "Sum_of_deals_per_capita": "Sum of Deals per Capita (USD millions per Billion)",
        "Sum_of_deals_per_gdp": "Sum of Deals per GDP (USD millions per USD trillions)",
    })
    df["Year"] = df["Year"].astype(int)
    return df[df["Year"].isin(YEARS)]


def gii_edition(path, year):
    d = pd.read_excel(path, sheet_name="Data")
    d = d[d["NAME"].isin(PILLARS)]
    out = d.pivot_table(index=["ISO3", "ECONOMY_NAME"], columns="NAME", values=["SCORE", "RANK"]).reset_index()
    out.columns = ["ISO3", "ECONOMY_NAME"] + [f"{PILLARS[n]}_{'score' if s == 'SCORE' else 'rank'}" for s, n in out.columns[2:]]
    out["Year"] = year
    return out


def main():
    orig = pd.read_csv(ROOT / "original" / "data.csv")
    g24, g25 = gii_edition(RAW / "gii_2024.xlsx", 2024), gii_edition(RAW / "gii_2025.xlsx", 2025)
    iso = pd.concat([g24, g25])[["ISO3", "ECONOMY_NAME"]].drop_duplicates()
    name_to_iso = dict(zip(iso["ECONOMY_NAME"], iso["ISO3"]))
    orig["ISO3"] = orig["Economies"].map(lambda n: name_to_iso.get(ALIASES.get(n, n)))
    unmatched = sorted(orig.loc[orig["ISO3"].isna() & orig["Global Innovation Index_score"].notna(), "Economies"].unique())
    print("economies with GII data but no ISO3 match (dropped from refresh):", unmatched)

    base = orig[orig["Year"].between(2011, 2023)].copy()
    econ = orig[["Economies", "ISO3", "Economy_Code"]].drop_duplicates().dropna(subset=["ISO3"])
    ext = pd.concat([econ.assign(Year=y) for y in (2024, 2025)])
    gii_new = pd.concat([g24, g25]).drop(columns="ECONOMY_NAME")
    ext = ext.merge(gii_new, on=["ISO3", "Year"], how="left")
    panel = pd.concat([base, ext], ignore_index=True)

    # Replace outcome series with the current vintages for every year
    sc, vc = scopus(), venture()
    panel = panel.drop(columns=[c for c in panel.columns if c.startswith("Scopus") or "Deal" in c])
    panel = panel.merge(sc, on=["ISO3", "Year"], how="left").merge(vc, on=["ISO3", "Year"], how="left")
    panel.loc[panel["Year"] > 2023, "OpenAlex Publications"] = pd.NA

    # Treatment: absorbing; carry original adopters forward, add new adopters
    k = "Well-documented AI Strategy?"
    first = orig[orig[k] == 1].groupby("Economies")["Year"].min().to_dict()
    first.update(NEW_ADOPTERS)
    panel[k] = [int(e in first and y >= first[e]) for e, y in zip(panel["Economies"], panel["Year"])]

    panel = panel.sort_values(["Economies", "Year"])
    out = ROOT / "data" / "panel_refreshed_2011_2025.csv"
    panel.drop(columns=["ISO3"]).to_csv(out, index=False)
    sc.to_csv(RAW / "oecd_ai_scopus.csv", index=False)
    vc.to_csv(RAW / "oecd_ai_preqin_vc.csv", index=False)
    print("wrote", out, panel.shape)
    print(panel.groupby("Year")[["Scopus Publications", "Sum of Deals (USD millions)", "Global Innovation Index_score"]].count())


if __name__ == "__main__":
    main()
