# Project data

## Source and permission

- **Dataset title:**
  1. TfL Annual Station Counts — Annualised Entries & Exits (`2019` and `2025` workbooks: `AnnualisedEntryExit_2019.xlsx`, `AC2025_AnnualisedEntryExit_public.xlsx`)
  2. TfL Unified API Station Metadata & Line Sequences (cached locally in `data/tfl_stations_raw.csv`)
- **Creator or publisher:** Transport for London (TfL)
- **Source location:**
  1. TfL Crowding & Station Counts Open Data Portal: `https://crowding.data.tfl.gov.uk/`
  2. TfL Unified API: `https://api.tfl.gov.uk/Line/{central,piccadilly}/Route/Sequence/inbound` and `https://api.tfl.gov.uk/StopPoint/{naptan_id}`
- **Licence or terms of use:** TfL Open Data terms (powered by TfL Open Data; contains OS data © Crown copyright and database rights where applicable; attribution required).
- **Date accessed:** 30 December 2026
- **May the data be redistributed with this project?** Yes, under TfL Open Data attribution terms. (No confidential, personal, or restricted data is included.)

## Coverage and grain

- **Period:** 2019 (pre-pandemic baseline) and 2025 (latest annualised release, `version_v08.2`, published `2026-07-06`).
- **Population & mode:** London Underground (`Mode == "LU"`) stations on the **Central** and **Piccadilly** lines. Other modes (Elizabeth line, Overground, DLR, National Rail) at shared interchanges are excluded from the station counts.
- **Geography:** Greater London and outer-zone termini served by the Central and Piccadilly lines (Zones 1–6).
- **Unit of observation (grain):**
  - `data/tfl_stations_raw.csv` and `data/tfl_analysis.csv`: One row per `(line, naptan_id)` pair (`102` rows covering `101` unique stations; **Holborn** appears once for `central` and once for `piccadilly`).
  - Unique-station analyses and rankings (Figures 1, 2, 4, and 5 callouts): Deduplicated on `station_name` (`n=101` unique stations).
- **Exclusions:** Non-`LU` rows in the TfL Excel workbooks (e.g., `LO`, `DLR`, `TfL Rail`) are filtered out. `step_free_to_platform` metadata is not available from `/StopPoint/{id}` in this API run (all `102` rows returned `None`).

## Data dictionary

| Field | Meaning | Unit or coding | Missing-value meaning |
| --- | --- | --- | --- |
| `line` | Underground line name | `central` or `piccadilly` | No missing values |
| `naptan_id` | TfL NaPTAN unique stop identifier | String (e.g., `940GZZLU...`) | No missing values |
| `station_name` | Station name from TfL Unified API (`" Underground Station"` stripped) | String | No missing values |
| `lat`, `lon` | Geographic coordinates | Decimal degrees (`WGS84`) | No missing values (`0` missing) |
| `zone` | TfL fare zone (multi-zone formatted e.g. `3+4`) | String (`1`–`6`) | No missing values |
| `key` | Normalized lowercase station name after `NAME_ALIASES` mapping | String | No missing values |
| `annual_2019` | 2019 annualised entries & exits (`en/ex` column, `LU` mode) | Persons / year | `0` missing after alias mapping |
| `annual_2025` | 2025 annualised entries & exits (`Annualised` column, `LU` mode) | Persons / year | `0` missing after alias mapping |
| `weekday_enex_2025` | Sum of weekday entries & exits: `Mon + 3×Midweek(Tue–Thu) + Fri` |