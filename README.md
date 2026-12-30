# The Next Three Step-Free Tube Studies: Central & Piccadilly Lines

## Audience, decision, and question

- **Audience:** Transport for London (TfL) committee responsible for commissioning step-free access feasibility studies.
- **Decision or discussion:** Which **three** non-step-free stations on the Central and Piccadilly lines should be shortlisted first for step-free access feasibility studies?
- **Central question:** To advise the TfL committee on commissioning three step-free access feasibility studies on the Central and Piccadilly lines, which three stations should be prioritized to balance post-pandemic footfall resilience, weekday vs. weekend travel demand, and fare-zone coverage?

## Executive summary

Using TfL Annual Station Counts (2019 and 2025, London Underground mode) joined with station sequences, coordinates, and fare zones from the TfL Unified API (`101` unique stations; `102` line-station pairs), this data story shows that annual footfall totals alone mask major shifts in post-pandemic recovery and weekly travel patterns. Elizabeth line interchanges surged well above 2019 baselines—led by Tottenham Court Road (`60.8M`, `+44.8%`) and Bond Street (`42.3M`, `+12.8%`)—while traditional hubs remain substantially below pre-pandemic levels, and weekend share ranges nearly threefold from `11.1%` at Bank to `30.5%` at Leicester Square. Synthesizing volume, recovery, weekend demand, and interchange value points to **Holborn**, **Leicester Square**, and **South Kensington** as three high-value feasibility study candidates, with the important caveat that current platform-level step-free status and engineering constraints must be verified externally before committing funds.

## Project structure

```text
project_template_final/
├── README.md
├── story.md
├── ai-disclosure.md
├── contribution-statement.md
├── src/
│   ├── fetch_tfl_stations.py   # 1. Fetch line sequences & station metadata from TfL API
│   ├── prepare_data.py         # 2. Clean, normalize, alias-map, and merge 2019 & 2025 counts
│   └── make_figures.py         # 3. Generate all five final PNG figures into figures/
├── data/
│   ├── README.md
│   ├── AnnualisedEntryExit_2019.xlsx
│   ├── AC2025_AnnualisedEntryExit_public.xlsx
│   ├── tfl_stations_raw.csv
│   └── tfl_analysis.csv
└── figures/
    ├── fig1_footfall_recovery.png
    ├── fig2_weekday_weekend.png
    ├── fig3_line_zone_profile.png
    ├── fig4_candidate_scorecard.png
    └── fig5_recommendation_map.png