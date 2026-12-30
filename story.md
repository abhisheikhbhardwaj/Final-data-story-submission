# The Next Three Step-Free Tube Studies: Central and Piccadilly Lines

- **Audience:** Transport for London (TfL) committee responsible for commissioning step-free access feasibility studies.
- **Reader knowledge and terms that need explaining:** Readers know London Underground operations and fare zones, but need brief definitions for *annualised entries and exits* (estimated total annual passenger taps/counts entering and exiting a station, combining London Underground mode only) and *weekend share* (Saturday + Sunday entries and exits as a percentage of total weekly entries and exits).
- **Viewing context and access needs:** Read as a standalone committee briefing document (GitHub/Markdown preview and exported figures). All charts use colorblind-safe red (`#DC241F`, Central), blue (`#003688`, Piccadilly), and purple (`#6B4C9A`, shared Holborn) with direct labels, legible font sizes, and descriptive alt text.
- **Decision or discussion:** Which **three** stations on the Central and Piccadilly lines should be shortlisted first for step-free access feasibility studies?
- **Central question:** Balancing post-pandemic footfall resilience, weekday vs. weekend travel demand, and fare-zone coverage across the Central and Piccadilly lines, which three stations represent the strongest candidates for step-free feasibility studies?
- **One-sentence takeaway:** Combined footfall, recovery, and weekend-use evidence points to **Holborn**, **Leicester Square**, and **South Kensington** as three high-value feasibility study candidates—subject to verifying current platform-level accessibility and engineering constraints before committing funds.

---

## Opening

Commissioning step-free upgrades across the Underground is capital-intensive, so prioritizing the right feasibility studies matters. Relying on raw 2025 annual footfall alone risks over-investing in stations that are mainly weekday-commuter hubs or missing stations where post-pandemic travel has shifted dramatically.

The first figure below introduces the pattern that motivates our analysis: **2025 demand has diverged sharply relative to 2019**. While Elizabeth line interchanges surged, several traditional hubs remain well below pre-pandemic levels. This pattern *suggests* that a shortlist should weigh both current scale and recovery resilience—rather than treating 2025 totals as a static baseline.

---

## Evidence 1 — establish the pattern

![Scatter plot showing 2025 annualised station entries and exits in millions on the x-axis versus percentage change from 2019 on the y-axis for 101 unique Central and Piccadilly line stations. Tottenham Court Road (+44.8%) and Bond Street (+12.8%) sit above the 0% dashed line, while Oxford Circus (-33.0%), Bank (-33.5%), and Piccadilly Circus (-37.4%) sit below.](figures/fig1_footfall_recovery.png)

Comparing 2025 annualised entries and exits (in millions, London Underground mode) against the 2019 pre-pandemic baseline separates growing interchanges from slower-recovering hubs. **Tottenham Court Road (60.8M, +44.8%)** and **Bond Street (42.3M, +12.8%)** stand well above 2019 levels—consistent with the arrival of the Elizabeth line, though this descriptive chart does not causally isolate that effect. By contrast, **Oxford Circus (52.3M, −33.0%)**, **Bank (41.1M, −33.5%)**, and **Piccadilly Circus (24.0M, −37.4%)** remain far below their 2019 counts. Note that each dot represents one unique station (`n=101`; Holborn is plotted once rather than duplicated across both lines).

---

## Evidence 2 — deepen or test the pattern

![Horizontal stacked bar chart comparing Saturday plus Sunday weekend share versus Monday to Friday weekday share for the 15 busiest unique stations on the Central and Piccadilly lines in 2025. Leicester Square has the highest weekend share at 30.5%, Bank has the lowest at 11.1%, and Holborn is shown once in purple at 17.6%.](figures/fig2_weekday_weekend.png)

Building directly on Evidence 1, similar annual totals can conceal very different weekly travel patterns. Across the 15 busiest unique stations in 2025, **weekend share** (Saturday + Sunday entries and exits as a % of the weekly total) ranges nearly threefold: from **11.1% at Bank** (overwhelmingly weekday commuter demand) to **30.5% at Leicester Square** and **28.0% at Piccadilly Circus** (strong leisure, tourism, and cultural demand). **Holborn**—the only station served by both the Central and Piccadilly lines, shown once in purple—records **17.6%** weekend share, reflecting heavy weekday interchange traffic.

---

## Evidence 3 — support the implication

![Grouped bar chart showing median 2025 annualised entries and exits in millions by primary fare zone (Zones 1 to 6) for the Central and Piccadilly lines, with station counts (n) labeled above each bar.](figures/fig3_line_zone_profile.png)

While Evidence 1 and 2 focus on the busiest hubs, fare-zone profiles show the geographic trade-off. *Median* 2025 footfall (a summary measure, not individual station counts) drops steeply from Zone 1 (**15.8M** Central; **17.3M** Piccadilly) to Zones 4–6 (**1.5M–2.2M**). However, outer zones contain a large share of stations on both lines (for example, `n=15` Central line stations in Zone 4), reminding the committee that focusing purely on Zone 1 volume leaves outer-London neighbourhoods out of consideration.

---

## Evidence 4 — multi-criteria trade-off scorecard

![Heatmap scorecard ranking the top 12 unique stations by an equal-weighted percentile across 2025 footfall, 2019 to 2025 percentage change, and 2025 weekend share.](figures/fig4_candidate_scorecard.png)

To test which stations balance all three observed metrics rather than optimizing for one, this scorecard ranks the 12 highest-scoring unique stations using an **equal-weighted percentile** of 2025 footfall, 2019–2025 recovery, and weekend share. This is an analytical summary, not raw data: **South Kensington (27.8M, −15.8%, 25.5% weekend)** and **Leicester Square (26.3M, −23.8%, 30.5% weekend)** perform consistently well across volume, resilience, and weekend demand.

---

## Evidence 5 — recommended feasibility study locations

![Geographic map of Central and Piccadilly line stations with circle area proportional to 2025 annualised entries and exits, highlighting Holborn, Leicester Square, and South Kensington in yellow with non-overlapping callout boxes.](figures/fig5_recommendation_map.png)

Bringing the spatial footprint together with the preceding evidence, three central stations stand out for feasibility studies:

1. **Holborn** — The only direct interchange between the Central and Piccadilly lines; a step-free upgrade here would serve passengers transferring across both lines.
2. **Leicester Square** — High annual footfall (**26.3M**) paired with the highest weekend share among the top 15 busiest stations (**30.5%**), serving a major West End hub.
3. **South Kensington** — Strong footfall (**27.8M**), resilient post-pandemic recovery (**−15.8%** vs. 2019), and substantial weekend museum/cultural demand (**25.5%**).

---

## Implication and limitations

**What the data shows:** Between 2019 and 2025, footfall recovery varied widely across Central and Piccadilly line stations, weekly travel mixes split sharply between commuter-heavy and weekend-heavy hubs, and median demand is heavily concentrated in Zone 1.

**Interpretation and practical implication:** Commissioning feasibility studies at **Holborn**, **Leicester Square**, and **South Kensington** targets high-volume, multi-purpose stations—two with strong weekend/leisure demand and one serving as the sole direct interchange between both lines—while future study rounds should separately evaluate outer-zone equity gaps.

**Decision-relevant limitations:**
- **Step-free status must be verified externally:** TfL's Unified API `/StopPoint/{id}` metadata did not return `StepFreeAccessToPlatform` flags during data collection. The committee must cross-check current step-free access status and nearby accessible alternatives (Elizabeth line, Overground, District/Circle) before commissioning studies.
- **No causal attribution:** Comparing 2019 and 2025 describes *where* demand changed, not *why* (e.g., Elizabeth line openings, remote work, or tourism shifts are plausible context rather than measured causes).
- **Mode and zone scope:** Footfall reflects London Underground (`LU`) mode only, and multi-zone stations are assigned to their lowest numbered zone in Figure 3.