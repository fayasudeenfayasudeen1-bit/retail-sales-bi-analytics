"""Generate a reproducible synthetic retail dataset for the portfolio project."""
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data" / "retail_sales.csv"

def main():
    rng = np.random.default_rng(42)
    n = 5000
    dates = pd.date_range("2023-01-01", "2025-12-31", freq="D")
    categories = ["Electronics", "Home", "Fashion", "Beauty", "Grocery"]
    regions = ["Dubai", "Abu Dhabi", "Sharjah", "Ajman", "Al Ain"]
    products = [f"SKU-{i:03d}" for i in range(1, 51)]
    df = pd.DataFrame({
        "order_id": [f"ORD-{i:06d}" for i in range(1, n + 1)],
        "order_date": rng.choice(dates, n),
        "region": rng.choice(regions, n),
        "category": rng.choice(categories, n),
        "product_id": rng.choice(products, n),
        "customer_segment": rng.choice(["Consumer", "Corporate", "Small Business"], n, p=[.65, .2, .15]),
        "quantity": rng.integers(1, 8, n),
        "unit_price": np.round(rng.uniform(15, 1200, n), 2),
        "discount_pct": np.round(rng.choice([0, .05, .10, .15, .20, .25], n, p=[.2,.2,.25,.2,.1,.05]), 2),
        "unit_cost": np.round(rng.uniform(8, 850, n), 2),
    })
    df["order_date"] = pd.to_datetime(df["order_date"])
    df["revenue"] = (df["quantity"] * df["unit_price"] * (1 - df["discount_pct"])).round(2)
    df["cost"] = (df["quantity"] * df["unit_cost"]).round(2)
    df["profit"] = (df["revenue"] - df["cost"]).round(2)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    df.sort_values("order_date").to_csv(OUT, index=False)
    print(f"Created {len(df):,} rows at {OUT}")

if __name__ == "__main__":
    main()
