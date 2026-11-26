"""
Specification Based (black-box) test suite for the Loan Eligibility Checker.
===========================================================================
Every test below is derived purely from the SPECIFICATION — not from reading
the implementation. Test IDs map to the tables in
../notes/specification-based-testing.md.

Run with:   python -m pytest tests/ -v
     or:    python tests/test_loan_eligibility.py   (uses the fallback runner)
"""

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from loan_eligibility import check_eligibility  # noqa: E402


# ---------------------------------------------------------------------------
# Section 9.5 — Case-study suite (CS-1 .. CS-10)
# (age, income, has_existing_loan, expected, test_id)
# ---------------------------------------------------------------------------
CASE_STUDY = [
    (35, 40_000, False, "Eligible",      "CS-1  nominal eligible"),
    (35, 40_000, True,  "Not eligible",  "CS-2  has existing loan"),
    (35, 20_000, False, "Not eligible",  "CS-3  income too low"),
    (20, 40_000, False, "Not eligible",  "CS-4  under age"),
    (61, 40_000, False, "Not eligible",  "CS-5  over age"),
    (21, 25_000, False, "Eligible",      "CS-6  both lower boundaries"),
    (60, 25_000, False, "Eligible",      "CS-7  age upper boundary"),
    (20, 24_999, False, "Not eligible",  "CS-8  both just below"),
    (130, 40_000, False, "Invalid input","CS-9  age > 120"),
    (35, -500, False, "Invalid input",   "CS-10 negative income"),
]

# ---------------------------------------------------------------------------
# Boundary Value Analysis on age (Section 9.3) — income fixed valid, no loan
# ---------------------------------------------------------------------------
AGE_BVA = [
    (-1,  "Invalid input", "age domain min - 1"),
    (0,   "Not eligible",  "age domain min (valid number, not eligible)"),
    (20,  "Not eligible",  "age lower eligible - 1"),
    (21,  "Eligible",      "age lower eligible boundary"),
    (22,  "Eligible",      "age lower eligible + 1"),
    (59,  "Eligible",      "age upper eligible - 1"),
    (60,  "Eligible",      "age upper eligible boundary"),
    (61,  "Not eligible",  "age upper eligible + 1"),
    (120, "Not eligible",  "age domain max (valid number, not eligible)"),
    (121, "Invalid input", "age domain max + 1"),
]

# ---------------------------------------------------------------------------
# Boundary Value Analysis on income (Section 9.3) — age fixed valid, no loan
# ---------------------------------------------------------------------------
INCOME_BVA = [
    (-1,     "Invalid input", "income negative"),
    (0,      "Not eligible",  "income zero"),
    (24_999, "Not eligible",  "income just below threshold"),
    (25_000, "Eligible",      "income at threshold"),
    (25_001, "Eligible",      "income just above threshold"),
]


def _check(label, got, expected):
    status = "PASS" if got == expected else "FAIL"
    print(f"  [{status}] {label:<45} expected={expected!r:<16} got={got!r}")
    return got == expected


# --- pytest-style test functions -------------------------------------------
def test_case_study():
    for age, income, loan, expected, tid in CASE_STUDY:
        assert check_eligibility(age, income, loan) == expected, tid


def test_age_boundaries():
    for age, expected, tid in AGE_BVA:
        assert check_eligibility(age, 40_000, False) == expected, tid


def test_income_boundaries():
    for income, expected, tid in INCOME_BVA:
        assert check_eligibility(35, income, False) == expected, tid


def test_invalid_types():
    assert check_eligibility("30", 40_000, False) == "Invalid input"
    assert check_eligibility(30, "40000", False) == "Invalid input"
    assert check_eligibility(30, 40_000, "no") == "Invalid input"
    assert check_eligibility(True, 40_000, False) == "Invalid input"


# --- Fallback runner so it works without pytest installed ------------------
def _run_all():
    total = passed = 0
    print("\n== Case study (CS-1..CS-10) ==")
    for age, income, loan, expected, tid in CASE_STUDY:
        total += 1
        passed += _check(tid, check_eligibility(age, income, loan), expected)

    print("\n== Age boundary value analysis ==")
    for age, expected, tid in AGE_BVA:
        total += 1
        passed += _check(tid, check_eligibility(age, 40_000, False), expected)

    print("\n== Income boundary value analysis ==")
    for income, expected, tid in INCOME_BVA:
        total += 1
        passed += _check(tid, check_eligibility(35, income, False), expected)

    print("\n== Invalid input types ==")
    for args, expected, tid in [
        (("30", 40_000, False), "Invalid input", "age as string"),
        ((30, "40000", False), "Invalid input", "income as string"),
        ((30, 40_000, "no"), "Invalid input", "loan flag as string"),
        ((True, 40_000, False), "Invalid input", "age as bool"),
    ]:
        total += 1
        passed += _check(tid, check_eligibility(*args), expected)

    print(f"\n{'='*60}\nTOTAL: {passed}/{total} passed\n{'='*60}")
    return passed == total


if __name__ == "__main__":
    sys.exit(0 if _run_all() else 1)
