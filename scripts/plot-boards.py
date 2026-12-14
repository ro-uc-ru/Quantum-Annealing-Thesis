#!/usr/bin/env python3
"""Draw the ground-state boards of the 3x3 and 4x4 target Hamiltonians.

Usage: scripts/plot-boards.py <out.png>
A state index k is a board: cell (i, j) is bit N*N - 1 - (i*N + j) of k
(MSB-first, include/qa/core/grid.h). The ids are the states highlighted by
plot-probabilities.py.
"""
import sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle

GROUND = {3: [12, 33, 66, 96, 129, 132, 258, 264], 4: [10260, 16770]}
COLS = 8

out = sys.argv[1]
fig, axes = plt.subplots(len(GROUND), COLS, figsize=(12, 3.6), squeeze=False)
for row, (n, ids) in zip(axes, GROUND.items()):
    for ax in row:
        ax.set_axis_off()
    for ax, k in zip(row, ids):
        for i in range(n):
            for j in range(n):
                color = "#d9c3a0" if (i + j) % 2 else "#f4ead5"
                ax.add_patch(Rectangle((j, i), 1, 1, color=color))
                if k >> (n * n - 1 - (i * n + j)) & 1:
                    ax.add_patch(Circle((j + 0.5, i + 0.5), 0.32, color="tab:red"))
        ax.set_xlim(0, n)
        ax.set_ylim(n, 0)  # row 0 on top
        ax.set_aspect("equal")
        ax.set_title(f"{n}x{n}, k={k}", fontsize=10)
fig.tight_layout()
fig.savefig(out, dpi=150)
