"""Regression tests for the retail analytics data pipeline and filters."""
import tempfile
import unittest
from datetime import date
from pathlib import Path
from unittest.mock import patch

import pandas as pd

from src import analyze_sales, generate_data
from src.dashboard_utils import filter_by_date_range


class RetailPipelineTests(unittest.TestCase):
    def test_generator_creates_reproducible_sized_dataset(self):
        with tempfile.TemporaryDirectory() as tmp:
            output = Path(tmp) / "retail_sales.csv"
            with patch.object(generate_data, "OUT", output):
                generate_data.main()
            first = pd.read_csv(output)
            self.assertEqual(len(first), 5000)
            self.assertTrue(
                {"order_id", "order_date", "revenue", "cost", "profit"}.issubset(first.columns)
            )
            self.assertEqual(first.order_id.nunique(), 5000)
            self.assertTrue(first.discount_pct.between(0, 1).all())
            self.assertTrue((first.quantity > 0).all())
            self.assertTrue(
                (first.profit - (first.revenue - first.cost)).abs().max() < 0.011
            )
            with patch.object(generate_data, "OUT", output):
                generate_data.main()
            second = pd.read_csv(output)
            pd.testing.assert_frame_equal(first, second)

    def test_analysis_writes_clean_data_and_summaries(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source = root / "input.csv"
            reports = root / "reports"
            sample = pd.DataFrame({
                "order_id": ["A", "B", "B", "C"],
                "order_date": ["2025-01-01", "2025-01-02", "2025-01-02", "bad-date"],
                "region": ["Dubai", "Abu Dhabi", "Abu Dhabi", "Dubai"],
                "category": ["Home", "Tech", "Tech", "Home"],
                "quantity": [2, 1, 1, 1],
                "revenue": [100.0, 50.0, 50.0, 25.0],
                "cost": [60.0, 30.0, 30.0, 10.0],
                "profit": [40.0, 20.0, 20.0, 15.0],
            })
            sample.to_csv(source, index=False)
            with patch.object(analyze_sales, "SOURCE", source), patch.object(
                analyze_sales, "OUT", reports
            ):
                analyze_sales.main()
            cleaned = pd.read_csv(reports / "cleaned_sales.csv")
            self.assertEqual(len(cleaned), 2)
            self.assertTrue((reports / "monthly_summary.csv").exists())
            self.assertTrue((reports / "category_summary.csv").exists())
            self.assertTrue((reports / "region_summary.csv").exists())
            self.assertAlmostEqual(cleaned.profit.sum(), 60.0)

    def test_analysis_rejects_missing_required_columns(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source = root / "input.csv"
            pd.DataFrame({"order_id": ["A"], "revenue": [10]}).to_csv(source, index=False)
            with patch.object(analyze_sales, "SOURCE", source), patch.object(
                analyze_sales, "OUT", root / "reports"
            ):
                with self.assertRaisesRegex(ValueError, "Missing required columns"):
                    analyze_sales.main()

    def test_date_filter_accepts_two_dates_inclusively(self):
        frame = pd.DataFrame({
            "order_date": pd.to_datetime(["2025-01-01", "2025-01-02", "2025-01-03"]),
            "value": [1, 2, 3],
        })
        result = filter_by_date_range(frame, (date(2025, 1, 2), date(2025, 1, 3)))
        self.assertEqual(result["value"].tolist(), [2, 3])

    def test_date_filter_accepts_single_date_and_one_item_selection(self):
        frame = pd.DataFrame({
            "order_date": pd.to_datetime(["2025-01-01", "2025-01-02"]),
            "value": [1, 2],
        })
        for selection in (date(2025, 1, 2), (date(2025, 1, 2),)):
            result = filter_by_date_range(frame, selection)
            self.assertEqual(result["value"].tolist(), [2])

    def test_date_filter_rejects_reversed_dates(self):
        frame = pd.DataFrame({"order_date": pd.to_datetime(["2025-01-01"])})
        with self.assertRaisesRegex(ValueError, "Start date"):
            filter_by_date_range(frame, (date(2025, 1, 2), date(2025, 1, 1)))


if __name__ == "__main__":
    unittest.main()
