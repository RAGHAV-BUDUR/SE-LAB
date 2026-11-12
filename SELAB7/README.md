# Lab 7: Property-Based Fuzz Testing with Hypothesis

**Student Name:** Raghav Budur  
**SRN:** PES1UG23AM225  
**Course:** Software Engineering Lab (SE Lab)  
**Assigned Module:** `L6_L7_01_water_utility_billing` — Input Processing & Parsing  
**Upstream Repository:** [SETAPESU26/L6_L7_01_water_utility_billing](https://github.com/SETAPESU26/L6_L7_01_water_utility_billing/tree/main/Lab%207)  

---

## 1. Overview & Objectives

Property-based testing and fuzz testing with **Hypothesis** systematically explores the input space of functions with pseudo-randomly generated inputs to detect edge-case failures, unhandled exceptions, malformed delimiter crashes, and null input vulnerabilities.

In this laboratory exercise:
1. **Module Under Test (`processor.py`):** The input processing and parsing pipeline of the water utility billing system containing three core routines:
   - `sanitize_meter_id(meter_id)`
   - `parse_consumption_readings(readings_csv)`
   - `format_billing_summary(account_record)`
2. **Fuzz Testing Suite (`test_processor.py`):** Completed using Hypothesis decorators (`@given`) and strategies (`st.text() | st.none()`), wrapped with defensive `try...except` exception handling to safely detect, catch, and categorize expected vs unexpected exceptions, while enforcing invariant properties on valid inputs.
3. **Property Verification & Round-Trip Invariants:** Additional property tests validating round-trip integer parsing, prefix cleaning, format preservation, and end-to-end CLI execution.

---

## 2. File Structure

```text
SELAB7/
├── processor.py                            # Module under test (water utility input processor)
├── test_processor.py                       # Hypothesis fuzz test suite (completed)
├── FuzzTest_PES1UG23AM225_processor.py     # SRN-tagged submission test suite
├── README.md                               # Lab 7 documentation & execution guide
├── Lab7_Fuzz_Testing_Report.pdf            # Formal laboratory report
└── reports/
    ├── test_results.txt                    # Pytest verbose terminal execution log
    ├── coverage_report.txt                 # 100% statement & branch coverage report
    └── fuzz_testing_analysis.md            # In-depth bug & vulnerability audit
```

---

## 3. Vulnerability & Fuzzing Analysis

When subjected to arbitrary generated inputs via `st.text() | st.none()`, the starter routines in `processor.py` expose several critical unhandled failure modes:

| Function | Malformed / Null Fuzz Input | Unhandled Exception | Root Cause | Fuzz Test Defense |
|---|---|---|---|---|
| `sanitize_meter_id(meter_id)` | `None` | `AttributeError: 'NoneType' object has no attribute 'strip'` | No null check before invoking `.strip()` | Catch `(AttributeError, TypeError)`, verify input was non-string, assert uppercase and symbol stripping on strings |
| `parse_consumption_readings(csv)` | `None` | `AttributeError: 'NoneType' object has no attribute 'split'` | No null check before invoking `.split()` | Catch `AttributeError` for `None` |
| `parse_consumption_readings(csv)` | `""` or `"abc"` or `"10,,20"` | `ValueError: invalid literal for int() with base 10` | Inability to cast empty or non-numeric tokens to `int` | Catch `ValueError`, verify valid integer lists parse correctly |
| `format_billing_summary(record)` | `None` | `AttributeError` | No null check before calling `.split(':')` | Catch `AttributeError` |
| `format_billing_summary(record)` | `"John"` or `"John:20"` | `IndexError: list index out of range` | Assumes exactly 3 colon-delimited tokens without length check | Catch `IndexError` when tokens `< 3` |
| `format_billing_summary(record)` | `"John:XYZ:North"` | `ValueError` | Usage tokens must parse as integer | Catch `ValueError` when units cannot be converted |

---

## 4. Test Suite Implementation

The test suite (`test_processor.py`) implements:
1. **`test_sanitize_meter_id_no_crash(s)`:** Fuzzes with `st.text() | st.none()`. Confirms that strings never contain `!`, `@`, `#`, `$`, `%`, are always uppercase, and catches `AttributeError` when `s is None`.
2. **`test_parse_consumption_readings_safe(s)`:** Fuzzes with composite strategy `valid_readings | st.text() | st.none()`. Handles `ValueError`, `AttributeError`, and verifies valid integer sequences.
3. **`test_format_billing_summary_safe(s)`:** Fuzzes with `valid_records | st.text() | st.none()`. Verifies formatting tokens (`Customer `, ` billed `, ` USD in `) on valid inputs and catches `IndexError`/`ValueError` on malformed inputs.
4. **`test_sanitize_meter_id_clean_input(s)`:** Property test proving invariance of clean alphanumeric inputs.
5. **`test_parse_consumption_readings_roundtrip(integers)`:** Round-trip property test verifying `','.join(integers)` parses identically back to the original list.
6. **`test_format_billing_summary_valid_record(...)`:** Property test validating billing computation `units * 2` for all valid records.
7. **`test_main_cli_execution()` & `test_processor_main_module_execution()`:** Complete pipeline test exercising standard CLI input/output interactions.

---

## 5. Verification & Coverage Results

### Pytest Execution
```bash
pytest test_processor.py -v
```
**Result:** `8 passed in 3.19s (100% passing)`

### Coverage Report
```bash
coverage run --branch -m pytest test_processor.py
coverage report -m
```

```text
Name                Stmts   Miss Branch BrPart  Cover   Missing
---------------------------------------------------------------
processor.py           29      0      4      0   100%
test_processor.py      58      0      0      0   100%
---------------------------------------------------------------
TOTAL                  87      0      4      0   100%
```

Both statement coverage and branch coverage achieved **100%** on the module under test and the test suite.
