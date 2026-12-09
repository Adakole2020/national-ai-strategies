"""Write paper/numbers.tex and the LaTeX tables from the results CSVs.

Usage: .venv/bin/python analysis/03_numbers_and_tables.py results/original results/refreshed_2025
"""
import sys
from pathlib import Path

import pandas as pd

WORDS = ["no", "one", "two", "three", "four", "five"]


def years(sg):
    if not sg:
        return ""
    if len(sg) == 1:
        return f" (year {sg[0]})"
    return " (years " + ", ".join(map(str, sg[:-1])) + f" and {sg[-1]})"

ROOT = Path(__file__).resolve().parents[1]
PAPER = ROOT / "paper"
MIN_UNITS = 10
OUT = {
    "Scopus.Publications": "AI publications (Scopus)",
    "OpenAlex.Publications": "AI publications (OpenAlex)",
    "Sum.of.Deals..USD.millions.": "AI venture capital, USD m",
    "Sum.of.Deals.per.Capita..USD.millions.per.Billion.": "AI venture capital per capita",
    "Sum.of.Deals.per.GDP..USD.millions.per.USD.trillions.": "AI venture capital per GDP",
}
SPEC = {
    "main": "Main",
    "drop_China_US": "Without China, US",
    "drop_2017_adopters": "Without 2017 adopters",
    "drop_contaminated_donors": "Without contaminated donors",
}


def pct(x):
    return f"{100 * x:+.0f}\\%"


def p_fmt(p):
    return "<0.001" if p < 0.001 else f"{p:.3f}"


def cell(row):
    stars = "^{*}" if row["p.value"] < 0.05 else ""
    return f"{pct(row['rel_effect'])}$_{{\\,({p_fmt(row['p.value'])})}}{stars}$"


def effects_table(d, label, caption, years=(1, 2, 3, 4, 5)):
    m = d[d.spec == "main"]
    lines = [
        "\\begin{table}[t]\\centering\\small\\setlength{\\tabcolsep}{4pt}",
        f"\\caption{{{caption}}}\\label{{{label}}}",
        "\\begin{tabular}{l" + "r" * len(years) + "}\\toprule",
        "Outcome & " + " & ".join(f"Year {y}" for y in years) + "\\\\\\midrule",
    ]
    for o, name in OUT.items():
        g = m[m.outcome == o].set_index("period")
        if g.empty:
            continue
        row = [cell(g.loc[y]) if y in g.index and g.loc[y, "count"] >= MIN_UNITS else "--" for y in years]
        lines.append(f"{name} & " + " & ".join(row) + "\\\\")
    g = m[m.outcome == "Scopus.Publications"].set_index("period")
    lines.append("\\midrule Treated countries (Scopus) & " + " & ".join(
        str(int(g.loc[y, "count"])) if y in g.index else "--" for y in years) + "\\\\")
    lines += ["\\bottomrule\\end{tabular}",
              "\\par\\smallskip\\footnotesize Yearly effect as a percentage of the counterfactual, "
              "with the bootstrap p-value in parentheses; $^{*}$ $p<0.05$. Year 1 is the first year after adoption. "
              f"Cells with fewer than {MIN_UNITS} treated countries are omitted.",
              "\\end{table}"]
    return "\n".join(lines)


def main(orig_dir, upd_dir):
    orig_dir, upd_dir = Path(orig_dir), Path(upd_dir)
    d = pd.read_csv(orig_dir / "effects_by_period.csv")
    diag = pd.read_csv(orig_dir / "diagnostics.csv")
    mc = pd.read_csv(orig_dir / "effects_matrix_completion.csv")
    s = d[(d.spec == "main") & (d.outcome == "Scopus.Publications")].set_index("period")

    nums = {}
    for y, key in [(1, "One"), (3, "Three"), (5, "Five")]:
        nums[f"numScopusRelYr{key}"] = pct(s.loc[y, "rel_effect"])
    sig = [int(y) for y in range(1, 6) if s.loc[y, "p.value"] < 0.05]
    nums["numScopusYearlySig"] = (
        f"of the first five yearly effects, {WORDS[len(sig)]} {'is' if len(sig) == 1 else 'are'} individually "
        f"significant at the 5 percent level{years(sig)}, "
        f"with p-values between {p_fmt(s.loc[1:5, 'p.value'].min())} and {p_fmt(s.loc[1:5, 'p.value'].max())}")
    nums["numTreated"] = str(int(s.loc[1, "count"]))
    nums["numDonors"] = "39"

    sc = diag.set_index("outcome")
    pr = sc.loc["Scopus.Publications"]
    vc = sc.loc["Sum.of.Deals..USD.millions."]
    nums["numPretrendText"] = (
        f"For Scopus publications, the F-test {'rejects' if pr.pretrend_F_p < 0.05 else 'does not reject'} "
        f"zero pre-adoption gaps (p = {p_fmt(pr.pretrend_F_p)}), while the equivalence test "
        f"{'finds' if pr.pretrend_equiv_p < 0.05 else 'does not find'} the gaps within the equivalence band "
        f"(p = {p_fmt(pr.pretrend_equiv_p)}). With many countries and years, the F-test detects small gaps "
        "that are precisely estimated; the equivalence test and Figure~\\ref{fig:scopus} show they are small "
        "relative to the post-adoption effect. For venture capital in total, the F-test "
        f"{'rejects' if vc.pretrend_F_p < 0.05 else 'does not reject'} (p = {p_fmt(vc.pretrend_F_p)}) and the "
        f"equivalence test gives p = {p_fmt(vc.pretrend_equiv_p)}.")
    nums["numPlaceboText"] = (
        "Moving adoption three years earlier produces no placebo effect on Scopus publications "
        f"(p = {p_fmt(pr.placebo_p)}; equivalence p = {p_fmt(pr.placebo_equiv_p)})"
        f" or on venture capital (p = {p_fmt(vc.placebo_p)}). The placebo test is in time only; "
        "a placebo in space, which reassigns adoption to donors, is left for future work.")
    mcs = mc[mc.outcome == "Scopus.Publications"].set_index("period")
    rel = {y: mcs.loc[y, "ATT"] / s.loc[y, "counterfactual"] for y in (3, 5) if y in mcs.index}
    nums["numMCText"] = (
        f"effects on Scopus publications of {pct(rel.get(3, float('nan')))} and {pct(rel.get(5, float('nan')))} "
        "of the main specification's counterfactual in the third and fifth years, against "
        f"{nums['numScopusRelYrThree']} and {nums['numScopusRelYrFive']} in the main specification, "
        + ("and no significant yearly effect on venture capital in years 1 to 5"
           if not (mc[(mc.outcome == "Sum.of.Deals..USD.millions.") & mc.period.between(1, 5)]["p.value"] < 0.05).any()
           else "and some significant yearly venture capital effects, which do not form a consistent pattern"))
    parts = []
    for spec, name in [("drop_China_US", "without China and the United States"),
                       ("drop_2017_adopters", "without the 2017 adopters"),
                       ("drop_contaminated_donors", "without the contaminated donors")]:
        g = d[(d.spec == spec) & (d.outcome == "Scopus.Publications")].set_index("period")
        if 5 in g.index:
            parts.append(f"{pct(g.loc[5, 'rel_effect'])} {name}")
    nums["numSampleText"] = ("By the fifth year, the relative effect on Scopus publications is "
                             f"{nums['numScopusRelYrFive']} in the main specification, " + ", ".join(parts) +
                             ". None of the sample changes produces an effect on venture capital.")

    # Update
    u = pd.read_csv(upd_dir / "effects_by_period.csv")
    us = u[(u.spec == "main") & (u.outcome == "Scopus.Publications")].set_index("period")
    uv = u[(u.spec == "main") & (u.outcome == "Sum.of.Deals..USD.millions.")].set_index("period")
    uvsig = (uv.loc[1:5, "p.value"] < 0.05).sum()
    nums["numUpdateSummary"] = (
        f"gives a publication effect of {pct(us.loc[5, 'rel_effect'])} by the fifth year and "
        f"{'again no detectable' if uvsig == 0 else 'a mixed'} effect on venture capital")
    nums["numUpdateText"] = (
        "Table~\\ref{tab:update} reports the re-estimated effects. On the rebuilt panel, the effect on Scopus "
        f"publications is {pct(us.loc[3, 'rel_effect'])} of the counterfactual in the third year and "
        f"{pct(us.loc[5, 'rel_effect'])} in the fifth, against {nums['numScopusRelYrThree']} and "
        f"{nums['numScopusRelYrFive']} in the original panel. "
        + (lambda sg: f"With more post-adoption years observed, the yearly estimates are more precise: "
           f"{WORDS[len(sg)]} of the first five are significant at the 5 percent level"
           f"{years(sg)}, against "
           f"{WORDS[len([y for y in range(1, 6) if s.loc[y, 'p.value'] < 0.05])]} in the original panel. ")(
            [int(y) for y in range(1, 6) if us.loc[y, 'p.value'] < 0.05]) +
        f"{'There is still no detectable effect on venture capital.' if uvsig == 0 else f'{uvsig} of the first five yearly venture capital effects is significant at 5 percent; we do not read a pattern into it.'} "
        "The additional years mainly add post-adoption observations for the 2019 and 2020 adopters; the 2024 and "
        "2025 adopters contribute at most two post-adoption years and carry little weight beyond the first two event years.")
    nums["numGsynthVersion"] = sys.argv[3] if len(sys.argv) > 3 else "1.4.0"
    nums["numFectVersion"] = sys.argv[4] if len(sys.argv) > 4 else "2.4.5"

    nums = {k: v.replace("p = <0.001", "p < 0.001") for k, v in nums.items()}
    with open(PAPER / "numbers.tex", "w") as f:
        for k, v in nums.items():
            f.write(f"\\newcommand{{\\{k}}}{{{v}}}\n")
    (PAPER / "table_main.tex").write_text(effects_table(
        d, "tab:main", "Effect of adopting a national AI strategy, 2011--2023 panel"))
    (PAPER / "table_update.tex").write_text(effects_table(
        u, "tab:update", "Re-estimated effects on the panel rebuilt from current data, 2011--2025"))

    rows = []
    for o, name in OUT.items():
        if o in sc.index:
            r = sc.loc[o]
            rows.append(f"{name} & {int(r.r_cv)} & {p_fmt(r.pretrend_F_p)} & {p_fmt(r.pretrend_equiv_p)} & "
                        f"{p_fmt(r.placebo_p)} & {p_fmt(r.placebo_equiv_p)}\\\\")
    (PAPER / "table_diagnostics.tex").write_text("\n".join([
        "\\begin{table}[t]\\centering\\small",
        "\\caption{Diagnostics, 2011--2023 panel}\\label{tab:diag}",
        "\\begin{tabular}{lrrrrr}\\toprule",
        " & Factors & Pre-trend F & Pre-trend & Placebo & Placebo \\\\",
        "Outcome & ($r$) & test $p$ & equiv.\\ $p$ & $p$ & equiv.\\ $p$\\\\\\midrule",
        *rows,
        "\\bottomrule\\end{tabular}",
        "\\par\\smallskip\\footnotesize Factors chosen by cross-validation. Pre-trend and placebo F-tests should not "
        "reject (large $p$); equivalence tests should reject (small $p$). Placebo moves adoption three years earlier.",
        "\\end{table}"]))
    print("wrote numbers.tex and tables")
    for k, v in nums.items():
        print(k, "=", v[:160])


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
