"""Reproduce the source-level spatial and thaw-depth review map."""
import csv
import math
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

HERE = Path(__file__).resolve().parent
with (HERE / "review_plot_data.csv").open(encoding="utf-8", newline="") as f:
    rows = list(csv.DictReader(f))
lon = np.array([float(r["lon"]) for r in rows])
lat = np.array([float(r["lat"]) for r in rows])
depth = np.array([float(r["thaw_depth"]) for r in rows])
lat0, lon0 = 72.6695, -77.9981
x_m = (lon - lon0) * 111320 * math.cos(math.radians(lat0))
y_m = (lat - lat0) * 111320
fig, ax = plt.subplots(figsize=(8, 7), constrained_layout=True)
points = ax.scatter(x_m, y_m, c=depth, cmap="viridis", s=68, edgecolor="black", linewidth=.5)
ax.scatter([0], [0], marker="*", s=180, c="white", edgecolor="black",
           label="Tower (reported location)", zorder=4)
for r, x, y in zip(rows, x_m, y_m):
    ax.annotate(r["upstream_transect"], (x, y),
                xytext=(2, 2), textcoords="offset points", fontsize=6, alpha=.75)
cbar = fig.colorbar(points, ax=ax, shrink=.78)
cbar.set_label("Measured seasonal thaw depth (cm)")
ax.set_title("Pond Inlet 2025 thaw-depth survey\n36 numeric measurements; 4 obstruction NAs omitted")
ax.set_xlabel("Local eastward offset from reported tower coordinate (m)")
ax.set_ylabel("Local northward offset from reported tower coordinate (m)")
ax.set_aspect("equal")
ax.set_xlim(-120, 120)
ax.set_ylim(-120, 120)
ax.legend(loc="best", fontsize=8)
ax.grid(alpha=.25)
fig.savefig(HERE / "pond_inlet_2025_review.png", dpi=220)
