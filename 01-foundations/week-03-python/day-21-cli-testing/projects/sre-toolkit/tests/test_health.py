"""
Test the health.py
"""

import pytest 

from health import(
    check_resource, validate_percentage
)

def test_resource_ok():
    assert check_resource(50, "CPU") == "OK"

def test_resource_warning():
    assert check_resource(85, "CPU") == "WARNING"

def test_resource_critical():
    assert check_resource(90, "CPU") == "CRITICAL"

def test_warning_lower_boundary():
    assert check_resource(80, "CPU") == "WARNING"


def test_critical_lower_boundary():
    assert check_resource(90, "CPU") == "CRITICAL"


def test_value_above_100():

    with pytest.raises(ValueError):
        validate_percentage(
            101,
            "CPU"
        )


def test_negative_value():

    with pytest.raises(ValueError):
        validate_percentage(
            -1,
            "CPU"
        )

