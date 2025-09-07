"""Tests for the helper functions."""

import datetime
import pytest

from utils import calculate_fine, format_date, truncate, days_until_due


def test_no_fine_when_returned_early():
    assert calculate_fine("2025-09-20", "2025-09-18") == 0


def test_no_fine_when_returned_on_due_date():
    assert calculate_fine("2025-09-20", "2025-09-20") == 0


def test_fine_charged_per_day():
    assert calculate_fine("2025-09-20", "2025-09-25") == 10


def test_fine_is_capped():
    assert calculate_fine("2025-01-01", "2025-12-31") == 500


def test_fine_handles_missing_dates():
    assert calculate_fine(None, "2025-09-25") == 0
    assert calculate_fine("2025-09-20", None) == 0


def test_format_date():
    d = datetime.datetime(2025, 9, 20)
    assert format_date(d) == "20-09-2025"


def test_format_date_handles_none():
    assert format_date(None) == ""


def test_truncate_short_text_unchanged():
    assert truncate("Clean Code") == "Clean Code"


def test_truncate_long_text():
    long_title = "A" * 80
    result = truncate(long_title)
    assert len(result) == 60
    assert result.endswith("...")
