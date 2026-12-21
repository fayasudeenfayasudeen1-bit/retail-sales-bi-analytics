"""Reusable filtering helpers for the retail sales dashboard."""
from datetime import date
from typing import Optional, Sequence, Union

import pandas as pd


DateSelection = Optional[Union[date, Sequence[date]]]


def filter_by_date_range(
    frame: pd.DataFrame,
    selection: DateSelection,
    date_column: str = "order_date",
) -> pd.DataFrame:
    """Filter inclusively for a one-date or two-date Streamlit selection.

    Streamlit's date_input can return a date, a one-item tuple, or a two-item
    tuple depending on the user's interaction. Handle all three consistently.
    """
    if date_column not in frame.columns:
        raise ValueError(f"Missing date column: {date_column}")

    if selection is None or selection == ():
        return frame.copy()

    if isinstance(selection, (tuple, list)):
        if len(selection) == 0:
            return frame.copy()
        if len(selection) == 1:
            start = end = selection[0]
        elif len(selection) == 2:
            start, end = selection
        else:
            raise ValueError("Date selection must contain one or two dates.")
    else:
        start = end = selection

    if start is None or end is None:
        return frame.copy()
    if start > end:
        raise ValueError("Start date cannot be after end date.")

    dates = pd.to_datetime(frame[date_column], errors="coerce").dt.date
    return frame.loc[dates.between(start, end)].copy()
