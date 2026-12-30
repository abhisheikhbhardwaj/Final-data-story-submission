import json
import time
from pathlib import Path
import pandas as pd
import requests

BASE_URL = "https://api.tfl.gov.uk"
LINES = ["central", "piccadilly"]
OUTPUT_PATH = Path("data/tfl_stations_raw.csv")


def fetch_line_sequence(line_id: str) -> pd.DataFrame:
    """Fetch ordered station stop points along a Tube line."""
    url = f"{BASE_URL}/Line/{line_id}/Route/Sequence/inbound"
    resp = requests.get(url, timeout=30)
    resp.raise_for_status()
    data = resp.json()

    rows = []
    seen = set()
    for seq in data.get("stopPointSequences", []):
        for stop in seq.get("stopPoint", []):
            stop_id = stop.get("id")
            if stop_id and stop_id not in seen:
                seen.add(stop_id)
                rows.append(
                    {
                        "line": line_id,
                        "naptan_id": stop_id,
                        "station_name": stop.get("name", "").replace(
                            " Underground Station", ""
                        ),
                        "lat": stop.get("lat"),
                        "lon": stop.get("lon"),
                        "zone": stop.get("zone"),
                    }
                )
    return pd.DataFrame(rows)


def fetch_station_accessibility(naptan_id: str) -> dict:
    """Query detailed StopPoint metadata for step-free access properties."""
    url = f"{BASE_URL}/StopPoint/{naptan_id}"
    empty_result = {
        "step_free_to_platform": None,
        "step_free_to_train": None,
        "access_via_lift": None,
        "accessible_note": None,
        "additional_props_raw": None,
    }

    try:
        resp = requests.get(url, timeout=30)
        if resp.status_code != 200 or not resp.text.strip():
            return empty_result
        data = resp.json()
    except (requests.RequestException, ValueError):
        return empty_result

    props = {}
    for p in data.get("additionalProperties", []):
        key = p.get("key")
        if key in {
            "StepFreeAccessToPlatform",
            "StepFreeAccessToTrain",
            "AccessViaLift",
            "AccessibleNote",
            "BoardingRamps",
        }:
            props[key] = p.get("value")

    return {
        "step_free_to_platform": props.get("StepFreeAccessToPlatform"),
        "step_free_to_train": props.get("StepFreeAccessToTrain"),
        "access_via_lift": props.get("AccessViaLift"),
        "accessible_note": props.get("AccessibleNote"),
        "additional_props_raw": json.dumps(props),
    }


def main():
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)

    frames = [fetch_line_sequence(line) for line in LINES]
    df = pd.concat(frames, ignore_index=True)

    print(f"Fetched {len(df)} line-station rows.")
    print(f"Unique stations across both lines: {df['naptan_id'].nunique()}")

    unique_ids = df["naptan_id"].unique()
    access_records = []
    for idx, naptan_id in enumerate(unique_ids, start=1):
        rec = fetch_station_accessibility(naptan_id)
        rec["naptan_id"] = naptan_id
        access_records.append(rec)
        time.sleep(0.1)  # Gentle pause to avoid TfL API rate limits
        if idx % 20 == 0 or idx == len(unique_ids):
            print(f"  Checked accessibility for {idx}/{len(unique_ids)} stations...")

    access_df = pd.DataFrame(access_records)
    merged = df.merge(access_df, on="naptan_id", how="left")

    print("\n--- Verification Checks ---")
    print("Duplicate (line, naptan_id) pairs:", merged.duplicated(["line", "naptan_id"]).sum())
    print("Missing lat/lon:", merged[["lat", "lon"]].isna().sum().to_dict())
    print("Step-free to platform counts:\n", merged["step_free_to_platform"].value_counts(dropna=False))

    merged.to_csv(OUTPUT_PATH, index=False)
    print(f"\nSaved output to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()