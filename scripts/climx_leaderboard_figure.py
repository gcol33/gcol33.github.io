"""Thumbnail for the ClimX side-project page: final public leaderboard, score by rank.

Usage: python scripts/climx_leaderboard_figure.py <leaderboard.csv>
The CSV is Kaggle's leaderboard download (kaggle competitions leaderboard climx-main-track -d).
"""
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
from PIL import Image

OUT = Path(__file__).resolve().parent.parent / "assets" / "images" / "content"
TEAM = "gilles colling"

lb = pd.read_csv(sys.argv[1], encoding="utf-8-sig")
lb = lb[lb["Score"] > 0].sort_values("Rank")
ours = lb[lb["TeamName"] == TEAM].iloc[0]

fig, ax = plt.subplots(figsize=(12, 8), dpi=200)
ax.scatter(lb["Rank"], lb["Score"], s=28, color="#9a9a9a", linewidths=0)
ax.scatter([ours["Rank"]], [ours["Score"]], s=220, color="#b5651d", zorder=3, linewidths=0)
ax.set_xscale("log")
ax.set_xticks([1, 10, 100])
ax.set_xticklabels(["1", "10", "100"])
ax.set_xlabel("Rank", fontsize=22)
ax.set_ylabel("Score (region-wise nNSE)", fontsize=22)
ax.tick_params(labelsize=18)
for side in ("top", "right"):
    ax.spines[side].set_visible(False)
fig.tight_layout()

png = OUT / "climx-2026.png"
fig.savefig(png, dpi=200)
img = Image.open(png).convert("RGB").resize((2400, 1600), Image.LANCZOS)
img.save(OUT / "climx-2026.jpg", quality=90)
img.save(OUT / "climx-2026.webp", quality=90)
png.unlink()
print(f"{len(lb)} teams with a positive score; ours rank {ours['Rank']} score {ours['Score']}")
