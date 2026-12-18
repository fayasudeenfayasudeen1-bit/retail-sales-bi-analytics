# Retail Sales Analytics & Intelligence Dashboard

A reproducible portfolio project demonstrating a complete analytics workflow: synthetic data generation, data validation and cleaning, KPI reporting, SQL analysis, and an interactive Streamlit dashboard.

> **Data note:** The included Python generator creates a synthetic retail dataset for demonstration. It is not real company or customer data. Metrics shown by the app are calculated from the generated dataset; no fabricated business results are presented as real-world findings.

## Features

- Generate 5,000 reproducible sample retail orders (seeded random generator).
- Clean and validate records, parse dates, remove duplicates and invalid rows.
- Create monthly, category and regional summary CSV reports.
- Explore revenue, profit, order counts and profit margin interactively.
- Filter by region and product category; inspect and download filtered transactions.
- SQL examples for executive KPIs, monthly growth, category profitability, regional ranking and customer segments.

## Technology

Python • Pandas • NumPy • PostgreSQL SQL • Streamlit • Plotly

## Repository structure

```text
retail-sales-bi-analytics/
├── app.py                         # Streamlit dashboard
├── src/
│   ├── generate_data.py            # Reproducible sample data generator
│   └── analyze_sales.py            # Validation, cleaning and summaries
├── sql/
│   ├── schema.sql                  # PostgreSQL table and indexes
│   └── analysis_queries.sql        # Business analysis queries
├── data/                           # Generated CSV (created locally)
├── reports/                        # Cleaned data and summary CSVs (created locally)
├── tests/
│   └── test_pipeline.py             # Data pipeline regression tests
├── .github/workflows/tests.yml     # Continuous integration
├── .streamlit/config.toml           # Dashboard configuration
├── requirements.txt
├── Retail_Sales_Analytics_Workbook.xlsx
└── index.html                      # Existing static dashboard artifact
```

## Run locally

Python 3.10+ is recommended.

```bash
# 1. Create and activate a virtual environment (optional but recommended)
python -m venv .venv

# Windows PowerShell
.venv\Scripts\Activate.ps1

# macOS/Linux
source .venv/bin/activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Generate the sample dataset
python src/generate_data.py

# 4. Clean data and create analysis reports
python src/analyze_sales.py

# 5. Launch the dashboard
streamlit run app.py
```

Streamlit will print a local URL (normally http://localhost:8501).

## Automated tests

Run the test suite from the repository root:

```bash
python -m unittest discover -s tests -v
```

GitHub Actions runs these tests automatically on every push and pull request.

## Deploy the dashboard (Streamlit Community Cloud)

1. Open [Streamlit Community Cloud](https://share.streamlit.io/) and sign in with GitHub.
2. Choose **Create app**, select this repository and the `main` branch.
3. Set the main file path to `app.py`.
4. Deploy. On its first run, the app generates the synthetic dataset and reports automatically.
5. When deployment succeeds, add the public app URL to your resume and LinkedIn.

The dashboard is not publicly live until you complete these steps and Streamlit finishes building it. Never publish secrets or private data in this repository.

## SQL usage

Create the table in PostgreSQL using `sql/schema.sql`. Load the generated `data/retail_sales.csv` into that table using your preferred PostgreSQL client or import tool, then run queries from `sql/analysis_queries.sql`.

## Key outputs

After running the pipeline:

- `data/retail_sales.csv` — generated raw demonstration data.
- `reports/cleaned_sales.csv` — validated transaction-level data.
- `reports/monthly_summary.csv` — monthly revenue, profit and order totals.
- `reports/category_summary.csv` — category performance.
- `reports/region_summary.csv` — regional performance.

Generated data and reports are intentionally not committed; rerun the scripts to reproduce them.

## Limitations and next improvements

This is a portfolio demonstration using synthetic data. It does not connect to a live retailer, and its random sample should not be used for business decisions. Useful future extensions include a PostgreSQL ingestion script, forecasting evaluated on a time-based holdout set, and screenshots from a successfully deployed dashboard.

## License

MIT — see [LICENSE](LICENSE).
