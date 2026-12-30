from pathlib import Path
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np
import pandas as pd

DATA_PATH = Path("data/tfl_analysis.csv")
FIG_DIR = Path("figures")
FIG_DIR.mkdir(parents=True, exist_ok=True)

LINE_COLORS = {"central": "#DC241F", "piccadilly": "#003688", "both": "#6B4C9A"}
LINE_LABELS = {"central": "Central line", "piccadilly": "Piccadilly line"}

plt.rcParams.update({
    "font.family": "sans-serif",
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.edgecolor": "#cccccc",
    "axes.grid": True,
    "grid.color": "#eeeeee",
    "grid.linewidth": 0.8,
})

SOURCE_NOTE = (
    "Sources: TfL Annual Station Counts (2019 & 2025, London Underground mode); "
    "TfL Unified API (line sequences & coordinates)."
)


def make_fig1(df: pd.DataFrame) -> None:
    """Figure 1: 2025 Footfall vs. Post-Pandemic Recovery (2019 to 2025)."""
    fig, ax = plt.subplots(figsize=(11, 6.5), dpi=300)

    # Deduplicate Holborn so it isn't plotted twice on top of itself
    plot_df = df.drop_duplicates(subset=["station_name"]).copy()

    for line, color in [("central", LINE_COLORS["central"]), ("piccadilly", LINE_COLORS["piccadilly"])]:
        sub = plot_df[plot_df["line"] == line]
        ax.scatter(
            sub["annual_2025"] / 1e6,
            sub["pct_change_2019_2025"],
            c=color,
            alpha=0.8,
            s=65,
            edgecolors="white",
            linewidth=0.7,
            label=LINE_LABELS[line],
            zorder=3,
        )

    ax.axhline(0, color="#555555", linestyle="--", linewidth=1, zorder=2)

    # Custom (dx, dy) offsets to eliminate all label overlaps
    label_offsets = {
        "King's Cross St. Pancras": (-55, 10),
        "Tottenham Court Road": (6, 4),
        "Liverpool Street": (6, 5),
        "Stratford": (-5, 9),
        "Oxford Circus": (6, 5),
        "Bond Street": (6, 5),
        "Bank": (6, 5),
        "Green Park": (7, -11),
        "Leicester Square": (-35, 11),
        "Piccadilly Circus": (7, -11),
        "Finsbury Park": (-42, 11),
        "Ealing Broadway": (6, 5),
    }
    for name, (dx, dy) in label_offsets.items():
        row = plot_df[plot_df["station_name"] == name]
        if not row.empty:
            r = row.iloc[0]
            ax.annotate(
                name,
                (r["annual_2025"] / 1e6, r["pct_change_2019_2025"]),
                xytext=(dx, dy),
                textcoords="offset points",
                fontsize=8,
                color="#222222",
            )

    ax.set_xlabel("2025 Annualised Entries & Exits (millions)", fontsize=10, fontweight="bold")
    ax.set_ylabel("Change vs. 2019 (%)", fontsize=10, fontweight="bold")
    ax.legend(frameon=True, facecolor="white", edgecolor="#dddddd", loc="lower right")

    fig.suptitle(
        "Elizabeth Line Interchanges Surged While Traditional Hubs Remain Below 2019 Footfall",
        fontsize=13, fontweight="bold", x=0.06, ha="left", y=0.96,
    )
    ax.set_title(
        "2025 annualised station entries & exits vs. % change from 2019 (Central & Piccadilly lines, n=101 unique stations)",
        fontsize=9.5, color="#555555", loc="left", pad=12,
    )
    fig.text(0.06, 0.02, SOURCE_NOTE, fontsize=8, color="#666666")
    plt.tight_layout(rect=[0.04, 0.04, 0.98, 0.91])
    plt.savefig(FIG_DIR / "fig1_footfall_recovery.png", dpi=300)
    plt.close(fig)


def make_fig2(df: pd.DataFrame) -> None:
    """Figure 2: Weekend Share of Weekly Footfall (Top 15 Unique Busiest Stations)."""
    # Find stations served by both lines (Holborn)
    line_counts = df.groupby("station_name")["line"].nunique()
    shared = set(line_counts[line_counts > 1].index)

    top15 = (
        df.drop_duplicates(subset=["station_name"])
        .sort_values("annual_2025", ascending=False)
        .head(15)
        .copy()
    )
    top15["color"] = top15.apply(
        lambda r: LINE_COLORS["both"] if r["station_name"] in shared else LINE_COLORS[r["line"]],
        axis=1,
    )
    top15["display_name"] = top15["station_name"].apply(
        lambda s: f"{s} (Central & Picc.)" if s in shared else s
    )
    top15 = top15.sort_values("weekend_share_2025", ascending=True)

    fig, ax = plt.subplots(figsize=(10.5, 6.5), dpi=300)
    y_pos = np.arange(len(top15))
    ax.barh(y_pos, top15["weekend_share_2025"], color=top15["color"], height=0.68, alpha=0.88, zorder=3)
    ax.barh(
        y_pos,
        100 - top15["weekend_share_2025"],
        left=top15["weekend_share_2025"],
        color="#e6e9ec",
        height=0.68,
        zorder=2,
    )

    for idx, (_, r) in enumerate(top15.iterrows()):
        ax.text(
            r["weekend_share_2025"] - 0.8,
            idx,
            f"{r['weekend_share_2025']:.1f}%",
            va="center",
            ha="right",
            color="white",
            fontsize=8.5,
            fontweight="bold",
        )

    ax.set_yticks(y_pos)
    ax.set_yticklabels(top15["display_name"], fontsize=9)
    ax.set_xlim(0, 100)
    ax.set_xlabel("Share of Weekly Entries & Exits (%)", fontsize=10, fontweight="bold")
    ax.grid(axis="y", visible=False)

    legend_handles = [
        mpatches.Patch(color=LINE_COLORS["central"], label="Weekend share — Central line"),
        mpatches.Patch(color=LINE_COLORS["piccadilly"], label="Weekend share — Piccadilly line"),
        mpatches.Patch(color=LINE_COLORS["both"], label="Weekend share — Both lines (Holborn)"),
        mpatches.Patch(color="#e6e9ec", label="Weekday share (Mon–Fri)"),
    ]
    ax.legend(handles=legend_handles, loc="lower right", frameon=True, facecolor="white", edgecolor="#dddddd")

    fig.suptitle(
        "Annual Totals Mask Wide Commuter vs. Weekend Splits Among Busiest Stations",
        fontsize=13, fontweight="bold", x=0.06, ha="left", y=0.96,
    )
    ax.set_title(
        "Saturday + Sunday share of total weekly entries & exits across the 15 busiest unique stations (2025)",
        fontsize=9.5, color="#555555", loc="left", pad=12,
    )
    fig.text(0.06, 0.02, SOURCE_NOTE, fontsize=8, color="#666666")
    plt.tight_layout(rect=[0.04, 0.04, 0.98, 0.91])
    plt.savefig(FIG_DIR / "fig2_weekday_weekend.png", dpi=300)
    plt.close(fig)


def make_fig3(df: pd.DataFrame) -> None:
    """Figure 3: Median 2025 Footfall by Primary Fare Zone and Line."""
    tmp = df.copy()
    tmp["zone_primary"] = tmp["zone"].astype(str).str.extract(r"(\d)").fillna("?")
    zones = sorted([z for z in tmp["zone_primary"].unique() if z != "?"])

    x = np.arange(len(zones))
    width = 0.36

    fig, ax = plt.subplots(figsize=(10, 6.0), dpi=300)
    for i, (line, color) in enumerate([("central", LINE_COLORS["central"]), ("piccadilly", LINE_COLORS["piccadilly"])]):
        medians = [
            tmp[(tmp["line"] == line) & (tmp["zone_primary"] == z)]["annual_2025"].median() / 1e6
            for z in zones
        ]
        counts = [
            len(tmp[(tmp["line"] == line) & (tmp["zone_primary"] == z)])
            for z in zones
        ]
        offset = -width / 2 if i == 0 else width / 2
        bars = ax.bar(x + offset, medians, width, color=color, alpha=0.88, label=LINE_LABELS[line], zorder=3)
        for bar, cnt in zip(bars, counts):
            if np.isfinite(bar.get_height()) and cnt > 0:
                ax.text(
                    bar.get_x() + bar.get_width() / 2,
                    bar.get_height() + 0.4,
                    f"n={cnt}",
                    ha="center",
                    va="bottom",
                    fontsize=8,
                    color="#444444",
                )

    ax.set_xticks(x)
    ax.set_xticklabels([f"Zone {z}" for z in zones], fontsize=9.5, fontweight="bold")
    ax.set_ylabel("Median 2025 Annualised Entries & Exits (millions)", fontsize=10, fontweight="bold")
    ax.legend(frameon=True, facecolor="white", edgecolor="#dddddd")

    fig.suptitle(
        "Outer-Zone Stations Carry Smaller Volumes but Represent Key Local Access Points",
        fontsize=13, fontweight="bold", x=0.06, ha="left", y=0.96,
    )
    ax.set_title(
        "Median 2025 annualised footfall by primary fare zone (Central & Piccadilly lines; bar labels show station count)",
        fontsize=9.5, color="#555555", loc="left", pad=12,
    )
    fig.text(
        0.06, 0.015,
        SOURCE_NOTE + "\nMulti-zone stations assigned to their lowest numbered zone.",
        fontsize=8, color="#666666",
    )
    plt.tight_layout(rect=[0.04, 0.06, 0.98, 0.91])
    plt.savefig(FIG_DIR / "fig3_line_zone_profile.png", dpi=300)
    plt.close(fig)


def make_fig4(df: pd.DataFrame) -> None:
    """Figure 4: Candidate Trade-off Scorecard (Top 12 Unique Stations by Composite Rank)."""
    cand = df.drop_duplicates(subset=["station_name"]).copy()
    cand["r_vol"] = cand["annual_2025"].rank(pct=True)
    cand["r_rec"] = cand["pct_change_2019_2025"].rank(pct=True)
    cand["r_wkd"] = cand["weekend_share_2025"].rank(pct=True)
    cand["score"] = (cand["r_vol"] + cand["r_rec"] + cand["r_wkd"]) / 3.0

    top12 = cand.sort_values("score", ascending=False).head(12).copy()
    metrics = ["annual_2025", "pct_change_2019_2025", "weekend_share_2025"]
    norm = pd.DataFrame(index=top12.index)
    for m in metrics:
        norm[m] = (top12[m] - cand[m].min()) / (cand[m].max() - cand[m].min())

    fig, ax = plt.subplots(figsize=(10, 6.7), dpi=300)
    im = ax.imshow(norm.values, cmap="Blues", aspect="auto", vmin=0, vmax=1)

    ax.set_yticks(np.arange(len(top12)))
    ax.set_yticklabels(
        [f"{r['station_name']} ({r['line'][:4].title()})" for _, r in top12.iterrows()],
        fontsize=9,
    )
    ax.set_xticks([0, 1, 2])
    ax.set_xticklabels(
        ["2025 Footfall\n(millions)", "2019–2025 Change\n(%)", "Weekend Share\n(%)"],
        fontsize=9.5,
        fontweight="bold",
    )
    ax.grid(False)

    for i, (_, r) in enumerate(top12.iterrows()):
        vals = [
            f"{r['annual_2025']/1e6:.1f}M",
            f"{r['pct_change_2019_2025']:+.1f}%",
            f"{r['weekend_share_2025']:.1f}%",
        ]
        for j, txt in enumerate(vals):
            color = "white" if norm.iloc[i, j] > 0.55 else "#222222"
            ax.text(j, i, txt, ha="center", va="center", fontsize=8.8, fontweight="bold", color=color)

    cbar = fig.colorbar(im, ax=ax, shrink=0.65, pad=0.03)
    cbar.set_label("Relative position (0 = lowest, 1 = highest on both lines)", fontsize=8.5)

    fig.suptitle(
        "Multi-Criteria Scorecard Surfaces Balanced Candidates Beyond Raw Footfall Alone",
        fontsize=13, fontweight="bold", x=0.06, ha="left", y=0.96,
    )
    ax.set_title(
    "Top 12 unique stations by equal-weighted percentile:\n2025 footfall, 2019–2025 recovery, and weekend share",
    fontsize=9.5, color="#555555", loc="left", pad=12,
)
    fig.text(
        0.06, 0.015,
        SOURCE_NOTE + "\nNote: Verify current step-free access status before finalising feasibility recommendations.",
        fontsize=8, color="#666666",
    )
    plt.tight_layout(rect=[0.04, 0.06, 0.96, 0.91])
    plt.savefig(FIG_DIR / "fig4_candidate_scorecard.png", dpi=300)
    plt.close(fig)


def make_fig5(df: pd.DataFrame) -> None:
    """Figure 5: Map of Central & Piccadilly Lines Marking 3 Recommended Stations."""
    recommended = {
        "Leicester Square": "High footfall (26.3M), top weekend share (30.5%),\nWest End cultural hub.",
        "South Kensington": "27.8M footfall, strong museum/weekend demand (25.5%),\nresilient vs. 2019 (−15.8%).",
        "Holborn": "Central interchange between Central & Piccadilly lines;\nkey step-free study target.",
    }

    fig, ax = plt.subplots(figsize=(11.5, 7.2), dpi=300)

    # Plot station bubbles (no jagged branch-jumping lines)
    for line, color in [("central", LINE_COLORS["central"]), ("piccadilly", LINE_COLORS["piccadilly"])]:
        sub = df[df["line"] == line]
        sizes = np.clip((sub["annual_2025"] / 1e6) * 6, 18, 340)
        ax.scatter(
            sub["lon"], sub["lat"],
            s=sizes, c=color, alpha=0.55, edgecolors=color, linewidth=0.8,
            label=LINE_LABELS[line], zorder=3,
        )

    # Highlight the 3 recommended stations with well-separated callout boxes
    rec_df = df[df["station_name"].isin(recommended.keys())].drop_duplicates(subset=["station_name"])
    offsets = {
        "South Kensington": (-230, -35),
        "Leicester Square": (35, -75),
        "Holborn": (45, 55),
    }
    for _, r in rec_df.iterrows():
        name = r["station_name"]
        ax.scatter(
            r["lon"], r["lat"],
            s=210, c="#FFD300", edgecolors="#111111", linewidth=1.8, zorder=5,
        )
        dx, dy = offsets.get(name, (20, 20))
        ax.annotate(
            f"{name}\n{recommended[name]}",
            xy=(r["lon"], r["lat"]),
            xytext=(dx, dy),
            textcoords="offset points",
            fontsize=8,
            fontweight="bold",
            color="#111111",
            bbox=dict(boxstyle="round,pad=0.38", facecolor="#fffdf0", edgecolor="#333333", alpha=0.96),
            arrowprops=dict(arrowstyle="->", color="#222222", lw=1.2),
            zorder=6,
        )

    rec_handle = plt.Line2D(
        [0], [0], marker="o", color="w", label="Recommended feasibility study (n=3)",
        markerfacecolor="#FFD300", markeredgecolor="#111111", markersize=10,
    )
    handles, _ = ax.get_legend_handles_labels()
    handles.append(rec_handle)
    ax.legend(handles=handles, loc="upper left", frameon=True, facecolor="white", edgecolor="#dddddd", fontsize=9)

    ax.set_xlabel("Longitude (°E)", fontsize=9.5)
    ax.set_ylabel("Latitude (°N)", fontsize=9.5)
    ax.set_aspect(1.55)

    fig.suptitle(
        "Three Recommended Stations for Step-Free Access Feasibility Studies",
        fontsize=13.5, fontweight="bold", x=0.05, ha="left", y=0.96,
    )
    ax.set_title(
        "Central & Piccadilly line stations (circle area proportional to 2025 annualised entries & exits)",
        fontsize=9.5, color="#555555", loc="left", pad=12,
    )
    fig.text(0.05, 0.02, SOURCE_NOTE, fontsize=8, color="#666666")
    plt.tight_layout(rect=[0.03, 0.04, 0.98, 0.91])
    plt.savefig(FIG_DIR / "fig5_recommendation_map.png", dpi=300)
    plt.close(fig)


def main():
    df = pd.read_csv(DATA_PATH)
    make_fig1(df)
    make_fig2(df)
    make_fig3(df)
    make_fig4(df)
    make_fig5(df)
    print("Generated all 5 updated figures in figures/:")
    for p in sorted(FIG_DIR.glob("fig*.png")):
        print(f"  - {p}")


if __name__ == "__main__":
    main()