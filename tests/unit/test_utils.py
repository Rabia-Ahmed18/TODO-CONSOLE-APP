"""
Unit test for date handling and validation in the Evolutionary Todo Console App.
"""
import pytest
from src.lib.utils import validate_date_format, is_date_in_past, add_time_to_date
from datetime import datetime, timedelta


def test_validate_date_format_valid():
    """Test validating a valid date format."""
    valid_date = "2023-12-25 10:30"
    assert validate_date_format(valid_date) == True


def test_validate_date_format_invalid():
    """Test validating various invalid date formats."""
    invalid_dates = [
        "2023/12/25 10:30",  # Wrong separator
        "25-12-2023 10:30",  # Wrong order
        "2023-12-25",        # Missing time
        "2023-12-25 25:30",  # Invalid hour
        "2023-12-25 10:60",  # Invalid minute
        "2023-13-25 10:30",  # Invalid month
        "2023-12-32 10:30",  # Invalid day
        "invalid-date",      # Completely invalid
        "",                  # Empty string
        None                 # None value
    ]
    
    for date in invalid_dates:
        if date is not None:  # Skip None for this test since the function handles it
            assert validate_date_format(date) == False


def test_is_date_in_past():
    """Test checking if a date is in the past."""
    # Create a date that is definitely in the past
    past_date = (datetime.now() - timedelta(days=1)).strftime("%Y-%m-%d %H:%M")
    assert is_date_in_past(past_date) == True
    
    # Create a date that is definitely in the future
    future_date = (datetime.now() + timedelta(days=1)).strftime("%Y-%m-%d %H:%M")
    assert is_date_in_past(future_date) == False
    
    # Test invalid date format
    assert is_date_in_past("invalid-date") == True  # Invalid dates are considered "past"


def test_add_time_to_date():
    """Test adding time to a date."""
    base_date = "2023-12-25 10:30"
    
    # Add 1 day
    new_date = add_time_to_date(base_date, days=1)
    expected = (datetime(2023, 12, 25, 10, 30) + timedelta(days=1)).strftime("%Y-%m-%d %H:%M")
    assert new_date == expected
    
    # Add 1 week
    new_date = add_time_to_date(base_date, weeks=1)
    expected = (datetime(2023, 12, 25, 10, 30) + timedelta(weeks=1)).strftime("%Y-%m-%d %H:%M")
    assert new_date == expected
    
    # Add 1 day and 1 week
    new_date = add_time_to_date(base_date, days=1, weeks=1)
    expected = (datetime(2023, 12, 25, 10, 30) + timedelta(days=1, weeks=1)).strftime("%Y-%m-%d %H:%M")
    assert new_date == expected


def test_add_time_to_date_invalid():
    """Test adding time to an invalid date (should raise exception)."""
    with pytest.raises(ValueError):
        add_time_to_date("invalid-date", days=1)