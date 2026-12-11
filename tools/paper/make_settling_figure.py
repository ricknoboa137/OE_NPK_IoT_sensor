"""Moisture and nitrogen output during the first 30 minutes after insertion, in the weak
and the good soil of the two-soil test (Figure of the settling after insertion).

    C:/Users/User/anaconda3/python.exe tools/paper/make_settling_figure.py <output.png>
"""
import sys, csv, pathlib
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

REPO = pathlib.Path(__file__).resolve().parent.parent.parent
TESTS = {"Weak soil (59888)": REPO / "tests/2026-10-25_weak_soil/readings.csv",
         "Good soil (59882)": REPO / "tests/2026-10-27_good_soil/readings.csv"}
MINUTES = 30
WINDOW = 10   # moisture moving average, in readings (5 s apart)

fig, ax = plt.subplots(2, 1, figsize=(6.5, 5.2), sharex=True)
for (label, path), color in zip(TESTS.items(), ("#c0504d", "#1f6f8b")):
    rows = list(csv.DictReader(open(path)))
    t = (np.array([int(r["timestamp"]) for r in rows]) - int(rows[0]["timestamp"])) / 60
    m = np.array([float(r["humidity"]) for r in rows])
    n = np.array([float(r["N"]) for r in rows])
    ma = np.convolve(m, np.ones(WINDOW) / WINDOW, mode="valid")
    sel = t <= MINUTES
    ax[0].plot(t[WINDOW - 1:][t[WINDOW - 1:] <= MINUTES], ma[t[WINDOW - 1:] <= MINUTES], color=color, label=label)
    ax[1].plot(t[sel], n[sel], color=color, label=label)
for a in ax:
    a.axvline(10, color="gray", ls=":", lw=1)
    a.grid(alpha=0.3)
ax[0].set_ylabel("Moisture average [%RH]")
ax[1].set_ylabel("Nitrogen output [mg/kg]")
ax[1].set_xlabel("Time since insertion [min]")
ax[0].legend(loc="lower right")
fig.tight_layout()
fig.savefig(sys.argv[1], dpi=200)
