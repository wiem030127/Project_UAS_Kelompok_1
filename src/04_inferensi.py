"""ANGGOTA 3 (Reski) - Inferential Statistical Analyst
H0: mu_zstd = mu_gzip   vs   H1: mu_zstd < mu_gzip  (satu arah, alpha = 0,05)
Uji asumsi -> pilih paired t-test atau Wilcoxon -> CI, effect size, dampak praktis.
"""
import numpy as np
import pandas as pd
from scipy import stats
from common import CLEAN_CSV, TABLES, ALPHA

df = pd.read_csv(CLEAN_CSV)
gz, zs, lz = df["Gzip_ms"], df["Zstandard_ms"], df["LZ4_ms"]
n = len(df)
out = []


def p(msg=""):
    print(msg)
    out.append(str(msg))


def cohen_dz(d):
    return d.mean() / d.std(ddof=1)


p("=== 1. UJI NORMALITAS (Shapiro-Wilk, alpha = 0,05) ===")
d = zs - gz  # selisih berpasangan per run
norm_rows = []
for nama, x in [("Gzip_ms", gz), ("Zstandard_ms", zs), ("LZ4_ms", lz),
                ("Selisih (Zstd - Gzip)", d)]:
    W, pv = stats.shapiro(x)
    norm_rows.append({"Data": nama, "W": W, "p-value": pv,
                      "Normal?": "Ya" if pv > ALPHA else "Tidak"})
    p(f"{nama:24s} W = {W:.4f}  p = {pv:.4f}  -> {'normal' if pv > ALPHA else 'TIDAK normal'}")
pd.DataFrame(norm_rows).round(4).to_csv(TABLES / "uji_normalitas.csv", index=False)

p("\n=== 2. UJI HOMOGENITAS VARIANS (Levene) ===")
Lstat, Lp = stats.levene(gz, zs, center="median")
p(f"Levene Gzip vs Zstd: stat = {Lstat:.4f}  p = {Lp:.4g}  -> "
  f"{'varians homogen' if Lp > ALPHA else 'varians TIDAK homogen'}")
p("(Untuk sampel berpasangan, Levene hanya informasi tambahan.)")

p("\n=== 3. PENGUJIAN HIPOTESIS (H1: Zstd lebih cepat dari Gzip, satu arah) ===")
selisih_normal = stats.shapiro(d)[1] > ALPHA
if selisih_normal:
    metode = "Paired t-test (satu arah, alternative='less')"
    t, pv = stats.ttest_rel(zs, gz, alternative="less")
    df_uji = n - 1
    stat_txt = f"t = {t:.4f}, df = {df_uji}"
    stat_val = t
    tcrit = stats.t.ppf(ALPHA, df_uji)
    p(f"Metode : {metode}")
    p(f"Statistik uji : {stat_txt}")
    p(f"Nilai kritis (alpha = {ALPHA}, satu arah) : {tcrit:.4f}")
else:
    metode = "Wilcoxon Signed-Rank (satu arah, alternative='less')"
    W, pv = stats.wilcoxon(zs, gz, alternative="less")
    stat_txt = f"W = {W:.4f}, n = {n}"
    stat_val = W
    p(f"Metode : {metode}")
    p(f"Statistik uji : {stat_txt}")
p(f"p-value : {pv:.4g}")
keputusan = "TOLAK H0" if pv < ALPHA else "GAGAL TOLAK H0"
p(f"Keputusan (alpha = {ALPHA}) : {keputusan}")

p("\n=== 4. CONFIDENCE INTERVAL & EFFECT SIZE ===")
se = d.std(ddof=1) / np.sqrt(n)
tc = stats.t.ppf(0.975, n - 1)
ci_lo, ci_hi = d.mean() - tc * se, d.mean() + tc * se
hemat = (gz.mean() - zs.mean()) / gz.mean() * 100
speedup = gz.mean() / zs.mean()
dz = cohen_dz(d)
p(f"Rata-rata selisih (Zstd - Gzip) : {d.mean():.2f} ms")
p(f"95% CI selisih : [{ci_lo:.2f}, {ci_hi:.2f}] ms")
p(f"Cohen's d (paired) : {dz:.2f}  ({'sangat besar' if abs(dz) >= 0.8 else 'kecil/sedang'})")
p(f"Penghematan waktu : {hemat:.2f}%")
p(f"Speedup : {speedup:.2f}x lebih cepat")

hasil = pd.DataFrame([{
    "Metode": metode, "Statistik uji": stat_txt, "p-value": pv,
    "Keputusan": keputusan, "Mean selisih (ms)": d.mean(),
    "CI95 bawah": ci_lo, "CI95 atas": ci_hi, "Cohen d": dz,
    "Hemat (%)": hemat, "Speedup (x)": speedup,
}]).round(6)
hasil.to_csv(TABLES / "hasil_uji_hipotesis.csv", index=False)

p("\n=== 5. TRADE-OFF vs LZ4 (uji tambahan, dua arah) ===")
rg, rz, rl = df["Rasio_Gzip"], df["Rasio_Zstandard"], df["Rasio_LZ4"]
trade = []
for nama, a, b in [("Waktu: LZ4 vs Zstd", lz, zs), ("Waktu: LZ4 vs Gzip", lz, gz),
                   ("Rasio: Zstd vs Gzip", rz, rg), ("Rasio: Zstd vs LZ4", rz, rl)]:
    t_, pv_ = stats.ttest_rel(a, b)
    dd = a - b
    trade.append({"Perbandingan": nama, "Mean A": a.mean(), "Mean B": b.mean(),
                  "t": t_, "p-value": pv_, "Cohen d": cohen_dz(dd)})
    p(f"{nama:22s} mean A = {a.mean():8.3f}  mean B = {b.mean():8.3f}  "
      f"t = {t_:9.2f}  p = {pv_:.3g}  d = {cohen_dz(dd):.2f}")
pd.DataFrame(trade).round(6).to_csv(TABLES / "tradeoff_lz4.csv", index=False)

(TABLES / "ringkasan_inferensi.txt").write_text("\n".join(out), encoding="utf-8")
