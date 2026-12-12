import csv
import time
import tracemalloc
from collections import defaultdict

FILE_PATH = "sales_2026201156.csv"

def row_generator(filepath):
    """Faylı RAM-a tam yükləmədən sətir-sətir oxuyan generator."""
    with open(filepath, mode="r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            yield row

def analyze_with_generator(filepath):
    tracemalloc.start()
    start_time = time.perf_counter()

    total_rows = 0
    total_revenue = 0.0
    category_stats = defaultdict(lambda: {"count": 0, "revenue": 0.0})

    for row in row_generator(filepath):
        total_rows += 1
        # Sütun adlarına uyğun hesablama (amount / price / quantity)
        try:
            qty = float(row.get("quantity", 1))
            price = float(row.get("price", row.get("amount", 0)))
            rev = qty * price if "quantity" in row and "price" in row else price
        except ValueError:
            rev = 0.0

        total_revenue += rev
        cat = row.get("category", row.get("product", "Unknown"))
        category_stats[cat]["count"] += 1
        category_stats[cat]["revenue"] += rev

    elapsed = time.perf_counter() - start_time
    current_mem, peak_mem = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    print(f"--- Generator Emal Nəticəsi (ID: M2026201156) ---")
    print(f"Emal olunan sətir sayı: {total_rows:,}")
    print(f"Ümumi gəlir: {total_revenue:,.2f}")
    print(f"İcra müddəti: {elapsed:.2f} saniyə")
    print(f"Pik RAM istifadəsi (tracemalloc): {peak_mem / (1024 * 1024):.2f} MB")
    print("\nKateqoriya üzrə bölgü (ilk 5):")
    for k, v in list(category_stats.items())[:5]:
        print(f"  - {k}: {v['count']:,} əməliyyat | Gəlir: {v['revenue']:,.2f}")

if __name__ == "__main__":
    analyze_with_generator(FILE_PATH)