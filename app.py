"""Interactive dashboard for the Retail Sales Analytics project."""
from pathlib import Path
import pandas as pd
import plotly.express as px
import streamlit as st

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "reports" / "cleaned_sales.csv"
st.set_page_config(page_title="Retail Sales Intelligence", page_icon="📊", layout="wide")
st.title("Retail Sales Intelligence Dashboard")
st.caption("Explore revenue, profitability, product categories and regional performance.")

if not DATA.exists():
    # Streamlit Community Cloud starts from a clean checkout, so build demo data on first launch.
    from src.generate_data import main as generate_data
    from src.analyze_sales import main as analyze_sales
    with st.spinner("Preparing the sample retail dataset for the first run..."):
        generate_data()
        analyze_sales()

df = pd.read_csv(DATA, parse_dates=["order_date"])
regions = st.sidebar.multiselect("Region", sorted(df.region.unique()), default=sorted(df.region.unique()))
categories = st.sidebar.multiselect("Category", sorted(df.category.unique()), default=sorted(df.category.unique()))
filtered = df[df.region.isin(regions) & df.category.isin(categories)]
if filtered.empty:
    st.info("No records match these filters.")
    st.stop()

revenue, profit, orders, margin = st.columns(4)
revenue.metric("Total revenue", f"{filtered.revenue.sum():,.0f}")
profit.metric("Total profit", f"{filtered.profit.sum():,.0f}")
orders.metric("Orders", f"{filtered.order_id.nunique():,}")
margin.metric("Profit margin", f"{filtered.profit.sum()/max(filtered.revenue.sum(),1)*100:.1f}%")

left, right = st.columns(2)
monthly = filtered.assign(month=filtered.order_date.dt.to_period("M").astype(str)).groupby("month", as_index=False).agg(revenue=("revenue","sum"), profit=("profit","sum"))
left.plotly_chart(px.line(monthly, x="month", y=["revenue","profit"], title="Monthly revenue and profit"), use_container_width=True)
by_category = filtered.groupby("category", as_index=False).agg(revenue=("revenue","sum"), profit=("profit","sum"))
right.plotly_chart(px.bar(by_category, x="category", y="revenue", color="profit", title="Category performance"), use_container_width=True)
by_region = filtered.groupby("region", as_index=False).agg(revenue=("revenue","sum"), profit=("profit","sum"))
st.plotly_chart(px.bar(by_region, x="region", y=["revenue","profit"], barmode="group", title="Regional performance"), use_container_width=True)
st.subheader("Filtered transactions")
st.dataframe(filtered.sort_values("order_date", ascending=False), use_container_width=True, hide_index=True)
st.download_button("Download filtered data", filtered.to_csv(index=False), "filtered_retail_sales.csv", "text/csv")
