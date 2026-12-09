"""Konfigurasi bersama untuk semua script (jalankan script dari folder Project UAS)."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
XLSX = ROOT / "data" / "raw" / "Topik05_Kompresi_Data_Mahasiswa.xlsx"
RAW_CSV = ROOT / "data" / "Topik05_raw.csv"
CLEAN_CSV = ROOT / "data" / "Topik05_clean.csv"
TABLES = ROOT / "output" / "tables"
FIGURES = ROOT / "output" / "figures"
DOCS = ROOT / "docs"

ALGO = ["Gzip", "Zstandard", "LZ4"]
TIME_COLS = [f"{a}_ms" for a in ALGO]
RATIO_COLS = [f"Rasio_{a}" for a in ALGO]
ALPHA = 0.05

for p in (TABLES, FIGURES, DOCS):
    p.mkdir(parents=True, exist_ok=True)
