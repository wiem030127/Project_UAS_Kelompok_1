# TEMPLATE LAPORAN UAS (8-12 halaman, bahasa baku). Hapus petunjuk dalam kurung setelah diisi.

## 1. Halaman Judul dan Identitas Kelompok
Judul: Perbandingan Waktu dan Rasio Kompresi Gzip, Zstandard, dan LZ4 pada Berkas Log 50 MB (n = 30)
| Nama | NIM | Kelas | Peran |
|---|---|---|---|
| Taqwim Alamsyah | (isi) | (isi) | Anggota 1 - System & Benchmarking Engineer |
| Fitri | (isi) | (isi) | Anggota 2 - Data Management & Descriptive Analyst |
| Reski | (isi) | (isi) | Anggota 3 - Inferential Statistical Analyst |

## 2. Pendahuluan dan Perumusan Hipotesis  (bersama)
2.1 Latar belakang dan rumusan masalah (mengapa kecepatan kompresi penting: penyimpanan log, transfer jaringan, CPU)
2.2 Hipotesis:
- H0: mu_Zstd = mu_Gzip (tidak ada perbedaan rata-rata waktu kompresi)
- H1: mu_Zstd < mu_Gzip (satu arah; Zstandard lebih cepat)
2.3 alpha = 0,05 (ditetapkan sebelum analisis). Alasan uji satu arah: (isi, mengacu pada Topik 5 di panduan)

## 3. Metodologi Eksperimen  (Taqwim)
3.1 Spesifikasi lingkungan (salin dari docs/spesifikasi_lingkungan.md)
3.2 Sumber data: berkas Topik05_Kompresi_Data_Mahasiswa.xlsx, sheet Data_Mentah (data disediakan, bukan pengukuran sendiri)
3.3 Protokol: n = 30 pengulangan per algoritma, berkas log 50 MB, waktu dalam ms, rasio = ukuran awal / ukuran hasil
3.4 Kontrol validitas: (jelaskan sesuai keterangan sumber data; jangan mengklaim warm-up/seed bila tidak dilakukan sendiri)

## 4. EDA dan Uji Asumsi  (Fitri; uji asumsi bersama Reski)
4.1 Tabel statistik deskriptif (output/tables/deskriptif_waktu.csv dan deskriptif_rasio.csv)
4.2 Grafik: boxplot_waktu.png, boxplot_rasio.png, histogram_waktu.png, ci_errorbar_waktu.png
4.3 Uji normalitas (output/tables/uji_normalitas.csv) dan Levene

## 5. Pengujian Hipotesis  (Reski)
5.1 Alasan pemilihan uji (selisih per run normal -> paired t-test)
5.2 Hasil: t, df, nilai kritis, p-value (output/tables/hasil_uji_hipotesis.csv)
5.3 Keputusan: Tolak H0 / Gagal Tolak H0

## 6. Pembahasan dan Kesimpulan  (bersama)
6.1 Signifikansi statistik vs praktis (persentase hemat, speedup, Cohen's d, 95% CI selisih)
6.2 Trade-off vs LZ4 (output/tables/tradeoff_lz4.csv; grafik tradeoff_waktu_rasio.png)
6.3 Penyebab teknis (algoritma, level kompresi, overhead I/O) dan keterbatasan (satu jenis berkas, satu mesin, data sekunder)
6.4 Kesimpulan

## 7. Lampiran
- Tautan repositori (GitHub/Drive): (isi)
- Log kontribusi (docs/log_kontribusi.md)
