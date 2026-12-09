"""
Post 01 — Where will the next million cabin crew be needed?

Data: Boeing Pilot & Technician Outlook 2026 (2026–2045), regional table
from Boeing's press release of 17 July 2026. See data/README.md.

Run from the repo root:  python src/01_cabin_crew_demand.py
"""
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "boeing_pto_regional.csv"
OUT = ROOT / "charts"
OUT.mkdir(exist_ok=True)

# Palette (validated reference palette): one highlight + neutral
HIGHLIGHT = "#257de0"   # blue — region in focus
BASE = "#b6d5f8"        # light blue — other regions
TEXT = "#191919"
TEXT_2 = "#666666"
FOCUS_REGION = "Middle East"

# ---------- 1. Load & check ----------
df = pd.read_csv(DATA)
cols = ["new_pilots", "new_technicians", "new_cabin_crew", "total_new_personnel"]

for edition, grp in df.groupby("edition"):
    regions = grp[grp.region != "Global"]
    glob = grp[grp.region == "Global"].iloc[0]
    # regional rows must add up to the global row
    assert (regions[cols].sum() == glob[cols]).all(), f"Totals mismatch in {edition}"

pto = df[(df.edition == 2026)].set_index("region")
regions = pto.drop("Global").copy()

# ---------- 2. Metrics ----------
YEARS = 20
glob = pto.loc["Global"]
crew_per_year = glob.new_cabin_crew / YEARS
crew_per_day = glob.new_cabin_crew / (YEARS * 365)
crew_share = glob.new_cabin_crew / glob.total_new_personnel

regions["crew_per_pilot"] = regions.new_cabin_crew / regions.new_pilots
regions["crew_share_of_global"] = regions.new_cabin_crew / glob.new_cabin_crew

prev = df[df.edition == 2025].set_index("region")
change_vs_2025 = glob.new_cabin_crew - prev.loc["Global", "new_cabin_crew"]

print(f"New cabin crew needed 2026–2045: {glob.new_cabin_crew:,.0f}")
print(f"  ≈ {crew_per_year:,.0f} per year, ≈ {crew_per_day:,.0f} per day")
print(f"  Cabin crew share of all new personnel: {crew_share:.0%}")
print(f"  Change vs 2025 outlook: {change_vs_2025:+,.0f}")
print()
print(regions[["new_cabin_crew", "crew_share_of_global", "crew_per_pilot"]]
      .sort_values("new_cabin_crew", ascending=False)
      .round(2).to_string())

# ---------- 3. Chart (LinkedIn portrait 1080x1350) ----------
plot = regions.sort_values("new_cabin_crew")
colors = [HIGHLIGHT if r == FOCUS_REGION else BASE for r in plot.index]

plt.rcParams["font.family"] = "DejaVu Sans"
fig = plt.figure(figsize=(10.8, 13.5), dpi=100)
fig.patch.set_facecolor("white")
ax = fig.add_axes([0.25, 0.14, 0.66, 0.60])

bars = ax.barh(plot.index, plot.new_cabin_crew / 1000, color=colors,
               height=0.68, edgecolor="white", linewidth=2)

for bar, (region, row) in zip(bars, plot.iterrows()):
    ax.text(bar.get_width() + 3, bar.get_y() + bar.get_height() / 2,
            f"{row.new_cabin_crew/1000:,.0f}k",
            va="center", ha="left", fontsize=17, color=TEXT,
            fontweight="bold" if region == FOCUS_REGION else "normal")

ax.tick_params(axis="y", labelsize=17, colors=TEXT, length=0, pad=10)
ax.set_xticks([])
for s in ax.spines.values():
    s.set_visible(False)
ax.set_xlim(0, plot.new_cabin_crew.max() / 1000 * 1.15)

# Titles: the headline is the insight, not the axis name
fig.text(0.06, 0.935, "The world needs ~140 new cabin crew",
         fontsize=31, fontweight="bold", color=TEXT)
fig.text(0.06, 0.895, "every single day for the next 20 years",
         fontsize=31, fontweight="bold", color=TEXT)
fig.text(0.06, 0.845,
         f"1,023,000 new cabin crew by 2045: {crew_share:.0%} of all new aviation\n"
         "personnel, more than pilots (674k) or technicians (728k).",
         fontsize=17, color=TEXT_2, va="top", linespacing=1.4)
fig.text(0.06, 0.755, "New cabin crew needed by region, 2026–2045",
         fontsize=17, color=TEXT, fontweight="bold")

fig.text(0.06, 0.07,
         "Source: Boeing Pilot & Technician Outlook 2026 (press release, 17 Jul 2026).\n"
         "Per-day figure = 1,023,000 ÷ (20 × 365). Eurasia includes Europe and Russia/CIS.",
         fontsize=13, color=TEXT_2, linespacing=1.5)
fig.text(0.06, 0.035, "Yelizaveta  ·  ex-cabin crew → People Analytics (UCL)",
         fontsize=13, color=TEXT_2)

out = OUT / "01_cabin_crew_by_region.png"
fig.savefig(out, dpi=100, facecolor="white")
print(f"\nSaved {out.relative_to(ROOT)}")
