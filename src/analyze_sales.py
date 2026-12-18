"""Clean and summarize retail sales data; writes auditable CSV outputs."""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "data" / "retail_sales.csv"
OUT = ROOT / "reports"
REQUIRED = {"order_id", "order_date", "region", "category", "quantity", "revenue", "cost", "profit"}

def main():
    if not SOURCE.exists():
        raise FileNotFoundError("Run: python src/generate_data.py")
    df = pd.read_csv(SOURCE)
    missing = REQUIRED - set(df.columns)
    if missing:
        raise ValueError(f"Missing required columns: {sorted(missing)}")
    df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
    df = df.dropna(subset=["order_id", "order_date", "region", "category"])
    df = df.drop_duplicates(subset=["order_id"])
    for col in ["quantity", "revenue", "cost", "profit"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    df = df.dropna(subset=["quantity", "revenue", "cost", "profit"])
    df = df[(df["quantity"] > 0) & (df["revenue"] >= 0) & (df["cost"] >= 0)]
    df["profit_margin_pct"] = (df["profit"] / df["revenue"].replace(0, pd.NA) * 100).round(2)
    df["month"] = df["order_date"].dt.to_period("M").astype(str)
    OUT.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUT / "cleaned_sales.csv", index=False)
    monthly = df.groupby("month", as_index=False).agg(revenue=("revenue","sum"), profit=("profit","sum"), orders=("order_id","nunique"))
    monthly.to_csv(OUT / "monthly_summary.csv", index=False)
    category = df.groupby("category", as_index=False).agg(revenue=("revenue","sum"), profit=("profit","sum"), units=("quantity","sum"))
    category.to_csv(OUT / "category_summary.csv", index=False)
    region = df.groupby("region", as_index=False).agg(revenue=("revenue","sum"), profit=("profit","sum"), orders=("order_id","nunique"))
    region.to_csv(OUT / "region_summary.csv", index=False)
    print(f"Clean rows: {len(df):,}")
    print(f"Revenue: {df.revenue.sum():,.2f} | Profit: {df.profit.sum():,.2f}")
    print("Saved cleaned data and 3 summary reports in reports/")

if __name__ == "__main__":
    main()
