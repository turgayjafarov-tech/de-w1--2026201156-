import os
import time
import pandas as pd
import duckdb

CSV_FILE = "sales_2026201156.csv"
JSONL_FILE = "sales_2026201156.jsonl"
PARQUET_FILE = "sales_2026201156.parquet"

def get_size_mb(path):
    return os.path.getsize(path) / (1024 * 1024)

def benchmark():
    print("=== 1. Formatlara Çevirmə (CSV -> JSONL & Parquet) ===")
    t0 = time.perf_counter()
    df = pd.read_csv(CSV_FILE, low_memory=False)
    df["amount"] = pd.to_numeric(df["amount"], errors="coerce")
    csv_read_time = time.perf_counter() - t0

    t0 = time.perf_counter()
    df.to_json(JSONL_FILE, orient="records", lines=True, force_ascii=False)
    jsonl_write_time = time.perf_counter() - t0

    t0 = time.perf_counter()
    df.to_parquet(PARQUET_FILE, engine="pyarrow", index=False)
    parquet_write_time = time.perf_counter() - t0

    print(f"JSONL yazma vaxtı:   {jsonl_write_time:.2f} san")
    print(f"Parquet yazma vaxtı: {parquet_write_time:.2f} san\n")

    print("=== 2. Disk Ölçüsü Müqayisəsi ===")
    csv_mb = get_size_mb(CSV_FILE)
    jsonl_mb = get_size_mb(JSONL_FILE)
    parquet_mb = get_size_mb(PARQUET_FILE)
    print(f"CSV ölçüsü:     {csv_mb:.2f} MB")
    print(f"JSONL ölçüsü:   {jsonl_mb:.2f} MB")
    print(f"Parquet ölçüsü: {parquet_mb:.2f} MB (CSV-dən {csv_mb/parquet_mb:.1f}x kiçik)\n")

    print("=== 3. Tam Oxuma Sürəti (Pandas) ===")
    t0 = time.perf_counter()
    _ = pd.read_json(JSONL_FILE, lines=True)
    jsonl_read_time = time.perf_counter() - t0

    t0 = time.perf_counter()
    _ = pd.read_parquet(PARQUET_FILE)
    parquet_read_time = time.perf_counter() - t0

    print(f"CSV oxuma (Pandas):     {csv_read_time:.2f} san")
    print(f"JSONL oxuma (Pandas):   {jsonl_read_time:.2f} san")
    print(f"Parquet oxuma (Pandas): {parquet_read_time:.2f} san\n")

    print("=== 4. Analitik SQL Sorğu Sürəti (DuckDB: Kateqoriya üzrə cəm) ===")
    con = duckdb.connect()
    query_tpl = "SELECT category, COUNT(*) AS cnt, SUM(TRY_CAST(amount AS DOUBLE)) AS total FROM '{}' GROUP BY category"

    for name, fname in [("CSV", CSV_FILE), ("JSONL", JSONL_FILE), ("Parquet", PARQUET_FILE)]:
        t0 = time.perf_counter()
        _ = con.execute(query_tpl.format(fname)).fetchall()
        q_time = time.perf_counter() - t0
        print(f"DuckDB SQL ({name:7}): {q_time:.4f} san")

if __name__ == "__main__":
    benchmark()