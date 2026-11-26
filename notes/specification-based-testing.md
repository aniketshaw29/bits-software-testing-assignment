# Specification Based Testing — Comprehensive Notes

> **Software Testing Methods — EC1 Assignment**
> Topic 1: *Specification Based Testing*
> Format: Comprehensive study notes with worked examples and detailed solutions.

---

## Table of Contents

1. [Introduction](#1-introduction)
2. [Where it sits in the testing landscape](#2-where-it-sits-in-the-testing-landscape)
3. [The core idea and the testing process](#3-the-core-idea-and-the-testing-process)
4. [Method 1 — Equivalence Partitioning (EP)](#4-method-1--equivalence-partitioning-ep)
5. [Method 2 — Boundary Value Analysis (BVA)](#5-method-2--boundary-value-analysis-bva)
6. [Method 3 — Decision Table Testing](#6-method-3--decision-table-testing)
7. [Method 4 — State Transition Testing](#7-method-4--state-transition-testing)
8. [Method 5 — Cause–Effect Graphing](#8-method-5--causeeffect-graphing)
9. [Full Case Study — Online Loan Eligibility Checker](#9-full-case-study--online-loan-eligibility-checker)
10. [Worked example problems with detailed solutions](#10-worked-example-problems-with-detailed-solutions)
11. [Strengths, limitations and when to use what](#11-strengths-limitations-and-when-to-use-what)
12. [Key terms glossary](#12-key-terms-glossary)
13. [References and further reading](#13-references-and-further-reading)

---

## 1. Introduction

**Specification Based Testing** (also called **black-box testing** or **functional testing**) is a family
of test-design techniques in which test cases are derived **only from the specification of the software** —
the requirements, the functional description, the user stories, the API contract, or the documented
behaviour — **without any knowledge of the internal code structure**.

The tester treats the program as an opaque "black box": inputs go in, outputs come out, and the tester
checks that *for a given input, the observed output matches what the specification says it should be.*

> **One-line definition:** Specification based testing designs test cases from *what the software is
> supposed to do*, not from *how it is written*.

Because the technique only looks at the specification, it can be applied by people who cannot read the
source code (business analysts, QA engineers, customers) and can begin **as soon as the requirements
exist** — long before any code is written. This makes it the natural companion to Code Based (white-box)
testing, which needs the implementation to exist first.

---

## 2. Where it sits in the testing landscape

| Dimension | Specification Based (Black-box) | Code Based (White-box) |
|---|---|---|
| Basis for test design | Requirements / specification | Source code / control flow |
| Visibility of internals | None required | Full access needed |
| Typical goal | "Does it do what was asked?" | "Is every line / branch exercised?" |
| Coverage measured in | Requirements, inputs, rules | Statements, branches, paths |
| Can start | Before coding | After coding |
| Finds | Missing / wrong functionality | Logic & structural defects |
| Who can do it | Analysts, QA, customers | Developers |

Specification based techniques are used across **every test level** — unit, integration, system and
acceptance — whenever a specification of expected behaviour is available. A single feature is usually
tested with **several** specification-based methods together, because each method targets a different
class of defect.

---

## 3. The core idea and the testing process

The specification based test-design workflow is consistent regardless of which specific method you pick:

```
 ┌──────────────────┐   ┌───────────────────┐   ┌────────────────────┐   ┌─────────────────┐
 │ 1. Read the spec │ → │ 2. Identify the   │ → │ 3. Apply a method  │ → │ 4. Derive test  │
 │   / requirement  │   │   inputs, outputs │   │   (EP, BVA, DT …)  │   │   cases + oracle│
 └──────────────────┘   │   and the rules   │   └────────────────────┘   └─────────────────┘
                        └───────────────────┘                                     │
                                                                                   ▼
                                                              ┌──────────────────────────────┐
                                                              │ 5. Execute & compare actual   │
                                                              │    output with expected (spec)│
                                                              └──────────────────────────────┘
```

The crucial component in step 4 is the **test oracle**: the mechanism that tells us the *expected* result.
In specification based testing the oracle **is the specification itself** — this is what makes the
approach possible without code.

The rest of this document presents the five most important specification-based methods, each with a
small, self-contained, illustrative example.

---

## 4. Method 1 — Equivalence Partitioning (EP)

### 4.1 Idea
The input domain of a program is divided into **equivalence classes (partitions)** such that, according to
the specification, **the program is expected to behave the same way for every value in a partition**.
If one value in a partition reveals a defect, we assume the others would too; if one works, we assume the
others work. Therefore we only need **one representative test value per partition** — this dramatically
reduces the number of tests while preserving coverage.

Partitions are of two kinds:
- **Valid partitions** — inputs the system should accept and process normally.
- **Invalid partitions** — inputs the system should reject / handle as an error.

### 4.2 Rule of thumb
1. Identify each input condition from the spec.
2. For each condition, create valid and invalid equivalence classes.
3. Pick one representative from each class.
4. Design test cases so that valid classes are **combined** where possible, but each **invalid** class is
   tested **in isolation** (so one rejection doesn't mask another).

### 4.3 Worked example — Age field for voting registration
**Specification:** A citizen may register to vote if their age is an integer between **18 and 120**
(inclusive). Anything else is rejected.

Partitions for the single input `age`:

| Partition | Range | Type | Representative |
|---|---|---|---|
| P1 | age < 18 (e.g. 0–17) | Invalid | 10 |
| P2 | 18 ≤ age ≤ 120 | **Valid** | 45 |
| P3 | age > 120 | Invalid | 150 |
| P4 | non-integer / non-numeric (e.g. "abc", 25.5) | Invalid | "abc" |

**Test cases (4 tests instead of 121):**

| TC | Input age | Expected output (from spec) |
|---|---|---|
| EP-1 | 10 | Rejected — "below minimum age" |
| EP-2 | 45 | Accepted — registration allowed |
| EP-3 | 150 | Rejected — "above maximum age" |
| EP-4 | "abc" | Rejected — "invalid input" |

> **Take-away:** 121 possible valid integers collapse into *one* valid test (EP-2) plus three invalid
> tests. EP finds defects such as *"the system wrongly accepts age 150"* without brute force.

---

## 5. Method 2 — Boundary Value Analysis (BVA)

### 5.1 Idea
Experience shows defects cluster at the **edges** of equivalence partitions (`<` written where `<=` was
meant, off-by-one loops, `>` vs `>=`). BVA therefore tests the **boundaries** of each partition rather
than the middle. It is the natural complement of EP — EP picks the interior, BVA picks the edges.

### 5.2 Two-value vs three-value BVA
- **2-value BVA:** test the boundary and the value **just on the other side** (`boundary`, `boundary ± 1`).
- **3-value BVA:** test the value **just below, on, and just above** each boundary
  (`boundary − 1`, `boundary`, `boundary + 1`). This is the more thorough and most commonly taught form.

### 5.3 Worked example — same voting age field (18 … 120)
The valid partition P2 has a **lower boundary of 18** and an **upper boundary of 120**.

**3-value BVA test values:**

| Boundary | Values to test | Expected result |
|---|---|---|
| Lower (18) | 17 | Rejected |
| | 18 | Accepted |
| | 19 | Accepted |
| Upper (120) | 119 | Accepted |
| | 120 | Accepted |
| | 121 | Rejected |

**Test cases:**

| TC | Input age | Expected output |
|---|---|---|
| BVA-1 | 17 | Rejected (just below min) |
| BVA-2 | 18 | Accepted (min) |
| BVA-3 | 19 | Accepted (min + 1) |
| BVA-4 | 119 | Accepted (max − 1) |
| BVA-5 | 120 | Accepted (max) |
| BVA-6 | 121 | Rejected (just above max) |

> **Why this matters:** A very common coding bug is writing `if (age > 18)` instead of `if (age >= 18)`.
> BVA-2 (age = 18) catches this immediately — the specification says 18 must be **accepted**, but the buggy
> code would reject it. EP alone (representative 45) would never expose it.

### 5.4 EP + BVA together
In practice EP and BVA are used as a pair. EP ensures each *class* is covered once; BVA hardens the
*edges* of each class. For the voting example, the combined minimal suite is:
`{10 (invalid low), 17, 18, 19, 45, 119, 120, 121, 150 (invalid high), "abc" (non-numeric)}`.

---

## 6. Method 3 — Decision Table Testing

### 6.1 Idea
When the output depends on **combinations of several conditions**, EP/BVA on individual inputs is not
enough — you must test the *combinations*. A **decision table** lays out every combination of conditions
(the "causes") against the actions the system should take (the "effects"), giving a systematic, auditable
way to cover complex business rules.

Structure of a decision table:

```
          │ Rule 1 │ Rule 2 │ Rule 3 │ ...
──────────┼────────┼────────┼────────┼────
Condition1│   T    │   T    │   F    │
Condition2│   T    │   F    │   -    │   ← conditions (causes)
──────────┼────────┼────────┼────────┼────
Action A  │   X    │        │        │
Action B  │        │   X    │   X    │   ← actions (effects)
```
`T` = true, `F` = false, `-` = don't care, `X` = action taken.

For *n* independent binary conditions there are 2ⁿ rules; "don't care" entries and infeasible
combinations let us collapse the table to the rules that actually matter.

### 6.2 Worked example — Loan approval
**Specification:** A loan is **approved** only if the applicant **(C1)** has a credit score ≥ 700 **AND**
**(C2)** has a steady income. If credit score ≥ 700 but **no** steady income, offer a **secured** loan.
Otherwise **reject**.

Conditions: `C1 = credit score ≥ 700`, `C2 = steady income`.

| | Rule 1 | Rule 2 | Rule 3 | Rule 4 |
|---|---|---|---|---|
| **C1: score ≥ 700** | T | T | F | F |
| **C2: steady income** | T | F | T | F |
| **Action: Approve** | X | | | |
| **Action: Offer secured loan** | | X | | |
| **Action: Reject** | | | X | X |

**Derived test cases (one per rule):**

| TC | Credit score | Steady income | Expected decision |
|---|---|---|---|
| DT-1 | 750 | Yes | Approve |
| DT-2 | 750 | No | Offer secured loan |
| DT-3 | 650 | Yes | Reject |
| DT-4 | 650 | No | Reject |

> **Take-away:** Rules 3 and 4 both produce *Reject*, so C2 is a "don't care" when C1 is false — the table
> could be collapsed to 3 logical rules. Decision tables make such simplifications explicit and ensure **no
> combination of business conditions is forgotten**, which is exactly the kind of gap that slips past
> single-input EP/BVA.

---

## 7. Method 4 — State Transition Testing

### 7.1 Idea
Some systems behave differently depending on their **current state** and the **history** of events, not
just the current input. A **state transition diagram/table** models the states, the events that cause
transitions, and the resulting state/actions. Test cases are sequences of events that traverse the
transitions. This exposes defects like *"invalid transition accepted"* or *"system stuck in wrong state"*.

### 7.2 Worked example — ATM PIN entry (max 3 attempts)
**Specification:** The card starts *Active*. Entering a wrong PIN increments an attempt counter; after the
**3rd** consecutive wrong PIN the card is **Blocked**. A correct PIN at any point grants **Access** and
resets the counter.

**States:** `Active (0 wrong)`, `1 wrong`, `2 wrong`, `Blocked`, `Access granted`.

| Current state | Event: Correct PIN | Event: Wrong PIN |
|---|---|---|
| Active (0) | → Access granted | → 1 wrong |
| 1 wrong | → Access granted | → 2 wrong |
| 2 wrong | → Access granted | → **Blocked** |
| Blocked | → (stays Blocked) | → (stays Blocked) |

**Test cases (event sequences):**

| TC | Event sequence | Expected final state |
|---|---|---|
| ST-1 | Correct | Access granted |
| ST-2 | Wrong, Wrong, Correct | Access granted (counter reset) |
| ST-3 | Wrong, Wrong, Wrong | Blocked |
| ST-4 | Wrong, Wrong, Wrong, Correct | Blocked (correct PIN ignored after block) |

> **Why this matters:** ST-4 verifies a security-critical rule that no single-input technique could
> express: *once blocked, even a correct PIN must not grant access.*

---

## 8. Method 5 — Cause–Effect Graphing

### 8.1 Idea
Cause–effect graphing is a formal technique that converts a natural-language specification into a
**boolean graph** linking **causes** (input conditions) to **effects** (outputs) using logical operators
(AND, OR, NOT). The graph is then mechanically converted into a (usually limited-entry) decision table,
from which test cases are read off. It is the most rigorous specification-based method and is valuable
when requirements contain subtle logical dependencies and constraints.

### 8.2 Sketch example
**Specification:** "A withdrawal is permitted **(E1)** if the account is active **(c1)** **AND** the
balance is sufficient **(c2)**. If the account is active but the balance is insufficient, show an
*insufficient funds* message **(E2)**."

```
  c1 (active) ──┐
                 AND ──► E1 (permit withdrawal)
  c2 (funds) ───┘

  c1 (active) ──┐
                 AND ──► E2 (insufficient funds msg)
  NOT c2 ───────┘
```

This yields the decision table:

| | R1 | R2 | R3 |
|---|---|---|---|
| c1 active | T | T | F |
| c2 sufficient | T | F | - |
| E1 permit | X | | |
| E2 "insufficient funds" | | X | |
| (no action / error) | | | X |

Because cause–effect graphing ultimately produces a decision table, in coursework it is often taught as
the *disciplined front-end* to Decision Table Testing.

---

## 9. Full Case Study — Online Loan Eligibility Checker

This case study ties the methods together on one realistic feature, showing how a tester combines EP, BVA
and Decision Tables to design a complete specification-based test suite.

### 9.1 The specification
> A bank's web form decides loan eligibility from three inputs:
> - **Age** — integer, applicant must be **21 to 60** (inclusive) to be eligible.
> - **Monthly income** — in ₹, must be **≥ 25,000** to be eligible.
> - **Existing loan?** — yes / no. If the applicant already has an existing loan, they are **not eligible**
>   regardless of age and income.
>
> Output is **"Eligible"** or **"Not eligible"**. Invalid inputs (age outside 0–120, negative income) must
> be reported as **"Invalid input"**.

### 9.2 Step 1 — Equivalence partitions

| Input | Valid partitions | Invalid partitions |
|---|---|---|
| Age | 21–60 (eligible range); 0–20 and 61–120 (valid numbers but not eligible) | < 0, > 120, non-integer |
| Income | ≥ 25,000 | < 25,000 (not eligible); < 0 (invalid) |
| Existing loan | yes, no | — |

### 9.3 Step 2 — Boundary values
- Age boundaries: **20, 21, 22** (lower) and **59, 60, 61** (upper); plus domain edges **−1, 0, 120, 121**.
- Income boundary: **24,999 / 25,000 / 25,001**; plus **−1 / 0**.

### 9.4 Step 3 — Decision table for the eligibility rule
Conditions: `A = age in 21..60`, `I = income ≥ 25000`, `L = has existing loan`.

| | R1 | R2 | R3 | R4 | R5 |
|---|---|---|---|---|---|
| A (age 21–60) | T | T | T | F | - |
| I (income ≥ 25k) | T | T | F | - | - |
| L (existing loan) | F | T | - | - | - |
| **Eligible** | X | | | | |
| **Not eligible** | | X | X | X | X |

### 9.5 Step 4 — Final test suite (representative subset)

| TC | Age | Income | Existing loan | Expected |
|---|---|---|---|---|
| CS-1 | 35 | 40,000 | No | Eligible |
| CS-2 | 35 | 40,000 | Yes | Not eligible (has loan) |
| CS-3 | 35 | 20,000 | No | Not eligible (low income) |
| CS-4 | 20 | 40,000 | No | Not eligible (under age) |
| CS-5 | 61 | 40,000 | No | Not eligible (over age) |
| CS-6 | 21 | 25,000 | No | Eligible (both boundaries, min) |
| CS-7 | 60 | 25,000 | No | Eligible (age upper boundary) |
| CS-8 | 20 | 24,999 | No | Not eligible (both just below) |
| CS-9 | 130 | 40,000 | No | Invalid input (age > 120) |
| CS-10 | 35 | −500 | No | Invalid input (negative income) |

This suite is **small (10 tests)** yet covers every equivalence class, every boundary, and every rule of
the business logic — the hallmark of good specification-based design. A runnable implementation of this
exact checker, plus an automated test file encoding CS-1…CS-10, is provided in [`src/`](../src/) and
[`tests/`](../tests/).

---

## 10. Worked example problems with detailed solutions

### Problem 1 — Discount calculator (EP + BVA)
**Spec:** An e-commerce site gives a discount based on order value `v` (₹): no discount for `v < 1000`,
**5%** for `1000 ≤ v ≤ 4999`, **10%** for `5000 ≤ v ≤ 9999`, **15%** for `v ≥ 10000`. Negative values are
invalid.

**Solution.**
*Equivalence partitions:* `{v<0 invalid}`, `{0..999 → 0%}`, `{1000..4999 → 5%}`, `{5000..9999 → 10%}`,
`{≥10000 → 15%}`.
*Boundary values:* `−1, 0, 999, 1000, 4999, 5000, 9999, 10000`.

| TC | v | Expected discount |
|---|---|---|
| P1-1 | −1 | Invalid |
| P1-2 | 0 | 0% |
| P1-3 | 999 | 0% |
| P1-4 | 1000 | 5% |
| P1-5 | 4999 | 5% |
| P1-6 | 5000 | 10% |
| P1-7 | 9999 | 10% |
| P1-8 | 10000 | 15% |

*Discussion:* The four boundary **pairs** (999/1000, 4999/5000, 9999/10000) are where off-by-one bugs
live. Testing both sides of each boundary is what distinguishes BVA from a naive "pick one value per band"
approach.

### Problem 2 — Triangle classification (classic EP)
**Spec:** Given three side lengths `a, b, c`, classify the triangle as **Equilateral**, **Isosceles**,
**Scalene**, or **Not a triangle** (if any side ≤ 0 or the triangle inequality fails).

**Solution — equivalence classes with representatives:**

| Class | Representative (a,b,c) | Expected |
|---|---|---|
| Equilateral | (5, 5, 5) | Equilateral |
| Isosceles | (5, 5, 8) | Isosceles |
| Scalene | (4, 5, 6) | Scalene |
| Violates inequality | (1, 2, 9) | Not a triangle |
| Zero / negative side | (0, 4, 5) | Not a triangle |
| Degenerate (a+b = c) | (3, 4, 7) | Not a triangle (boundary!) |

*Discussion:* `(3,4,7)` is a **boundary** case where `a + b == c` exactly — the triangle inequality is a
strict `>`, so this must be *Not a triangle*. This is Myers' classic illustration that even a trivial
3-input program has many non-obvious equivalence classes and boundaries.

> **Runnable version:** This repository includes a complete implementation of this example —
> [`src/Triangle.java`](../src/Triangle.java), a 29-case JUnit suite in
> [`test/TriangleTest.java`](../test/TriangleTest.java), and the full test-case document
> [`TestCases.md`](../TestCases.md) — showing the Equivalence-Partitioning + Boundary-Value design applied
> to the classic triangle problem.

### Problem 3 — Decision table for login (combinations)
**Spec:** Login succeeds only if **username exists (U)** AND **password matches (P)** AND the **account is
not locked (NL)**. If username exists and password matches but the account is locked, show
*"account locked"*. Any other failure shows *"invalid credentials"* (without revealing which field was
wrong, for security).

**Solution.**

| | R1 | R2 | R3 | R4 |
|---|---|---|---|---|
| U (user exists) | T | T | T | F |
| P (password ok) | T | T | F | - |
| NL (not locked) | T | F | - | - |
| **Grant access** | X | | | |
| **"account locked"** | | X | | |
| **"invalid credentials"** | | | X | X |

| TC | User exists | Password ok | Locked | Expected |
|---|---|---|---|---|
| P3-1 | Yes | Yes | No | Access granted |
| P3-2 | Yes | Yes | Yes | "account locked" |
| P3-3 | Yes | No | No | "invalid credentials" |
| P3-4 | No | — | — | "invalid credentials" |

*Discussion:* The security requirement ("don't reveal which field was wrong") is a **combination** rule;
only a decision table makes it obvious that R3 and R4 must return an **identical** message.

---

## 11. Strengths, limitations and when to use what

### Strengths
- Can be designed **before code exists** → supports early test design and shift-left QA.
- Independent of implementation → tests survive refactors; usable by non-programmers.
- Directly validates **requirements**, catching *missing* and *wrong* functionality.
- Systematic coverage of inputs (EP/BVA), combinations (decision tables) and behaviour over time (state).

### Limitations
- Cannot find defects in code that **isn't described by the spec** (e.g. an undocumented branch, a
  security back-door, dead code).
- Quality is capped by the quality of the specification — a vague or wrong spec yields vague or wrong tests.
- Cannot measure structural (statement/branch) coverage; may leave internal paths untested.

### Quick selection guide

| If the behaviour depends on… | Use… |
|---|---|
| A single input range | Equivalence Partitioning + Boundary Value Analysis |
| Combinations of several conditions | Decision Table Testing (or Cause–Effect Graphing) |
| Current state + sequence of events | State Transition Testing |
| Complex logical rules in prose | Cause–Effect Graphing → Decision Table |

> **Best practice:** Specification based and Code based testing are **complementary, not competing**. Use
> black-box methods to validate *what* the software does and white-box methods to confirm *how thoroughly*
> the code is exercised.

---

## 12. Key terms glossary

| Term | Meaning |
|---|---|
| **Black-box testing** | Testing without knowledge of internal structure; same as specification based. |
| **Equivalence class / partition** | A set of inputs expected to be treated identically by the program. |
| **Boundary value** | An input at the edge of a partition (and the values just inside/outside it). |
| **Decision table** | A tabular mapping of condition combinations to the actions that should result. |
| **Test oracle** | The source of the *expected* result; in black-box testing, the specification. |
| **State transition** | A change of system state triggered by an event. |
| **Cause / Effect** | An input condition (cause) and the output/behaviour it produces (effect). |

---

## 13. References and further reading

1. Glenford J. Myers, Tom Badgett, Corey Sandler — *The Art of Software Testing*, 3rd ed., Wiley. (Origin of
   EP, BVA and the triangle example.)
2. Paul C. Jorgensen — *Software Testing: A Craftsman's Approach*, 4th ed., CRC Press. (Thorough treatment
   of boundary value, equivalence class and decision-table testing.)
3. Aditya P. Mathur — *Foundations of Software Testing*, 2nd ed., Pearson. (The BITS-recommended text;
   chapters on test generation from requirements, equivalence partitioning and boundary value analysis.)
4. ISTQB Foundation Level Syllabus — *Black-box Test Techniques* section (Equivalence Partitioning,
   Boundary Value Analysis, Decision Table Testing, State Transition Testing).
5. BS 7925-2 / ISO/IEC/IEEE 29119 — standard definitions of specification-based test design techniques.
6. Cem Kaner, Jack Falk, Hung Q. Nguyen — *Testing Computer Software*, 2nd ed., Wiley.

---

*Prepared as EC1 assignment notes for the Software Testing Methods course. The companion repository
contains a runnable implementation and an automated test suite demonstrating every technique above.*
