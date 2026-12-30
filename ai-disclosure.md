# AI-use disclosure and verification

Complete this file even if you did not use an AI tool materially.

## Assistance used

For each tool, state:

- tool and model, if known;
- task for which it was used;
- which submitted files or passages it influenced; and
- what you changed after reviewing its output.

- **Tool and model:** Gemini (conversational AI assistant).
- **Task for which it was used:** Setting up the `uv` virtual environment and debugging `ModuleNotFoundError` / PEP 668 errors; writing and patching Python scripts for TfL Unified API ingestion (handling empty JSON responses and rate limits), Excel sheet parsing, station name normalization/alias mapping, and matplotlib figure generation; reviewing exported figures for visual defects; and drafting template text for the project documentation.
- **Submitted files and passages influenced:** `src/fetch_tfl_stations.py`, `src/prepare_data.py`, `src/make_figures.py`, `figures/fig1_footfall_recovery.png` through `figures/fig5_recommendation_map.png`, `README.md`, `story.md`, `data/README.md`, `contribution-statement.md`, and this file.
- **What you changed after reviewing its output:**
  - Updated `src/fetch_tfl_stations.py` to add `time.sleep(0.1)` and guard against empty/invalid JSON responses from `/StopPoint/{id}`.
  - Added an explicit 8-station `NAME_ALIASES` dictionary in `src/prepare_data.py` after inspecting the 2025 Excel workbook to resolve unmatched hubs (`Bank`, `Bethnal Green`, `Hammersmith (Dist&Picc Line)`, `Heathrow Terminals 2 & 3`, `Heathrow Terminal 4`, `Heathrow Terminal 5`, `Liverpool Street`, and `Shepherd's Bush (Central)`).
  - Iteratively refined `src/make_figures.py` across multiple exports: adjusted `(dx, dy)` label offsets in Figure 1 to eliminate overlaps, deduplicated `Holborn` in Figure 2 (coloring it purple as a shared interchange), wrapped clipped two-line source notes and subtitles in Figures 3 and 4, and removed branch-jumping diagonal lines while separating callout boxes in Figure 5.
  - Tailored `story.md`, `contribution-statement.md`, and `ai-disclosure.md` to match the required submission templates and inserted personal/author details.

## Verification record

For each materially AI-assisted element, record the checks you performed. Relevant evidence may
include direct recalculation of plotted values, inspection of groupings and filters, comparison
with documentation, a fresh top-to-bottom run, or an accessibility check. “The output looked
correct” is not verification.

- **Fresh top-to-bottom execution:** Ran `src/fetch_tfl_stations.py`, `src/prepare_data.py`, and `src/make_figures.py` locally inside `.venv` (`Python 3.14.7`) from the project root and confirmed clean exits with no unhandled exceptions.
- **Data ingestion and API check (`src/fetch_tfl_stations.py` → `data/tfl_stations_raw.csv`):** Verified console output showing `102` line-station rows, `101` unique `naptan_id` stations, `0` duplicate `(line, naptan_id)` pairs, and `0` missing `lat`/`lon` coordinates. Inspected the first 10 rows and noted that `step_free_to_platform` returned `None` across all `102` rows (documented as a limitation requiring external verification).
- **Excel schema, filtering, and merge check (`src/prepare_data.py` → `data/tfl_analysis.csv`):** Inspected workbook sheet names (`Annualised` for 2019; `AC25_v08.2_E9_annualised` for 2025), header rows, and `Mode == "LU"` filtering. Verified the 8 alias mappings directly against the 2025 Excel `Station` column strings and confirmed `0` duplicate `(line, key)` pairs, `0` missing 2019 counts (`Missing 2019 counts (0): []`), and `0` missing 2025 counts (`Missing 2025 counts (0): []`).
- **Spot-check of plotted metrics:** Cross-checked top 10 station numbers from `src/prepare_data.py` console output against Figures 1, 2, 4, and 5—confirming e.g. King's Cross St. Pancras (`73.57M`, `−16.7%`, `26.9%` weekend), Tottenham Court Road (`60.81M`, `+44.8%`, `26.6%`), Bank (`41.12M`, `−33.5%`, `11.1%`), South Kensington (`27.83M`, `−15.8%`, `25.5%`), Leicester Square (`26.34M`, `−23.8%`, `30.5%`), and Holborn (`17.6%` weekend share, plotted once rather than duplicated).
- **Visual and accessibility inspection (`figures/fig1_*.png` – `fig5_*.png`):** Opened and inspected all five exported PNGs across three rounds of revision to confirm zero overlapping labels, zero clipped titles/subtitles/source notes, unique-station counting (`n=101` in Figure 1; 15 unique bars in Figure 2), colorblind-distinct Central/Piccadilly/Holborn encoding (`#DC241F`, `#003688`, `#6B4C9A`), and descriptive alt text in `story.md`.

You remain responsible for every submitted line, chart, and claim.