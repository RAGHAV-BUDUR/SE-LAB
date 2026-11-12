from hypothesis import given, strategies as st
from unittest.mock import patch
import runpy
import sys
import os
from processor import sanitize_meter_id, parse_consumption_readings, format_billing_summary, main

# Strategies for combined valid and arbitrary inputs
valid_readings = st.lists(st.integers(min_value=-10000, max_value=10000), min_size=1, max_size=10).map(lambda l: ",".join(map(str, l)))
valid_records = st.tuples(
    st.text(alphabet=st.characters(blacklist_categories=('Cs',), blacklist_characters=':'), min_size=1, max_size=30).filter(lambda x: x.strip() != ""),
    st.integers(min_value=0, max_value=100000),
    st.text(alphabet=st.characters(blacklist_categories=('Cs',), blacklist_characters=':'), min_size=1, max_size=30).filter(lambda x: x.strip() != "")
).map(lambda t: f"{t[0]}:{t[1]}:{t[2]}")

@given(st.text() | st.none())
def test_sanitize_meter_id_no_crash(s):
    #To-Do:Using try and except complete this function.
    try:
        result = sanitize_meter_id(s)
        assert isinstance(result, str)
        assert not any(ch in result for ch in ['!', '@', '#', '$', '%'])
        assert result == result.upper()
    except (AttributeError, TypeError) as e:
        # Expected exception when s is None (None has no attribute strip)
        assert s is None or not isinstance(s, str)

@given(valid_readings | st.text() | st.none())
def test_parse_consumption_readings_safe(s):
    #To-Do:Using try and except complete this function.
    try:
        result = parse_consumption_readings(s)
        assert isinstance(result, list)
        assert all(isinstance(x, int) for x in result)
    except (ValueError, AttributeError, TypeError) as e:
        # Expected exception when s is None or tokens cannot be cast to int
        pass

@given(valid_records | st.text() | st.none())
def test_format_billing_summary_safe(s):
    #To-Do:Using try and except complete this function.
    try:
        result = format_billing_summary(s)
        assert isinstance(result, str)
        assert "Customer " in result
        assert " billed " in result
        assert " USD in " in result
    except (IndexError, ValueError, AttributeError, TypeError) as e:
        # Expected exception when delimiter missing or units not int or input is None
        pass

# Additional property-based invariant tests with valid inputs
@given(st.text(alphabet=st.characters(blacklist_categories=('Cs',), blacklist_characters='!@#$%')))
def test_sanitize_meter_id_clean_input(s):
    """When input has no special characters, sanitize should strip and uppercase it."""
    result = sanitize_meter_id(s)
    assert result == s.strip().upper()

@given(st.lists(st.integers(min_value=-1000000, max_value=1000000), min_size=1, max_size=50))
def test_parse_consumption_readings_roundtrip(integers):
    """Valid comma-separated integers should parse accurately to the original integers."""
    csv_str = ",".join(map(str, integers))
    result = parse_consumption_readings(csv_str)
    assert result == integers

@given(
    customer_name=st.text(min_size=1, max_size=30).filter(lambda x: ":" not in x and x.strip() != ""),
    units=st.integers(min_value=0, max_value=100000),
    zone=st.text(min_size=1, max_size=20).filter(lambda x: ":" not in x and x.strip() != "")
)
def test_format_billing_summary_valid_record(customer_name, units, zone):
    """Valid Name:Units:Zone record formats into expected billing summary."""
    record = f"{customer_name}:{units}:{zone}"
    result = format_billing_summary(record)
    expected = f"Customer {customer_name.strip()} billed {units * 2} USD in {zone.strip()}"
    assert result == expected

def test_main_cli_execution():
    """Verify main CLI pipeline executes correctly with interactive input prompts."""
    with patch("builtins.input", side_effect=["!@#MTR101$%", "10,25,30", "Alice:45:North"]), \
         patch("builtins.print") as mock_print:
        main()
        assert mock_print.call_count >= 6

def test_processor_main_module_execution():
    """Execute processor.py directly as __main__ to ensure full coverage."""
    processor_path = os.path.join(os.path.dirname(__file__), "processor.py")
    with patch("builtins.input", side_effect=["!@#MTR999$%", "5,15", "Bob:20:South"]), \
         patch("builtins.print"):
        runpy.run_path(processor_path, run_name="__main__")
