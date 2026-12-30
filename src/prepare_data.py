from pathlib import Path
import re
import pandas as pd

STATIONS_PATH = Path("data/tfl_stations_raw.csv")
COUNTS_2019_PATH = Path("data/AnnualisedEntryExit_2019.xlsx")
COUNTS_2025_PATH = Path("data/AC2025_AnnualisedEntryExit_public.xlsx")
OUTPUT_PATH = Path("data/tfl_analysis.csv")

NAME_ALIASES = {
    "bank": "bank and monument",
    "bethnal green": "bethnal green lu",
    "hammersmith (distandpicc line)": "hammersmith (dis)",
    "heathrow terminal 4": "heathrow terminal 4 lu",
    "heathrow terminal 5": "heathrow terminal 5 lu",
    "heathrow terminals 2 and 3": "heathrow terminals 123 lu",
    "liverpool street": "liverpool street lu",
    "shepherd's bush (central)": "shepherd's bush lu",
}


def norm_name(name: str) -> str:
    """Normalize station names for reliable merging across TfL datasets."""
    if pd.isna(name):
        return ""
    s = str(name).lower().strip()
    s = s.replace("underground station", "").replace("(london)", "")
    s = s.replace("&", "and").replace("st.", "st")
    s = re.sub(r"\s+", " ", s).strip()
    return s


def load_2019() -> pd.DataFrame:
    df = pd.read_excel(COUNTS_2019_PATH, sheet_name="Annualised", header=6)
    df = df[df["Mode"].astype(str).str.strip() == "LU"].copy()

    out = pd.DataFrame({
        "station_2019": df["Station"],
        "key": df["Station"].apply(norm_name),
        "annual_2019": pd.to_numeric(df["en/ex"], errors="coerce"),
    })
    return out.drop_duplicates(subset=["key"])


def load_2025() -> pd.DataFrame:
    df = pd.read_excel(
        COUNTS_2025_PATH, sheet_name="AC25_v08.2_E9_annualised", header=5
    )
    df = df[df["Mode"].astype(str).str.strip() == "LU"].copy()

    mon = pd.to_numeric(df["Monday"], errors="coerce") + pd.to_numeric(df["Monday.1"], errors="coerce")
    mid = pd.to_numeric(df["Midweek (Tue-Thu)"], errors="coerce") + pd.to_numeric(df["Midweek (Tue-Thu).1"], errors="coerce")
    fri = pd.to_numeric(df["Friday"], errors="coerce") + pd.to_numeric(df["Friday.1"], errors="coerce")
    sat = pd.to_numeric(df["Saturday"], errors="coerce") + pd.to_numeric(df["Saturday.1"], errors="coerce")
    sun = pd.to_numeric(df["Sunday"], errors="coerce") + pd.to_numeric(df["Sunday.1"], errors="coerce")

    weekday_total = mon + (3 * mid) + fri
    weekend_total = sat + sun
    weekly_calc = weekday_total + weekend_total

    out = pd.DataFrame({
        "station_2025": df["Station"],
        "key": df["Station"].apply(norm_name),
        "annual_2025": pd.to_numeric(df["Annualised"], errors="coerce"),
        "weekday_enex_2025": weekday_total,
        "weekend_enex_2025": weekend_total,
        "weekend_share_2025": (weekend_total / weekly_calc) * 100,
    })
    return out.drop_duplicates(subset=["key"])


def main():
    stations = pd.read_csv(STATIONS_PATH)
    stations["key"] = stations["station_name"].apply(norm_name).replace(NAME_ALIASES)

    c2019 = load_2019()
    c2025 = load_2025()

    print(f"Stations file rows: {len(stations)} (unique keys: {stations['key'].nunique()})")
    print(f"2019 LU rows: {len(c2019)}")
    print(f"2025 LU rows: {len(c2025)}")

    merged = stations.merge(c2019, on="key", how="left").merge(c2025, on="key", how="left")
    merged["pct_change_2019_2025"] = (
        (merged["annual_2025"] - merged["annual_2019"]) / merged["annual_2019"]
    ) * 100

    # Verification checks
    missing_2019 = merged[merged["annual_2019"].isna()]["station_name"].tolist()
    missing_2025 = merged[merged["annual_2025"].isna()]["station_name"].tolist()
    print("\n--- Verification Checks ---")
    print("Duplicate (line, key):", merged.duplicated(["line", "key"]).sum())
    print(f"Missing 2019 counts ({len(missing_2019)}): {missing_2019}")
    print(f"Missing 2025 counts ({len(missing_2025)}): {missing_2025}")

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    merged.to_csv(OUTPUT_PATH, index=False)
    print(f"\nSaved {len(merged)} rows to {OUTPUT_PATH}")

    print("\nTop 10 busiest stations (2025, millions):")
    top10 = merged.sort_values("annual_2025", ascending=False).head(10)
    for _, r in top10.iterrows():
        print(
            f"  {r['station_name']:24s} ({r['line']:10s}): "
            f"{r['annual_2025']/1e6:5.2f}M | "
            f"vs 2019: {r['pct_change_2019_2025']:+5.1f}% | "
            f"weekend: {r['weekend_share_2025']:4.1f}%"
        )


if __name__ == "__main__":
    main()