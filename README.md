# Data Engineering — Həftə 1 Tapşırığı (ID: M2026201156)

**Tələbə:** Turqay Cəfərov (`turgayjafarov-tech`)  
**Tələbə ID:** `2026201156`  
**Mühit:** Windows PowerShell, Python 3.15.2 (`venv`), Pandas, PyArrow, DuckDB  

---

## 1. Layihə Strukturu və Mühitin Hazırlanması
Böyük həcmli data fayllarının (`.csv`, `.jsonl`, `.parquet`) GitHub repozitoriyasına düşməməsi üçün `.gitignore` konfiqurasiya edilmiş, təcrid olunmuş Python virtual mühiti (`venv`) yaradılmış və tələb olunan kitabxanalar (`requirements.txt`) quraşdırılmışdır.

```text
Task1/
├── src/
│   ├── gen_w1.py               # Sintetik satış datası generatoru
│   ├── process_generator.py    # RAM-a qənaət edən generator (yield) emalı
│   └── compare_formats.py      # CSV, JSONL və Parquet müqayisə skripti
├── screenshots/                # Mərhələlərin təsdiq ekran görüntüləri
├── .gitignore                  # Böyük faylları və venv-i bloklayan qayda
├── requirements.txt            # Layihə asılılıqları
└── README.md                   # Yekun texniki hesabat