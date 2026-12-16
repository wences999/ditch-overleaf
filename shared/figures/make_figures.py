#!/usr/bin/env python3
"""Generate every figure of the paper into content/figures/out/ (not under version control)."""
import os
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
os.environ.setdefault("FIGURAS_DIR", str(HERE / "out"))
from estilo_figuras import myplot  # noqa: E402


@myplot(titulo=False, figsize=(6.4, 4.2), png=False)
def fig_example(ax):
    pd = np.geomspace(0.3, 10, 200)
    A, B, lg = 12.0, 180.0, np.log(1 + 1 / 0.1)
    ax.plot(pd, B * pd / np.log(A * pd / lg), label=r"Townsend law, $\gamma=0.1$")
    ax.set_xscale("log")
    ax.set_xlabel(r"$pd$ (Torr cm)")
    ax.set_ylabel(r"$V_b$ (V)")
    ax.legend(frameon=False)


if __name__ == "__main__":
    fig_example()
