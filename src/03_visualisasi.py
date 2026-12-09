"""ANGGOTA 2 (Fitri) - Visualisasi: boxplot, histogram, rata-rata + 95% CI, trade-off."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats
from common import CLEAN_CSV, FIGURES, ALGO, TIME_COLS, RATIO_COLS

df = pd.read_csv(CLEAN_CSV)
warna = ["#4C72B0", "#55A868", "#C44E52"]


def simpan(nama):
    plt.tight_layout()
    plt.savefig(FIGURES / nama, dpi=200)
    plt.close()
    print("Tersimpan:", FIGURES / nama)


# 1. Boxplot waktu (skala log karena selisih antar algoritma sangat besar)
fig, ax = plt.subplots(figsize=(7, 5))
bp = ax.boxplot([df[c] for c in TIME_COLS], patch_artist=True)
ax.set_xticklabels(ALGO)
for patch, w in zip(bp["boxes"], warna):
    patch.set_facecolor(w)
ax.set_yscale("log")
ax.set_ylabel("Waktu kompresi (ms, skala log)")
ax.set_title("Boxplot Waktu Kompresi (n = 30 per algoritma)")
simpan("boxplot_waktu.png")

# 2. Boxplot rasio
fig, ax = plt.subplots(figsize=(7, 5))
bp = ax.boxplot([df[c] for c in RATIO_COLS], patch_artist=True)
ax.set_xticklabels(ALGO)
for patch, w in zip(bp["boxes"], warna):
    patch.set_facecolor(w)
ax.set_ylabel("Rasio kompresi (ukuran awal / hasil)")
ax.set_title("Boxplot Rasio Kompresi")
simpan("boxplot_rasio.png")

# 3. Histogram waktu (satu panel per algoritma)
fig, axes = plt.subplots(1, 3, figsize=(13, 4))
for ax, c, a, w in zip(axes, TIME_COLS, ALGO, warna):
    ax.hist(df[c], bins=8, color=w, edgecolor="black")
    ax.set_title(a)
    ax.set_xlabel("Waktu kompresi (ms)")
    ax.set_ylabel("Frekuensi")
fig.suptitle("Histogram Waktu Kompresi")
simpan("histogram_waktu.png")

# 4. Rata-rata + error bar 95% CI (panel terpisah per algoritma agar skala terbaca)
fig, axes = plt.subplots(1, 3, figsize=(12, 4))
for ax, c, a, w in zip(axes, TIME_COLS, ALGO, warna):
    x = df[c]
    ci = stats.t.ppf(0.975, len(x) - 1) * x.std(ddof=1) / np.sqrt(len(x))
    ax.bar([a], [x.mean()], yerr=[ci], capsize=8, color=w, edgecolor="black")
    ax.set_ylabel("Rata-rata waktu (ms)")
    ax.set_title(f"{a}: {x.mean():.1f} ± {ci:.1f} ms")
fig.suptitle("Rata-rata Waktu Kompresi dengan 95% Confidence Interval")
simpan("ci_errorbar_waktu.png")

# 5. Trade-off kecepatan vs rasio
fig, ax = plt.subplots(figsize=(7, 5))
for a, tc, rc, w in zip(ALGO, TIME_COLS, RATIO_COLS, warna):
    ax.scatter(df[tc], df[rc], label=a, color=w, alpha=0.8)
ax.set_xscale("log")
ax.set_xlabel("Waktu kompresi (ms, skala log)")
ax.set_ylabel("Rasio kompresi")
ax.set_title("Trade-off Kecepatan vs Rasio Kompresi")
ax.legend()
simpan("tradeoff_waktu_rasio.png")
