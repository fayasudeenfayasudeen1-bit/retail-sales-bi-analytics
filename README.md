# Retail Sales Performance Analysis & Business Intelligence Dashboard

![Python](https://img.shields.io/badge/Python-3.13%20%7C%20Pandas%20%7C%20SciPy-0F2942?style=for-the-badge&logo=python&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/SQL-PostgreSQL%20Star%20Schema-0D9488?style=for-the-badge&logo=postgresql&logoColor=white)
![Excel](https://img.shields.io/badge/Excel-SUMIFS%20%7C%20INDEX--MATCH%20%7C%20Charts-1D6F42?style=for-the-badge&logo=microsoftexcel&logoColor=white)
![Power BI](https://img.shields.io/badge/Power%20BI-DAX%20%7C%20Power%20Query%20%7C%20BI%20Theme-D97706?style=for-the-badge&logo=powerbi&logoColor=white)

An end-to-end **Data Analytics & Business Intelligence** portfolio project analyzing omnichannel UAE retail performance (**Al-Noor Retail Group UAE**, 2024–2026) across **Dubai, Abu Dhabi, Sharjah, Northern Emirates, and Al Ain**. Built with **Python, PostgreSQL, Excel, and Power BI** to transform dirty transactional records into executive KPIs, statistical root-cause insights, and an interactive BI dashboard.

---

## Executive Dashboard Showcase

### Full Executive BI Overview (`dashboard/index.html`)
Interactive BI dashboard featuring real-time slicers (**Date Range, UAE Region, Product Category, Customer Segment, Sales Channel**), executive KPI cards, monthly trend with 3-month moving average, regional margin analysis, and loss-making sub-category alerts.

![Executive BI Dashboard Overview](screenshots/dashboard_overview.png)

### Interactive Drill-Down Example: Dubai Region & Loss-Making SKU Audit
![Dubai Filtered Dashboard & Loss Makers](screenshots/dashboard_dubai_filtered.png)

---

## Key Business KPIs (2024–2026 Verified)

| KPI Metric | Value | Analytical Context |
| :--- | :---: | :--- |
| **Total Net Revenue** | **AED 42.91M** (`42,910,426 AED`) | Across 35 months (Jan 2024 – Nov 2026) |
| **Total Net Profit** | **AED 8.32M** (`8,320,716 AED`) | Net of COGS, fulfillment, and reverse logistics |
| **Profit Margin %** | **19.39%** | Expanded YoY: 18.62% (2024) → 19.33% (2025) → **20.12% (2026 YTD)** |
| **Total Orders** | **7,600 Orders** | 12,488 cleaned line items · 28,965 units · 1,629 customers |
| **Average Order Value (AOV)** | **AED 5,646** | Corporate/B2B AOV: AED 13,682 · Consumer AOV: AED 3,668 |
| **Loss-Making Sub-Categories** | **2 Sub-Categories (`-AED 779.8K`)** | *Large Appliances* (`-AED 635.1K`) & *Fast-Fashion Footwear* (`-AED 144.7K`) |

---

## Project Architecture & Tech Stack

```mermaid
flowchart LR
    A["Raw Dirty CSV<br/>(12,708 rows)"] --> B["Python ETL & Audit<br/>(src/data_cleaning.py)"]
    B --> C["Cleaned Dataset &<br/>Star Schema CSVs"]
    C --> D["PostgreSQL Warehouse<br/>(sql/01_schema_ddl.sql)"]
    D --> E["12 SQL Business Queries<br/>(CTEs, Window Functions)"]
    C --> F["Python EDA & SciPy<br/>(src/eda_analysis.py)"]
    C --> G["Excel BI Workbook<br/>(SUMIFS, VLOOKUP, Charts)"]
    C --> H["Power BI & Interactive BI<br/>(DAX, M, JSON Theme, HTML)"]
```

---

## 1. Data Cleaning & Quality Audit (`src/data_cleaning.py`)
The raw dataset (`data/raw/retail_sales_raw.csv`, **12,708 rows**) contained real-world transactional anomalies that were detected, logged in [`data_quality_report.json`](data/cleaned/data_quality_report.json), and systematically resolved:

| Anomaly Detected | Raw Count | Cleaning Resolution |
| :--- | :---: | :--- |
| Exact duplicate order lines | **220** | Deduplicated by `Order_Line_ID` (`keep="first"`) → **12,488** clean rows |
| Inconsistent `Region` / `Segment` / `Category` strings | **39 variants** | Mapped typos/casing (e.g., `"DXB - Dubai"`, `"N. Emirates"`, `"Shj"`) to canonical dimensions |
| Currency-formatted `Unit_Price` strings | **340** | Stripped `"AED"` prefixes & commas, cast cleanly to `float` |
| Mixed date formats (`DD/MM/YYYY`, `MM-DD-YYYY`) | **750** | Deterministic date parser standardized all dates to ISO `YYYY-MM-DD` |
| Erroneous negative quantities | **45** | Converted negative entry typos to positive `abs(Quantity)` |
| Discount nulls (`150`) & >50% promo errors (`30`) | **180** | Filled nulls with `0.0`; replaced >50% promo errors with `Sub_Category` median |
| Missing `Unit_Cost` (`260`) & `Shipping_Cost` (`380`) | **640** | Imputed via `SKU` median cost and `Region × Sub_Category` median freight |
| Inverted `Ship_Date < Order_Date` | **26** | Imputed median fulfillment lag per `Sales_Channel × Region` |

---

## 2. Exploratory Data Analysis & Statistical Findings (`src/eda_analysis.py`)

| Sub-Category Profitability & Loss Diagnosis | Monthly Revenue, Trend & Margin |
| :---: | :---: |
| ![Sub-Category Profitability](reports/figures/02_category_subcategory_profitability.png) | ![Monthly Trends](reports/figures/01_monthly_revenue_profit_trend.png) |

| UAE Regional Performance & Margin Heatmap | Discount Erosion & Product Return Rates |
| :---: | :---: |
| ![Regional Performance](reports/figures/03_regional_performance_heatmap.png) | ![Discount Impact & Returns](reports/figures/04_discount_impact_and_returns.png) |

| Customer Segments & RFM Tiers | Pareto 80/20 Concentration & Top/Bottom SKUs |
| :---: | :---: |
| ![Customer Segments & RFM](reports/figures/05_customer_segment_and_rfm.png) | ![Pareto 80/20](reports/figures/06_pareto_top_bottom_products.png) |

### Key Statistical Hypothesis Tests (`scipy.stats`)
- **Discount vs. Profit Margin Correlation:** Pearson **r = -0.7444** (*p* < 0.0001), proving aggressive discounting is the primary driver of margin destruction.
- **High (>20%) vs. Low (≤10%) Discount Impact:** Mean profit margin drops from **+30.40%** to **-22.11%** (Welch's *t* = -139.44, *p* < 0.0001).
- **Regional Profit Margin Variance:** Statistically significant differences across UAE Emirates (One-Way ANOVA *F* = 4.09, *p* = 0.0026; Kruskal-Wallis *H* = 27.17, *p* = 1.84e-5).
- **Return Rate Dependence by Sub-Category:** Chi-Square = **521.08** (*dof* = 14, *p* = 3.14e-102), driven by *Fast-Fashion Footwear* (**18.53%** return rate) and *Large Appliances* (**9.34%**).

---

## 3. SQL Data Warehouse & Business Queries (`sql/`)
- [`sql/01_schema_ddl.sql`](sql/01_schema_ddl.sql): PostgreSQL Star Schema (`dim_date`, `dim_customers`, `dim_products`, `dim_stores`, `fact_sales`) with foreign keys, check constraints, B-tree indexes, and `vw_retail_sales_enriched`.
- [`sql/02_business_analytics_queries.sql`](sql/02_business_analytics_queries.sql): 12 production PostgreSQL queries covering:
  - Executive KPI summary & YoY quarterly growth (`LAG()`)
  - Monthly revenue trajectory & 3-month rolling moving average (`AVG() OVER`)
  - Regional & store performance benchmarks (`RANK() OVER`, `PARTITION BY`)
  - Sub-category loss-making root-cause diagnostics
  - Pareto 80/20 cumulative SKU revenue share (`SUM() OVER` running total)
  - Customer RFM segmentation (`NTILE(4)`) & UAE seasonality (*Dubai Shopping Festival*, *Ramadan & Eid*, *Dubai Summer Surprises*)
- Verified programmatically via [`src/verify_sql.py`](src/verify_sql.py) with all 12 CSV outputs archived in [`reports/sql_outputs/`](reports/sql_outputs/).

---

## 4. Excel & Power BI Deliverables

### Excel Workbook (`excel/Retail_Sales_Analytics_Workbook.xlsx`)
Programmatically generated workbook featuring 5 live formula-linked worksheets:
1. `Executive_Summary`: Dynamic KPI cards, `SUMIF`/`COUNTIF` Regional & Sub-Category watchlists, and embedded Bar Charts.
2. `Pivot_Analysis`: Multi-dimensional `SUMIFS` cross-tabulations (*Category × Region*, *Segment × Channel*, *Monthly Trend*) with an embedded Line Chart.
3. `Product_Lookup_Model`: Interactive SKU lookup calculator demonstrating `INDEX/MATCH`, `VLOOKUP`, and `SUMIF` margin calculations across all 45 SKUs.
4. `Cleaned_Sales_Data`: Full 12,488 cleaned records formatted as a structured Excel Table (`tbl_RetailSales`).
5. `Data_Cleaning_Audit`: Complete before/after transformation log.

### Power BI Assets (`powerbi/` & `dashboard/`)
- [`powerbi/dax_measures.dax`](powerbi/dax_measures.dax): 20+ DAX measures (`Total Net Revenue`, `Profit Margin %`, `Revenue MoM`, `Revenue YoY %`, `Revenue 3M Moving Avg`, `Pareto Cumulative Revenue %`, `Dynamic Filter Subtitle`).
- [`powerbi/power_query_m_scripts.pq`](powerbi/power_query_m_scripts.pq): Power Query M cleaning steps.
- [`powerbi/theme_emirates_executive.json`](powerbi/theme_emirates_executive.json): Custom Power BI JSON theme.
- [`powerbi/PowerBI_Implementation_Guide.md`](powerbi/PowerBI_Implementation_Guide.md): Star Schema & report layout blueprint.
- [`dashboard/index.html`](dashboard/index.html): Self-contained interactive HTML/SVG BI dashboard (open directly in any browser with zero dependencies!).

---

## 5. Strategic Business Recommendations (Summary)
Full report available in [`reports/Executive_Business_Insights_Report.md`](reports/Executive_Business_Insights_Report.md):
1. **Enforce a 15% Discount Ceiling** on *Large Appliances* and *Fast-Fashion Footwear*, replacing >20% clearance promos with value-added bundles → **Recover AED 450K–650K/year**.
2. **Introduce Bulky Freight / Installation Tiers** on *Large Appliances* (currently AED 334 avg shipping) & renegotiate Northern Emirates courier SLAs → **Save ~AED 200K/year**.
3. **Fix Footwear Fit & Rationalize Bottom 3 SKUs** to cut the 18.53% return rate in half → **Save ~AED 110K/year**.
4. **Launch At-Risk High Value Win-Back Campaigns** targeting the **130 At-Risk Customers** (AED 5.12M historical spend) ahead of *Ramadan/Eid* and *Dubai Shopping Festival*.

---

## Repository Structure

```text
retail-sales-bi-analytics/
├── data/
│   ├── raw/retail_sales_raw.csv                 # Dirty raw dataset (12,708 rows)
│   └── cleaned/
│       ├── retail_sales_cleaned.csv             # Master cleaned dataset (12,488 rows)
│       ├── data_quality_report.json             # Automated before/after audit log
│       └── star_schema/                         # dim_date, dim_customers, dim_products, dim_stores, fact_sales
├── src/
│   ├── generate_raw_data.py                     # Synthetic UAE retail data generator
│   ├── data_cleaning.py                         # Cleaning, imputation, feature engineering & star export
│   ├── eda_analysis.py                          # Statistical tests, RFM, Pareto & 6 charts
│   ├── verify_sql.py                            # Automated SQL verification runner
│   ├── build_excel_workbook.py                  # Excel workbook builder (openpyxl)
│   └── build_dashboard.py                       # Interactive BI dashboard generator
├── sql/
│   ├── 01_schema_ddl.sql                        # PostgreSQL Star Schema DDL & view
│   └── 02_business_analytics_queries.sql        # 12 analytical PostgreSQL queries
├── excel/
│   └── Retail_Sales_Analytics_Workbook.xlsx     # Multi-tab Excel BI workbook
├── powerbi/
│   ├── dax_measures.dax                         # Production DAX measures library
│   ├── power_query_m_scripts.pq                 # Power Query M transformations
│   ├── theme_emirates_executive.json            # Custom Power BI JSON theme
│   └── PowerBI_Implementation_Guide.md          # Data model & visual blueprint
├── dashboard/
│   └── index.html                               # Interactive standalone BI dashboard
├── notebooks/
│   └── 01_retail_eda_and_statistics.ipynb       # Jupyter EDA & statistical testing notebook
├── reports/
│   ├── Executive_Business_Insights_Report.md    # Management findings & recommendations
│   ├── eda_statistical_summary.json             # Structured EDA & SciPy results
│   ├── figures/                                 # 6 high-DPI Matplotlib/Seaborn figures
│   └── sql_outputs/                             # Verified CSV results for all 12 SQL queries
├── screenshots/
│   ├── dashboard_overview.png                   # Full BI dashboard screenshot
│   └── dashboard_dubai_filtered.png             # Dubai filtered & loss-makers screenshot
├── requirements.txt
├── LICENSE
└── README.md
```

---

## Quick Start / Reproduce End-to-End

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Run data cleaning & Star Schema export
python src/data_cleaning.py

# 3. Run EDA, statistical hypothesis tests & generate charts
python src/eda_analysis.py

# 4. Execute & verify all 12 SQL queries
python src/verify_sql.py

# 5. Rebuild Excel BI Workbook & Interactive HTML Dashboard
python src/build_excel_workbook.py
python src/build_dashboard.py
```
Then open `dashboard/index.html` in any web browser or `excel/Retail_Sales_Analytics_Workbook.xlsx` in Microsoft Excel.
