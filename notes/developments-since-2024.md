# National AI Strategies: Mechanisms and Evidence Since 2024

Literature and data review prepared 2026-12-09 to support the revision of the April 2024 study (synthetic controls with interactive fixed effects; 63 treated countries, 39 donors, panel 2000-2023). That study found that national AI strategies raised AI publication output (Scopus and OpenAlex counts) but had no statistically significant effect on AI venture investment (sum of deals, per capita, per GDP).

Verification legend: **[P]** checked against the primary source (page or PDF read directly). **[S]** taken from secondary coverage or a search summary; it was not checked against the primary document and should be confirmed before publication.

---

## 1. Mechanisms

### 1.1 How strategies can raise research output

**Most strategy money goes to public research, through instruments that produce papers directly.** Liu, Moshirian, Nanda and Xu (2025 working paper) code AI policies from the OECD.AI Policy Observatory for 42 countries. They list the main instruments as project grants for public research, fellowships and postgraduate funding, networking and collaborative platforms, and compute and research infrastructure. They also find that the US and UK concentrate on grants and fellowships for researchers in public institutions, while China funds firms directly and steers VC money. [P] Every one of these instruments except China's firm funding lands in universities and institutes, which publish.

**Dedicated institutes scale up publishing teams, and Canada is the best-documented case.** Canada's evaluation of the Pan-Canadian AI Strategy 2.0 (ISED, January 2025) reports:
- active research teams at the three national AI institutes (Amii, Mila, Vector) grew from 175 (2021-22) to 360 (2023-24);
- the institutes produced 1,164 to 1,402 peer-reviewed publications a year, against a target of 550;
- 42% of surveyed CIFAR AI Chairs said their research would not have happened without CIFAR funding;
- Canada ranked 2nd in the world for AI papers per capita in 2024. [P]

Germany made its university-based AI competence centres permanent from 1 July 2022, with up to EUR 50M a year in federal institutional funding (BMFTR). [S]

**Talent programmes add researchers, but the gains are fragile.** The same Canadian evaluation reports that CIFAR AI Chairs rose from 113 to 129 and that Chair-supervised graduates (310 in 2023-24) were nearly double the target. It also reports that Canada's share of the world's top 0.5% of AI researchers fell from 10% (2nd) in 2019 to 3% (6th) in 2022, and that 61% of surveyed Chairs had considered a research post abroad. [P] Funding can raise counts of papers by people working in the country even while the very top of the talent pool leaves.

**Compute access shapes who can publish.** Ahmed and Wahed (2020) use generalized synthetic control on 171,394 papers from 57 major CS conferences. They find that after deep learning took off, large firms and top-50 universities increased their share of papers and crowded out mid- and lower-tier universities, which they attribute to a "compute divide". [S: abstract-level] This gives public compute programmes a plausible route to more papers from public institutions, but compute programmes were delayed: Canada's PAICE compute project ran 1 to 2 years late (ISED 2025). [P]

**Expected size of the effect.** Grant-level causal estimates are modest. In a regression-discontinuity design on NIH R01 grants, an award produced about one extra publication over five years (about 7%), and postdoctoral fellowships produced about 20% (Jacob and Lefgren, 2011). [S: abstract-level] A country-level publication effect is therefore more plausible as the sum of many marginal grants, new institutes and new hires than as a large per-dollar return. It may also partly reflect relabelling of existing work as "AI" when strategy money is earmarked.

**A caution on quality versus quantity.** Liu et al. (2025) find that after a policy is adopted, AI inventors take on riskier and more exploratory projects, while short-term quantity and average quality of their patents decline. The authors read this as a "J-curve". [P] Policies can raise or lower simple counts depending on the output measure and the time horizon. A paper-count effect does not by itself show higher research quality.

### 1.2 Why strategies may not move private AI investment within a few years

1. **Venture capital is global and concentrated in one country.** In 2012-2020, OECD data (Preqin) put US-based AI startups at USD 42B in 2020, 57% of the world total (Tricot, OECD Digital Economy Paper 319, 2021). [S] Coverage reported that the US and China together took 81% that year. [S] By 2025, US AI startups took about 83% of global private AI investment (Stanford AI Index 2026, computed from USD 285.9B out of USD 344.7B). [P] A national strategy in a small or mid-sized economy is a rounding error next to these flows, and promising startups can incorporate or relocate to the US.
2. **Strategies mostly fund public research, not firms.** See Liu et al. (2025) above. Canada's evaluation states directly that institute activity sits at low-to-mid technology readiness levels, that support for scaling firms is thin, and that Canadian IP is often sold or moved abroad, mainly to US acquirers. [P]
3. **Domestic VC is small and often foreign.** Canada's evaluation reports that 62% of VC invested in Canada in 2022-23 was foreign, and 53% of respondents from the Global Innovation Clusters named access to VC as their top commercialization barrier. [P] Strategies seldom change the depth of domestic capital markets.
4. **Talent-to-startup links take years and depend on top faculty.** Gofman and Jin (Journal of Finance, 2024) find that departures of AI professors from US universities (2004-2018) led students to found fewer AI startups and raise less funding, mainly through lost knowledge. [P: abstract] The path from research funding to startup formation runs through trained graduates, which implies lags longer than a typical post-treatment window.
5. **Many strategies are aspirational and unfunded.** Fatima, Desouza and Dawson (Brookings, 2020) reviewed 34 national AI plans (more than 1,700 pages). They found the plans "far more aspirational than practical": they lacked execution detail, named no responsible parties or timelines, and ignored funding realities. [P] CIFAR's 2018 survey "Building an AI World" split strategies into funded ones and unfunded "guiding" documents. [S] A 2023 analysis of 26 European strategies (Public Policy and Administration) found that funding and internal capacity received limited attention. [S]
6. **Measurement.** Deal databases disagree. CSET (Arnold et al., 2020) notes that about 40% of deal amounts are undisclosed and must be imputed. [S] The AI Index uses Quid, while OECD.AI uses Preqin, and their country totals differ. Deal values are also extremely skewed: a few mega-rounds dominate annual sums, so a per-country deal-sum outcome is noisy and heavy-tailed, which reduces statistical power.

### 1.3 Prior empirical or causal studies of strategy effects
- **Liu, Moshirian, Nanda and Xu (2025, working paper)**: policy adoption in 42 countries; outcomes are AI patents and inventor productivity. Novelty rises, and short-run quantity and quality fall. [P] This is the closest causal analogue to the original study.
- **Ahmed and Wahed (2020)**: generalized synthetic control on conference participation. This is a method precedent rather than a strategy study. [S]
- **Canada ISED evaluation (2025)**: programme evaluation of one country's strategy, not a counterfactual design. The evaluation itself says attribution to the strategy is difficult. [P]
- **Not found**: I found no peer-reviewed cross-country causal study, in Research Policy, Technological Forecasting and Social Change, or Government Information Quarterly, that estimates the effect of national AI strategies on publications or VC. The GIQ and TFSC work I found is descriptive, analysing strategy texts, narratives and clusters. **Flag:** a targeted Google Scholar search before release is advisable. If none exists, the original study is a rare causal estimate on this question and should say so cautiously.

---

## 2. Since 2024

### 2.1 New and updated strategies and policy shifts (2024-2026)

**Global count.** OECD.AI lists over 1,000 AI policy initiatives across 69 countries, territories and the EU. [S] As of December 2024, 24 of 27 EU members had national AI strategies. [S] The AI Index 2026 policy chapter says more than half of the strategies newly adopted in 2024 came from emerging economies. [P]

**European Union.**
- The AI Act entered into force on 1 Aug 2024. Prohibitions and AI-literacy duties applied from 2 Feb 2025, and general-purpose AI obligations from 2 Aug 2025. The Act became generally applicable on 2 Aug 2026.
- The Digital Omnibus on AI was proposed on 19 Nov 2025, reached political agreement on 7 May 2026, and entered into force on 27 Jul 2026. It moved the high-risk deadlines to 2 Dec 2027 (Annex III) and 2 Aug 2028 (Annex I). [P: European Commission page]
- InvestAI (11 Feb 2025) aims to mobilise EUR 200B, including a EUR 20B fund for AI gigafactories. Of the total, about EUR 150B is pledged by industry and investors. [S]

**United States.**
- EO 14179 (23 Jan 2025) set the policy aim of "global AI dominance". Biden's EO 14110 had already been revoked (by EO 14148). [S]
- "Winning the Race: America's AI Action Plan" (23 Jul 2025) has more than 90 recommended actions, issued with three executive orders on 23 Jul 2025. [S]
- The Genesis Mission order, EO 14363 (24 Nov 2025), builds a DOE-led platform for AI-driven science. [S]
- The order "Ensuring a National Policy Framework for AI" (11 Dec 2025) created a DOJ task force to challenge state AI laws. [S]
- The thrust of US policy is deregulation and infrastructure, not new research grants of a size comparable to private flows. Federal AI contracts and grants totalled about USD 20.4B over 2013-2024 (AI Index 2026). [P]

**United Kingdom.**
- The AI Opportunities Action Plan (13 Jan 2025) committed to expanding public compute 20-fold by 2030. [S]
- The UK Compute Roadmap (Jul 2025) set aside over GBP 1B to expand the AI Research Resource and up to GBP 750M for an Edinburgh supercomputer. [S]
- By January 2026 there were five AI Growth Zones, with GBP 68B of investment "pledged" (the government's own figure). [S]
- UK public AI contracts reached USD 454M in 2024 (AI Index 2026). [P]

**Canada.**
- Budget 2024 committed CAD 2.4B, of which CAD 2B went to compute.
- The Canadian Sovereign AI Compute Strategy launched in Dec 2024, with up to CAD 1B for public supercomputing. Calls for large-scale supercomputing proposals opened in Apr 2026.
- "AI for All" launched on 4 Jun 2026 (about CAD 2.3B, six pillars; target of raising firm AI adoption from about 12% to 60% by 2034). [S: dollar and target figures are from coverage and the PMO release title; confirm on pm.gc.ca]
- Only 4.7% of Canadian firms had adopted AI in 2024, 28th in the OECD (ISED 2025). [P]

**India.** The IndiaAI Mission (Cabinet approval 7 Mar 2024) has INR 10,371.92 crore over five years. Over 38,000 GPUs have been onboarded at subsidised rates. [S: PIB]

**China.** The State Council's "AI+" Opinions (Guofa [2025] No. 11, Aug 2025) target over 70% adoption of AI agents and devices by 2027 and over 90% by 2030. [S: CSET translation] The AI Index 2026 estimates that government guidance funds have put about USD 184B into AI firms (2000-2023), which private-investment data do not capture. [P]

**Gulf states.**
- Saudi Arabia launched HUMAIN, owned by the Public Investment Fund (PIF), in May 2025, with chip and cloud deals with Nvidia, AMD, AWS and others. [S]
- The UAE announced a 5 GW UAE-US AI Campus in Abu Dhabi. Its first 1 GW is "Stargate UAE" (G42 with OpenAI and Oracle), with phase one due in 2026. [S]
- Saudi Arabia's private AI investment was USD 2.03B in 2025 (AI Index 2026). [P]

**Japan and Korea.**
- Japan's AI Promotion Act (Act No. 53 of 2025, enacted 28 May 2025) has no penalties. Japan adopted its first AI Basic Plan on 23 Dec 2025 and a second on 14 Jul 2026. [S]
- Korea's AI Basic Act took effect on 22 Jan 2026. [S]

**France.** France announced EUR 109B of AI investment at the February 2025 AI Action Summit, which coverage describes as largely private and foreign pledges. [S]

**Sovereign compute counts.** Cumulative public or public-private AI supercomputers in 2025: China 85, Europe and Central Asia 44 (up from 3 in 2018), North America 41 (AI Index 2026). [P]

**Pattern.** Since 2024, strategies have moved from research-and-talent documents toward compute, data-centre and adoption programmes, and toward deregulation (US) or regulation that was then delayed (EU). Many headline numbers are pledges of private or foreign capital, not appropriations.

### 2.2 Observed trends: private AI investment

| Country | 2024 (USD B) | 2025 (USD B) | Cumulative 2013-25 (USD B) | Newly funded AI firms, 2025 |
|---|---|---|---|---|
| United States | 109.1 | 285.9 | 757.3 | 1,953 |
| China | 9.3 | 12.4 | 131.8 | 161 |
| United Kingdom | 4.5 | 5.9 | 34.1 | 172 |
| France | n/a | 4.36 | 15.6 | 84 |
| Canada | n/a | 4.28 | 19.6 | 79 |
| India | n/a | 4.09 | 15.4 | 108 |
| Germany | n/a | 3.89 | 17.2 | 92 |
| Israel | n/a | 3.58 | 18.5 | 64 |
| Saudi Arabia | n/a | 2.03 | n/a | n/a |
| Global private | about 150* | 344.7 | n/a | n/a |

Sources and notes:
- 2024 figures: AI Index 2025. [P] 2025 and cumulative figures: AI Index 2026 (Quid data). [P] "n/a" means the figure was not found in the source, not that the value is zero.
- *The 2024 global private total is reported inconsistently (IEEE Spectrum cites about USD 150B). [S]
- US private AI investment grew 160.2% in 2025, against 32.2% for China and 7.2% for Europe. Generative AI took nearly half of private AI funding, and USD 163.6B of US AI investment was generative AI. [P]
- OECD (17 Feb 2026, Preqin data): AI firms took 61% of all global VC in 2025 (USD 258.7B of USD 427.1B), up from 30% in 2022. [S] US firms took about 75% of AI VC value (USD 194B). [S] The US, UK, Israel and Canada each sent more than 50% of their national VC to AI. [S]

### 2.3 Observed trends: publications and research

- **AI Index 2026** (switched to OpenAlex in 2025), 2024 shares of AI publications: China 17.8%, Europe 11.1%, India 7.6%, United States 7.3%. The "unknown" share jumped to 39.3% in 2024, which the Index attributes to changes in metadata coverage. Citation shares in 2024: China 20.6%, Europe 19.5%, US 12.6%. [P]
- OECD.AI similarly warns of a drop in OpenAlex records in 2024 caused by processing and data-availability changes. [S]
- **AI Index 2025**: more than 242,000 AI publications in 2023. China leads on volume, the US on highly cited work. Notable models in 2024: US 40, China 15, Europe 3. [P]
- **AI Index 2026**: notable models in 2025: US 59, China 35. China's count among the 100 most-cited AI papers rose from 33 (2021) to 41 (2024). Net inflow of AI researchers to the US is down 89% since 2017. [P]
- **MacroPolo talent tracker**: top AI researchers working in the US fell from about 46% to 34%, and in China rose from 27% to 41%, between 2022 and 2025. [S: Carnegie charts]

---

## 3. Implications for the original findings

**Support.**
1. The mechanism evidence fits a research-but-not-investment pattern. Strategy instruments go mainly to public research, institutes, fellowships and compute. These produce papers quickly but are far from the venture market (Liu et al. 2025; ISED 2025).
2. Canada is the strongest case study. It has the oldest funded strategy (2017) and large, documented gains in research capacity. Yet its 2025 private AI investment was USD 4.3B against USD 285.9B in the US, its VC is majority foreign, and its firm adoption ranks 28th in the OECD. Its own evaluators name VC access and scale-up support as the binding constraints.
3. Private AI capital has become more concentrated since 2023. The US share of private AI investment rose to about 83% in 2025, and the top-15 ranking barely changed. A world where location is driven by US ecosystem agglomeration and a few frontier labs is one where a national strategy elsewhere would be hard to detect in deal sums.

**Complications.**
1. **Post-2023 confounding is severe.** The generative AI boom (generative AI took nearly half of 2025 private AI funding, mostly in the US) and the rate cycle (fed funds held at 5.25-5.50% from Jul 2023 until the first cut on 18 Sep 2024) are common shocks that interact with country characteristics. Interactive fixed effects absorb common factors with country-specific loadings, but a shock concentrated in one or two countries, including the US as a potential donor, can distort donor weights. Any extension past 2023 should consider dropping the US and China from the donor pool and running in-time placebos.
2. **Strategy content has changed.** Post-2024 strategies (UK, Canada, India, Gulf, EU InvestAI) centre on compute and data centres and on mobilising private capital. A single binary "strategy adopted" treatment pools different interventions. A strategy-version or funded-versus-unfunded split would make the result easier to interpret.
3. **State capital is not private capital.** China's guidance funds (about USD 184B into AI firms) and the Gulf's sovereign vehicles (PIF/HUMAIN, G42/MGX) direct capital that VC databases record poorly or not at all. A null effect on "private" deals can coexist with large state-directed AI investment. The paper should describe its outcome as recorded private deals, not AI investment in general.
4. **Lags.** Gofman and Jin (2024) show that the route from faculty to startups works through trained graduates. Effects on investment may appear after 2023 for early adopters (strategies from 2017 to 2019). The null finding should be framed as "no detectable effect within the observed horizon", not "no effect".
5. **Quality versus count.** Liu et al. (2025) find lower short-run patent quantity and quality alongside more exploratory work. A publication-count gain could coexist with flat or lower citation impact. A citation-weighted outcome would be a useful robustness check.

**Possible contradiction to check.** If the revision extends the publication series past 2023 with OpenAlex, the 2024 metadata shift (unknown affiliations at 39.3%) can produce artificial country-level drops, or rises from re-attribution. These are unrelated to policy. Freeze the series at 2023, or rebuild counts with a fixed affiliation-resolution method, before reading any post-2023 change as evidence about the publication result.

**Bottom line.** The newer evidence is consistent with "strategies raise research but not (measurable, short-run) private investment", and gives concrete mechanisms for both halves. It also says the investment null is weak evidence of no effect: the outcome is dominated by a US-centred generative AI shock, mega-deal skew, state capital that the data miss, and long lags. The interpretation section should present the null as an absence of detectable short-run effect on recorded private deals.

---

## 4. Sources

Primary or directly read [P]:
- Stanford HAI (2026). *AI Index Report 2026*, Ch. 4 Economy (PDF). https://hai.stanford.edu/assets/files/ai_index_report_2026_chapter_4_economy.pdf ; web summary https://hai.stanford.edu/ai-index/2026-ai-index-report/economy
- Stanford HAI (2026). *AI Index Report 2026*, Ch. 1 Research and Development (PDF). https://hai.stanford.edu/assets/files/ai_index_report_2026_chapter_1_research_development.pdf
- Stanford HAI (2026). *AI Index 2026*, Policy and Governance. https://hai.stanford.edu/ai-index/2026-ai-index-report/policy-and-governance
- Stanford HAI (2026). "Inside the AI Index: 12 Takeaways from the 2026 Report" (13 Apr 2026). https://hai.stanford.edu/news/inside-the-ai-index-12-takeaways-from-the-2026-report
- Stanford HAI (2025). *AI Index Report 2025*, Economy; Research and Development; Policy and Governance. https://hai.stanford.edu/ai-index/2025-ai-index-report/economy ; https://hai.stanford.edu/ai-index/2025-ai-index-report/research-and-development ; https://hai.stanford.edu/ai-index/2025-ai-index-report/policy-and-governance
- Stanford HAI (2024). *AI Index Report 2024*, Research and Development. https://hai.stanford.edu/ai-index/2024-ai-index-report/research-and-development
- ISED Canada, Audit and Evaluation Branch (2025). *Evaluation of the Pan-Canadian Artificial Intelligence Strategy 2.0*. https://ised-isde.canada.ca/site/audits-evaluations/en/evaluation/evaluation-pan-canadian-artificial-intelligence-strategy-20-1
- Liu, L., Moshirian, F., Nanda, V., Xu, S. (2025, working paper). "Innovation Policies and Inventors' Productivity: Evidence from Global AI Initiatives." https://www.pbcsf.tsinghua.edu.cn/__local/6/78/CC/A5C832E92FFF7B83671F4673923_94E4545A_30259B.pdf
- Fatima, S., Desouza, K. C., Dawson, G. S. (2020). "How different countries view artificial intelligence." Brookings. https://www.brookings.edu/articles/how-different-countries-view-artificial-intelligence/
- European Commission (2026). "AI Act: Regulatory framework for AI" (timeline and AI Omnibus). https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai
- Gofman, M., Jin, Z. (2024). "Artificial Intelligence, Education, and Entrepreneurship." *Journal of Finance* 79(1): 631-667. https://econpapers.repec.org/RePEc:bla:jfinan:v:79:y:2024:i:1:p:631-667
- OECD.AI (17 Feb 2026). "Venture capital investments in artificial intelligence through 2025" (summary page; Preqin). https://oecd.ai/en/ai-publications/venture-capital-investments-in-artificial-intelligence-through-2025

Secondary, search summaries, or not fully read [S]:
- OECD (Feb 2026). "AI firms capture 61 percent of global venture capital in 2025." https://www.oecd.org/en/about/news/announcements/2026/02/ai-firms-capture-61-percent-of-global-venture-capital-in-2025.html (returned 403 to automated fetch; figures from coverage)
- Tricot, R. (2021). *Venture capital investments in artificial intelligence: 2012-2020*. OECD Digital Economy Papers No. 319. https://oecd.ai/en/ai-publications/vc-investments ; VentureBeat coverage https://venturebeat.com/2021/09/30/vcs-invested-over-75b-in-ai-startups-in-2020/
- Ahmed, N., Wahed, M. (2020). "The De-democratization of AI: Deep Learning and the Compute Divide in AI Research." arXiv:2010.15581. https://arxiv.org/abs/2010.15581
- Jacob, B., Lefgren, L. (2011). "The impact of research grant funding on scientific productivity." *Journal of Public Economics* 95(9): 1168-1177. https://pmc.ncbi.nlm.nih.gov/articles/PMC3156466
- CSET, Arnold, Z. et al. (2020). *Tracking AI Investment*. https://cset.georgetown.edu/publication/tracking-ai-investment/
- CIFAR (2018). *Building an AI World: Report on National and Regional AI Strategies*. https://cifar.ca/cifarnews/2018/12/06/building-an-ai-world-report-on-national-and-regional-ai-strategies/
- Public Policy and Administration (2023), analysis of 26 European AI strategies (policy-instrument lens). https://journals.sagepub.com/doi/ref/10.1177/09520767231198411
- OECD.AI. National AI policies and strategies dashboard. https://oecd.ai/en/dashboards/overview ; OpenAlex note https://oecd.ai/en/openalex
- White House (2025). EO 14179. https://www.govinfo.gov/content/pkg/DCPD-202500170/html/DCPD-202500170.htm ; AI Action Plan summary (Latham & Watkins) https://www.lw.com/en/insights/2025/07/President-Trump-AI-Action-Plan-Key-Insights
- Morrison Foerster (2025). Genesis Mission EO. https://www.mofo.com/resources/insights/251211-executive-order-establishes-genesis-mission ; Mayer Brown (2025). National Policy Framework EO. https://www.mayerbrown.com/en/insights/publications/2025/12/president-trump-issues-executive-order-on-ensuring-a-national-policy-framework-for-artificial-intelligence
- UK Government (2025). AI Opportunities Action Plan: government response. https://www.gov.uk/government/publications/ai-opportunities-action-plan-government-response/ai-opportunities-action-plan-government-response ; UK Compute Roadmap https://www.gov.uk/government/publications/uk-compute-roadmap/uk-compute-roadmap ; One Year On https://www.gov.uk/government/publications/ai-opportunities-action-plan-one-year-on/ai-opportunities-action-plan-one-year-on
- European Commission (11 Feb 2025). InvestAI. https://digital-strategy.ec.europa.eu/en/news/eu-launches-investai-initiative-mobilise-eu200-billion-investment-artificial-intelligence
- ISED Canada (Dec 2024). Sovereign AI Compute Strategy. https://www.canada.ca/en/innovation-science-economic-development/news/2024/12/canada-to-drive-billions-in-investments-to-build-domestic-ai-compute-capacity-at-home.html ; PMO (4 Jun 2026). "AI for All." https://www.pm.gc.ca/en/news/news-releases/2026/06/04/prime-minister-carney-launches-ai-all-canadas-new-national-artificial
- Government of India, PIB (2024). IndiaAI Mission approval. https://pib.gov.in/PressReleasePage.aspx?PRID=2012355
- CSET (2025). Translation: State Council "AI+" Opinions. https://cset.georgetown.edu/publication/china-ai-plus-opinions-2025/
- Abu Dhabi Media Office (2025). Stargate UAE. https://www.mediaoffice.abudhabi/en/technology/global-tech-alliance-launches-stargate-uae/ ; The Decoder (2025). HUMAIN launch. https://the-decoder.com/saudi-arabia-founds-ai-company-humain-us-relaxes-chip-export-rules-for-gulf-states/
- White & Case (2025). Japan AI Promotion Act. https://www.whitecase.com/insight-alert/japans-first-ai-legislation-becomes-law-focus-promoting-research-and-development-no ; Cabinet Office Japan AI Basic Plan https://www8.cao.go.jp/cstp/ai/ai_plan/aiplan_eng_20260116.pdf
- Cooley (2026). South Korea AI Basic Act. https://www.cooley.com/news/insight/2026/2026-01-27-south-koreas-ai-basic-act-overview-and-key-takeaways
- Euronews (2025). EU to mobilise EUR 200B; France EUR 109B. https://www.euronews.com/next/2025/02/11/eu-to-mobilise-200-billion-for-ai-investment
- BMFTR (Germany). Artificial Intelligence (competence centres). https://www.bmftr.bund.de/EN/Research/EmergingTechnologies/ArtificialIntelligence/artificialintelligence_node.html
- Carnegie Endowment (2025). "Who's ahead in the global AI talent race" (MacroPolo tracker data). https://carnegieendowment.org/features/whos-ahead-in-the-global-ai-talent-race
- Federal Reserve. FOMC statements: 20 Mar 2024 (hold at 5.25-5.50%) https://www.federalreserve.gov/newsevents/pressreleases/monetary20240320a.htm ; 18 Sep 2024 (first cut) https://www.federalreserve.gov/newsevents/pressreleases/monetary20240918a.htm (the September statement was not fetched)

### Not verified / open items
- OECD 2026 VC brief country shares (US 75%, China about 5%): secondary only, because the OECD site blocked fetching.
- Canada "AI for All" dollar amount (CAD 2.3B) and targets: from coverage; confirm on pm.gc.ca.
- France EUR 109B composition, HUMAIN deal values, and Stargate UAE timeline: secondary press only.
- Which order revoked EO 14110: sources conflict (14148 vs 14179); check the Federal Register.
- No peer-reviewed cross-country causal study of national AI strategies on publications or VC was found. A gap in my search is possible.
- Publication shares across AI Index editions are not comparable: the Index changed database (to OpenAlex in 2025), and 2024 OpenAlex affiliation metadata degraded.
