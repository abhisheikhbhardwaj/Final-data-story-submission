# Contribution statement

## Submission type

- [x] Individual
- [ ] Team of two
- [ ] Team of three

## Contributors and work completed

Name each contributor and describe their specific work on question formulation, data preparation,
analysis, chart design, coding, writing, verification, and project coordination. Avoid percentages
or vague labels such as “helped with charts” without explaining the contribution.

| Contributor | Specific contributions |
| --- | --- |
| Abhishek Bhardwaj | Formulated the stakeholder question for the TfL committee; retrieved and cached station metadata via the TfL Unified API (`src/fetch_tfl_stations.py`); downloaded and inspected TfL Annual Station Counts (2019–2025); implemented data cleaning, station name normalization, 8-station alias mapping, and merging (`src/prepare_data.py`), verifying 102/102 matches with 0 duplicates and 0 missing values; designed, generated, and iteratively refined all five figures (`src/make_figures.py`), resolving label overlaps, the duplicate Holborn bar, clipped text, and stray map lines; authored `story.md`, `README.md`, `data/README.md`, `ai-disclosure.md`, and this contribution statement. |

## Shared understanding

For a team submission, every member confirms that they reviewed the complete project, can explain
the central calculations and design decisions, and takes responsibility for the submitted work.

**Confirmation by all contributors:** `This is an individual submission.`

For an individual submission, write: “This is an individual submission.”