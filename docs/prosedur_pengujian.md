# Prosedur Pengujian
- Skenario: kompresi berkas log teks 50 MB dengan Gzip, Zstandard, dan LZ4
- Pengulangan: n = 30 per algoritma (Run 1-30); pasangan data per Run
- Metrik: waktu kompresi (ms) dan rasio kompresi (ukuran awal / ukuran hasil)
- Sumber data: Topik05_Kompresi_Data_Mahasiswa.xlsx (sheet Data_Mentah), data yang disediakan
- Pengolahan: 01 konversi ke CSV -> 02 bersihkan + deskriptif -> 03 visualisasi -> 04 uji hipotesis
