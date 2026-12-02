"""Recreate the source-level map from the exact review plot rows."""
import csv
from pathlib import Path
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
with (HERE / "review_plot_data.csv").open(encoding="utf-8", newline="") as f:
    rows = list(csv.DictReader(f))
lon = [float(r["lon"]) for r in rows]
lat = [float(r["lat"]) for r in rows]
depth = [float(r["thaw_depth"]) for r in rows]
fig, ax = plt.subplots(figsize=(9, 7), constrained_layout=True)
pts = ax.scatter(lon, lat, c=depth, cmap="plasma", s=60, edgecolors="black", linewidth=.4)
fig.colorbar(pts, ax=ax, label="Reported thaw depth (cm)")
ax.set(title=f"Yamal Transect 2007–2008 positive thaw-depth summaries ({len(rows)} values)", xlabel="Longitude (°)", ylabel="Latitude (°)")
ax.grid(alpha=.25)
fig.savefig(HERE / "yamal_2007_2008_review.png", dpi=220)
