"""
Test scenarios for health check

"""

from health import check_cpu

def test_cpu_ok():
    result = check_cpu(79)

    assert result == "OK"

def test_cpu_warning():
    result = check_cpu(80)

    assert result == "WARNING"

def test_cpu_critical():
    result = check_cpu(89)

    assert result == "WARNING"

def test_cpu_critical():
    result = check_cpu(90)

    assert result == "CRITICAL"



