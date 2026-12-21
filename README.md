# Retail Sales Analytics & Intelligence Dashboard

An end-to-end data analytics portfolio project demonstrating a reproducible workflow: synthetic data generation, data validation and cleaning, business KPI analysis, PostgreSQL queries, and interactive Streamlit and HTML dashboards.

> **Data transparency:** The Python generator creates a synthetic retail dataset of 5,000 orders across sample UAE regions from 2023–2025. It is not real company or customer data. Dashboard figures are calculated from this generated sample and are for demonstration only.

## Project highlights

- Reproducible dataset generation with NumPy and a fixed random seed.
- Data cleaning, validation, duplicate handling and summary report generation with Pandas.
- Interactive Streamlit dashboard with date, region, category and customer-segment filters.
- KPI cards for revenue, profit, order count, profit margin and average order value.
- Monthly, category, regional and customer-segment visualizations.
- Top-product analysis, transaction table and filtered CSV export.
- Standalone HTML dashboard prototype in `index.html`.
- PostgreSQL schema, indexes and business analysis queries.
- Automated regression tests and GitHub Actions CI.

## Preview

- [Open the standalone HTML dashboard](index.html)
- [View the Streamlit application source](app.py)
- [Download the Excel analytics workbook](Retail_Sales_Analytics_Workbook.xlsx)

The HTML dashboard is a static, browser-based portfolio demonstration. The Streamlit app is the Python application. Both use illustrative synthetic data and should not be interpreted as actual company performance.

## Technology stack

Python · Pandas · NumPy · PostgreSQL · SQL · Streamlit · Plotly · HTML/CSS/JavaScript · GitHub Actions

## Repository structure

```text
retail-sales-bi-analytics/
├── app.py
├── index.html
├── src/
│   ├── analyze_sales.py
│   ├── dashboard_utils.py
│   └── generate_data.py
├── sql/
│   ├── schema.sql
│   └── analysis_queries.sql
├── tests/
│   └── test_pipeline.py
├── .github/workflows/tests.yml
├── .streamlit/config.toml
├── requirements.txt
├── Retail_Sales_Analytics_Workbook.xlsx
└── README.md
```

The `data/` and `reports/` folders are generated locally by the pipeline and intentionally excluded from version control.

## Run locally

Python 3.10 or newer is recommended.

```bash
python -m venv .venv

# Windows PowerShell
.venv\Scripts\Activate.ps1

# macOS/Linux
source .venv/bin/activate

python -m pip install --upgrade pip
pip install -r requirements.txt

# Generate 5,000 reproducible synthetic orders
python src/generate_data.py

# Clean data and create summary reports
python src/analyze_sales.py

# Launch the interactive Python dashboard
streamlit run app.py
```

Streamlit normally opens at http://localhost:8501. The dashboard also generates the sample data and reports automatically if they are missing on first launch.

## Dashboard capabilities

1. Filter transactions by date range, region, category and customer segment.
2. Monitor total revenue, total profit, orders, profit margin and average order value.
3. Compare monthly revenue and profit.
4. Explore category and regional performance.
5. Compare customer-segment revenue contribution.
6. Review the top 10 products and inspect or download filtered transactions.

The date filter supports a complete range and a single-day selection. Empty filter results are explained in the app rather than displayed as misleading zero-value charts.

## SQL analysis

Create the PostgreSQL table using `sql/schema.sql`. Import `data/retail_sales.csv` into the table using your PostgreSQL client, then run the queries in `sql/analysis_queries.sql`.

The SQL examples demonstrate:
- Executive KPIs and profit margin.
- Monthly revenue and month-over-month growth with `LAG()`.
- Category profitability.
- Regional ranking with `RANK()`.
- Customer-segment revenue and average order value.

## Tests and quality checks

Run the regression tests from the repository root:

```bash
python -m unittest discover -s tests -v
```

The GitHub Actions workflow installs dependencies, checks Python syntax and runs unit tests on pushes to `main` and pull requests targeting `main`.

## Deploy the Streamlit dashboard

1. Open [Streamlit Community Cloud](https://share.streamlit.io/) and sign in with GitHub.
2. Select **Create app**.
3. Choose this repository and the `main` branch.
4. Set the main file path to `app.py`.
5. Deploy and wait for the build to finish.
6. Open the public app URL and test the filters, charts and CSV download.

**Deployment status:** No public Streamlit deployment URL is claimed here. Add one only after deployment and a successful live check.

## Limitations and responsible use

This is a portfolio demonstration built on synthetic data. It is not connected to a live retailer, and its generated figures must not be presented as real business results. The PostgreSQL scripts are provided as a SQL demonstration; the Streamlit dashboard currently reads generated CSV reports rather than a live database.

## License

MIT — see [LICENSE](LICENSE).
