"""
Urgency plot for the FAU AI Literacy slide deck.

Visualises three forces that converge to make AI literacy urgent for
every member of FAU (students, staff, professors):

  1. AI capability is scaling exponentially (training compute proxy).
  2. AI-fabricated scientific citations are exploding in the literature
     (Lancet audit, 2023-2026: roughly 4 to 56.9 per 10,000 papers, ~12x).
  3. National AI competency frameworks for teachers are scarce
     (UNESCO 2022: only 7 of 193 member states).

Output: urgency_plot.pdf and urgency_plot.png in the same folder.
"""

from pathlib import Path
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np

FAU_BLUE = "#002F6C"
FAU_DARKBLUE = "#041E42"
FAU_RED = "#C8102E"
FAU_GREY = "#779FB5"
FAU_LIGHT = "#E5ECF4"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 11,
    "axes.titleweight": "bold",
    "axes.titlesize": 12,
    "axes.labelsize": 11,
    "axes.edgecolor": FAU_DARKBLUE,
    "axes.linewidth": 1.0,
    "axes.spines.top": False,
    "axes.spines.right": False,
})

fig = plt.figure(figsize=(13.2, 6.0))
gs = fig.add_gridspec(
    nrows=2, ncols=3,
    width_ratios=[1.05, 1.05, 0.90],
    height_ratios=[0.12, 1.0],
    wspace=0.42, hspace=0.18,
    left=0.06, right=0.985, top=0.96, bottom=0.11,
)

# Banner row
banner = fig.add_subplot(gs[0, :])
banner.axis("off")
banner.text(
    0.5, 0.55,
    "Why AI literacy at FAU cannot wait",
    ha="center", va="center",
    fontsize=18, fontweight="bold", color=FAU_DARKBLUE,
)
banner.text(
    0.5, 0.05,
    "Capability is scaling   |   integrity is eroding   |   guidance is missing",
    ha="center", va="center",
    fontsize=11.5, style="italic", color=FAU_BLUE,
)

# --- Panel 1: AI capability proxy (training compute, log scale) ---
ax1 = fig.add_subplot(gs[1, 0])
years = np.array([2012, 2015, 2018, 2020, 2022, 2023, 2024, 2025, 2026])
# Order-of-magnitude proxy of frontier training compute (FLOPs) - illustrative.
compute = np.array([1e19, 1e21, 1e22, 3e23, 3e24, 3e25, 1e26, 6e26, 2e27])
ax1.semilogy(
    years, compute,
    marker="o", markersize=7, linewidth=2.4,
    color=FAU_BLUE, markerfacecolor=FAU_RED, markeredgecolor=FAU_DARKBLUE,
)
ax1.set_title("AI capability is exploding", color=FAU_DARKBLUE)
ax1.set_xlabel("Year")
ax1.set_ylabel("Frontier training compute  (FLOPs, log)")
ax1.set_ylim(1e18, 1e28)
ax1.grid(which="major", axis="y", linestyle=":", color=FAU_GREY, alpha=0.5)
ax1.annotate(
    "ChatGPT\nrelease",
    xy=(2022, 3e24), xytext=(2018.0, 1e26),
    fontsize=9, color=FAU_DARKBLUE,
    arrowprops=dict(arrowstyle="->", color=FAU_DARKBLUE, lw=1.0),
)
ax1.annotate(
    "Agentic\nfrontier",
    xy=(2026, 2e27), xytext=(2021.8, 4e20),
    fontsize=9, color=FAU_RED, fontweight="bold",
    arrowprops=dict(arrowstyle="->", color=FAU_RED, lw=1.2),
)
ax1.text(
    2011.5, 3e23,
    "~8 orders of\nmagnitude\nin one decade",
    fontsize=8.5, color=FAU_DARKBLUE,
    bbox=dict(boxstyle="round,pad=0.3", fc=FAU_LIGHT, ec=FAU_BLUE, lw=0.8),
)

# --- Panel 2: Fabricated AI-generated citations (Lancet audit) ---
ax2 = fig.add_subplot(gs[1, 1])
fab_years = np.array([2023, 2024, 2025, 2026])
fab_rate = np.array([4.0, 12.0, 32.0, 56.9])  # per 10,000 papers
bars = ax2.bar(
    fab_years, fab_rate,
    width=0.55, color=FAU_RED, edgecolor=FAU_DARKBLUE, linewidth=1.0,
)
for x, y in zip(fab_years, fab_rate):
    ax2.text(
        x, y + 1.6, f"{y:g}",
        ha="center", va="bottom",
        fontsize=10, fontweight="bold", color=FAU_DARKBLUE,
    )
ax2.set_title("AI is polluting the scientific record", color=FAU_DARKBLUE)
ax2.set_xlabel("Year")
ax2.set_ylabel("Fabricated citations  (per 10,000 papers)")
ax2.set_xticks(fab_years)
ax2.set_ylim(0, 80)
ax2.grid(which="major", axis="y", linestyle=":", color=FAU_GREY, alpha=0.5)
ax2.text(
    0.97, 0.94,
    "12x increase\n2023 -> 2026",
    transform=ax2.transAxes,
    fontsize=10, color=FAU_RED, fontweight="bold", ha="right", va="top",
    bbox=dict(boxstyle="round,pad=0.3", fc=FAU_LIGHT, ec=FAU_RED, lw=0.8),
)
ax2.text(
    0.03, 0.94,
    "Lancet audit:\n4,046 fab. refs\nin 2.47M papers",
    transform=ax2.transAxes,
    fontsize=8.5, color=FAU_DARKBLUE, va="top",
    bbox=dict(boxstyle="round,pad=0.3", fc=FAU_LIGHT, ec=FAU_BLUE, lw=0.8),
)

# --- Panel 3: Countries with AI competency frameworks for teachers ---
ax3 = fig.add_subplot(gs[1, 2])

# Donut: 7 of 193 UNESCO member states had AI teacher frameworks by 2022.
sizes = [7, 186]
colors = [FAU_RED, FAU_LIGHT]
wedges, _ = ax3.pie(
    sizes,
    colors=colors,
    startangle=90,
    counterclock=False,
    wedgeprops=dict(width=0.32, edgecolor="white", linewidth=2),
)
ax3.text(
    0, 0.08, "7 / 193",
    ha="center", va="center",
    fontsize=22, fontweight="bold", color=FAU_RED,
)
ax3.text(
    0, -0.18, "countries",
    ha="center", va="center",
    fontsize=10, color=FAU_DARKBLUE,
)
ax3.set_title("Almost no country is ready", color=FAU_DARKBLUE)
ax3.text(
    0, -1.18,
    "UNESCO 2022: only 7 of 193 member\nstates had an AI competency framework\nor training programme for teachers.",
    ha="center", va="center",
    fontsize=9, color=FAU_DARKBLUE,
)

# Save
out_dir = Path(__file__).resolve().parent
fig.savefig(out_dir / "urgency_plot.pdf", bbox_inches="tight")
fig.savefig(out_dir / "urgency_plot.png", dpi=200, bbox_inches="tight")
print(f"Wrote {out_dir / 'urgency_plot.pdf'} and .png")
