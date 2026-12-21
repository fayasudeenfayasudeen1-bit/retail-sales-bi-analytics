"""Interactive dashboard for the Retail Sales Analytics portfolio project."""
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

from src.dashboard_utils import filter_by_date_range

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "reports" / "cleaned_sales.csv"
REQUIRED_COLUMNS = {
    "order_id", "order_date", "region", "category",
    "customer_segment", "quantity", "revenue", "profit", "product_id",
}

st.set_page_config(
    page_title="Retail Sales Intelligence",
    page_icon="📊",
    layout="wide",
)

st.title("Retail Sales Intelligence Dashboard")
st.caption(
    "An end-to-end analytics demonstration using Python, SQL and Streamlit. "
    "All transaction data is synthetic and for learning purposes."
)

if not DATA.exists():
    from src.generate_data import main as generate_data
    from src.analyze_sales import main as analyze_sales

    with st.spinner("Preparing the sample dataset for the first run..."):
        generate_data()
        analyze_sales()

try:
    df = pd.read_csv(DATA, parse_dates=["order_date"])
except (OSError, pd.errors.ParserError, ValueError) as error:
    st.error(f"Could not read the cleaned sales dataset: {error}")
    st.stop()

missing_columns = REQUIRED_COLUMNS - set(df.columns)
if missing_columns:
    st.error(f"Dataset is missing required columns: {', '.join(sorted(missing_columns))}")
    st.stop()

if df.empty:
    st.error("The cleaned dataset is empty. Regenerate the sample data and try again.")
    st.stop()

if df["order_date"].isna().all():
    st.error("The dataset contains no valid order dates.")
    st.stop()

st.sidebar.header("Dashboard filters")
min_date = df["order_date"].min().date()
max_date = df["order_date"].max().date()
date_range = st.sidebar.date_input(
    "Order date range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date,
)

regions = st.sidebar.multiselect(
    "Region",
    options=sorted(df["region"].dropna().unique()),
    default=sorted(df["region"].dropna().unique()),
)
categories = st.sidebar.multiselect(
    "Category",
    options=sorted(df["category"].dropna().unique()),
    default=sorted(df["category"].dropna().unique()),
)
segments = st.sidebar.multiselect(
    "Customer segment",
    options=sorted(df["customer_segment"].dropna().unique()),
    default=sorted(df["customer_segment"].dropna().unique()),
)

filtered = df[
    df["region"].isin(regions)
    & df["category"].isin(categories)
    & df["customer_segment"].isin(segments)
].copy()

try:
    filtered = filter_by_date_range(filtered, date_range)
except ValueError as error:
    st.error(f"Invalid date filter: {error}")
    st.stop()

if filtered.empty:
    st.warning("No transactions match the selected filters. Change a filter to continue.")
    st.stop()

total_revenue = filtered["revenue"].sum()
total_profit = filtered["profit"].sum()
order_count = filtered["order_id"].nunique()
profit_margin = (total_profit / total_revenue * 100) if total_revenue else 0
average_order_value = total_revenue / order_count if order_count else 0
units_sold = int(filtered["quantity"].sum())

k1, k2, k3, k4, k5 = st.columns(5)
k1.metric("Total revenue", f"{total_revenue:,.2f}")
k2.metric("Total profit", f"{total_profit:,.2f}")
k3.metric("Orders", f"{order_count:,}")
k4.metric("Profit margin", f"{profit_margin:.1f}%")
k5.metric("Average order value", f"{average_order_value:,.2f}")

st.divider()
st.subheader("Sales performance")

monthly = (
    filtered.assign(month=filtered["order_date"].dt.to_period("M").astype(str))
    .groupby("month", as_index=False)
    .agg(revenue=("revenue", "sum"), profit=("profit", "sum"))
)
category = (
    filtered.groupby("category", as_index=False)
    .agg(revenue=("revenue", "sum"), profit=("profit", "sum"))
    .sort_values("revenue", ascending=False)
)
region = (
    filtered.groupby("region", as_index=False)
    .agg(revenue=("revenue", "sum"), profit=("profit", "sum"))
    .sort_values("revenue", ascending=False)
)
segment = (
    filtered.groupby("customer_segment", as_index=False)
    .agg(revenue=("revenue", "sum"), orders=("order_id", "nunique"))
)

left, right = st.columns(2)
with left:
    st.plotly_chart(
        px.line(
            monthly,
            x="month",
            y=["revenue", "profit"],
            markers=True,
            title="Monthly revenue and profit",
            labels={"value": "Amount", "month": "Month", "variable": "Metric"},
        ),
        use_container_width=True,
    )
with right:
    st.plotly_chart(
        px.bar(
            category,
            x="category",
            y="revenue",
            color="profit",
            title="Revenue by product category",
            labels={"category": "Category", "revenue": "Revenue", "profit": "Profit"},
        ),
        use_container_width=True,
    )

left, right = st.columns(2)
with left:
    st.plotly_chart(
        px.bar(
            region,
            x="region",
            y=["revenue", "profit"],
            barmode="group",
            title="Regional performance",
            labels={"value": "Amount", "region": "Region", "variable": "Metric"},
        ),
        use_container_width=True,
    )
with right:
    st.plotly_chart(
        px.pie(
            segment,
            names="customer_segment",
            values="revenue",
            hole=0.45,
            title="Revenue contribution by customer segment",
        ),
        use_container_width=True,
    )

st.subheader("Top products")
top_products = (
    filtered.groupby("product_id", as_index=False)
    .agg(
        revenue=("revenue", "sum"),
        profit=("profit", "sum"),
        units_sold=("quantity", "sum"),
    )
    .sort_values("revenue", ascending=False)
    .head(10)
)
st.dataframe(top_products, use_container_width=True, hide_index=True)

st.subheader("Filtered transactions")
st.caption(f"{len(filtered):,} transaction rows · {units_sold:,} units sold")
st.dataframe(
    filtered.sort_values("order_date", ascending=False),
    use_container_width=True,
    hide_index=True,
)
st.download_button(
    "Download filtered transactions (CSV)",
    data=filtered.to_csv(index=False).encode("utf-8"),
    file_name="filtered_retail_sales.csv",
    mime="text/csv",
)

with st.expander("About this project and its data"):
    st.write(
        "This portfolio project generates a reproducible synthetic dataset. "
        "It demonstrates data preparation, KPI calculations, SQL analysis, "
        "interactive filtering and dashboard reporting. The figures are not "
        "records from a real retailer and should not be used for real business decisions."
    )
