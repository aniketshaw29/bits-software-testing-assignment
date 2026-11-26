"""
Online Loan Eligibility Checker
================================
Reference implementation for the Specification Based Testing case study
(see ../notes/specification-based-testing.md, Section 9).

Specification
-------------
Decide loan eligibility from three inputs:
  * age            : integer, applicant must be 21..60 (inclusive) to be eligible.
  * monthly_income : in Rupees, must be >= 25000 to be eligible.
  * has_existing_loan : bool. If True, applicant is NOT eligible regardless of
                        age and income.

Output:
  * "Eligible"      - meets all eligibility rules.
  * "Not eligible"  - valid inputs, but a rule fails.
  * "Invalid input" - age outside 0..120, or negative income, or wrong types.

This module is deliberately written to match the specification exactly so the
black-box tests in ../tests/ pass. It is pure (no I/O) to keep it testable.
"""

AGE_MIN_ELIGIBLE = 21
AGE_MAX_ELIGIBLE = 60
AGE_DOMAIN_MIN = 0
AGE_DOMAIN_MAX = 120
INCOME_MIN_ELIGIBLE = 25_000


def check_eligibility(age, monthly_income, has_existing_loan):
    """Return 'Eligible', 'Not eligible', or 'Invalid input' per the spec."""
    # --- Input validation (invalid equivalence classes) ---
    if isinstance(age, bool) or not isinstance(age, int):
        return "Invalid input"
    if isinstance(monthly_income, bool) or not isinstance(monthly_income, (int, float)):
        return "Invalid input"
    if not isinstance(has_existing_loan, bool):
        return "Invalid input"
    if age < AGE_DOMAIN_MIN or age > AGE_DOMAIN_MAX:
        return "Invalid input"
    if monthly_income < 0:
        return "Invalid input"

    # --- Business rules (decision table, Section 9.4) ---
    if has_existing_loan:
        return "Not eligible"
    if not (AGE_MIN_ELIGIBLE <= age <= AGE_MAX_ELIGIBLE):
        return "Not eligible"
    if monthly_income < INCOME_MIN_ELIGIBLE:
        return "Not eligible"
    return "Eligible"


if __name__ == "__main__":
    # Quick manual demo
    demos = [
        (35, 40_000, False),
        (35, 40_000, True),
        (20, 24_999, False),
        (130, 40_000, False),
    ]
    for age, income, loan in demos:
        print(f"age={age:>4}  income={income:>7}  loan={loan!s:>5}  ->  "
              f"{check_eligibility(age, income, loan)}")
