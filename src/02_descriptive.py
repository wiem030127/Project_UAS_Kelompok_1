"""ANGGOTA 2 (Fitri) - Data Management & Descriptive Analyst
Pembersihan data + statistik deskriptif (mean, median, SD, varians, IQR, skewness,
outlier, 95% CI) untuk waktu (ms) dan rasio kompresi.
"""
import numpy as np
import pandas as pd
from scipy import stats
from common import RAW_CSV, CLEAN_CSV, TABLES, TIME_COLS, RATIO_COLS

df = pd.read_csv(RAW_CSV)

# ---- Pembersihan data ----
n_awal = len(df)
df = df.drop_duplicates().dropna().sort_values("Run").reset_index(drop=True)
print(f"Baris awal {n_awal}, setelah dibersihkan {len(df)}")
df.to_csv(CLEAN_CSV, index=False)


def deskriptif(kolom):
    baris = {}
    for c in kolom:
        x = df[c]
        n = len(x)
        q1, q3 = x.quantile(0.25), x.quantile(0.75)
        iqr = q3 - q1
        lo, hi = q1 - 1.5 * iqr, q3 + 1.5 * iqr
        se = x.std(ddof=1) / np.sqrt(n)
        tcrit = stats.t.ppf(0.975, n - 1)
        baris[c] = {
            "n": n,
            "Mean": x.mean(),
            "Median": x.median(),
            "SD": x.std(ddof=1),
            "Varians": x.var(ddof=1),
            "Min": x.min(),
            "Q1": q1,
            "Q3": q3,
            "Maks": x.max(),
            "IQR": iqr,
            "Skewness": stats.skew(x, bias=False),
            "CI95 Bawah": x.mean() - tcrit * se,
            "CI95 Atas": x.mean() + tcrit * se,
            "Jumlah Outlier": int(((x < lo) | (x > hi)).sum()),
        }
    return pd.DataFrame(baris).round(4)


waktu = deskriptif(TIME_COLS)
rasio = deskriptif(RATIO_COLS)
waktu.to_csv(TABLES / "deskriptif_waktu.csv")
rasio.to_csv(TABLES / "deskriptif_rasio.csv")

pd.set_option("display.width", 200)
print("\n=== WAKTU KOMPRESI (ms) ===\n", waktu)
print("\n=== RASIO KOMPRESI ===\n", rasio)
