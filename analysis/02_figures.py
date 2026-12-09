"""Figures for the paper from results/*/effects_by_period.csv.

Usage: .venv/bin/python analysis/02_figures.py results/original paper/figures/original
"""
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker
import pandas as pd

LABELS = {
    "Scopus.Publications": "AI publications (Scopus)",
    "OpenAlex.Publications": "AI publications (OpenAlex)",
    "Sum.of.Deals..USD.millions.": "AI venture capital (USD m)",
    "Sum.of.Deals.per.Capita..USD.millions.per.Billion.": "AI venture capital per capita",
    "Sum.of.Deals.per.GDP..USD.millions.per.USD.trillions.": "AI venture capital per GDP",
}
SPECS = {
    "main": ("Main specification", "black", "-"),
    "drop_China_US": ("Without China and the US", "#1f77b4", "--"),
    "drop_2017_adopters": ("Without 2017 adopters", "#2ca02c", ":"),
    "drop_contaminated_donors": ("Without Korea, Belgium, Iceland as donors", "#d62728", "-."),
}
SLUGS = {
    "Scopus.Publications": "scopus",
    "OpenAlex.Publications": "openalex",
    "Sum.of.Deals..USD.millions.": "vc_total",
    "Sum.of.Deals.per.Capita..USD.millions.per.Billion.": "vc_per_capita",
    "Sum.of.Deals.per.GDP..USD.millions.per.USD.trillions.": "vc_per_gdp",
}
MIN_UNITS = 10  # do not plot event years estimated from fewer treated countries


def main(res_dir, out_dir):
    res_dir, out_dir = Path(res_dir), Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    d = pd.read_csv(res_dir / "effects_by_period.csv")
    for outcome, g in d.groupby("outcome"):
        fig, axes = plt.subplots(1, 2, figsize=(11, 4.6))
        m = g[(g.spec == "main") & (g.period.between(-6, 10)) & (g["count"] >= MIN_UNITS)]
        ax = axes[0]
        ax.fill_between(m.period, m["CI.lower"], m["CI.upper"], color="grey", alpha=0.25, label="95% CI")
        ax.plot(m.period, m.ATT, color="black", marker="o", ms=3, label="Effect (ATT)")
        ax.axhline(0, color="grey", lw=0.8); ax.axvline(0.5, color="grey", lw=0.8, ls=":")
        ax.set_xlabel("Years since strategy adoption"); ax.set_ylabel("Treated minus synthetic control")
        ax.set_title(f"{LABELS.get(outcome, outcome)}: yearly effect\n(event years with {MIN_UNITS}+ treated countries)", fontsize=10); ax.legend(fontsize=7)
        ax = axes[1]
        for spec, (lab, col, ls) in SPECS.items():
            s = g[(g.spec == spec) & (g.period >= 1) & (g["count"] >= MIN_UNITS)]
            if len(s):
                ax.plot(s.period, 100 * s.rel_effect, color=col, ls=ls, marker="o", ms=3, label=lab)
        ax.axhline(0, color="grey", lw=0.8)
        ax.set_xlabel("Years since strategy adoption"); ax.set_ylabel("Effect as % of counterfactual")
        ax.set_title("Relative effect across specifications", fontsize=10)
        ax.xaxis.set_major_locator(matplotlib.ticker.MaxNLocator(integer=True))
        ax.legend(fontsize=7, loc="upper center", bbox_to_anchor=(0.5, -0.16), ncol=2, frameon=False)
        fig.tight_layout()
        fig.savefig(out_dir / f"effect_{SLUGS.get(outcome, outcome)}.png", dpi=200)
        plt.close(fig)
    print("figures written to", out_dir)


if __name__ == "__main__":
    main(*sys.argv[1:3])
