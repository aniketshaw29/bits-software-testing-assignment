# BITS — Software Testing Methods Assignment

### Topic 1 · Specification Based Testing

This repository contains the complete EC1 assignment deliverables for the **Software Testing Methods**
course: comprehensive study notes, a presentation outline, and a runnable, fully-tested example that
demonstrates the technique end-to-end.

---

## What is in here

| Path | Description |
|---|---|
| [`notes/specification-based-testing.md`](notes/specification-based-testing.md) | **Main deliverable** — comprehensive notes: theory, 5 methods, worked examples, a full case study, glossary and references. |
| [`examples/presentation-outline.md`](examples/presentation-outline.md) | 10–15 minute presentation plan with slide-by-slide talking points and timing. |
| **Worked example A — Triangle classification** | |
| [`src/Triangle.java`](src/Triangle.java) | Triangle classifier (Equilateral / Isosceles / Scalene / Invalid) — the classic EP + BVA case. |
| [`test/TriangleTest.java`](test/TriangleTest.java) | JUnit test suite (29 cases) derived from the specification. |
| [`TestCases.md`](TestCases.md) | Full test-case document: equivalence classes, BVA, and a 29-row test table. |
| **Worked example B — Loan eligibility** | |
| [`src/loan_eligibility.py`](src/loan_eligibility.py) | Reference implementation of the "Loan Eligibility Checker", written to match the specification. |
| [`tests/test_loan_eligibility.py`](tests/test_loan_eligibility.py) | Specification-based (black-box) test suite — EP + BVA + Decision Table cases (29 tests). |

---

## The technique in one paragraph

**Specification Based Testing** (black-box / functional testing) designs test cases from *what the software
is supposed to do* — the requirements and specification — **without looking at the source code**. The
specification acts as the **test oracle** (the source of expected results). This assignment covers the five
core methods — **Equivalence Partitioning**, **Boundary Value Analysis**, **Decision Table Testing**,
**State Transition Testing**, and **Cause–Effect Graphing** — each with a small, self-contained example, and
then ties them together in a realistic case study.

---

## Running the examples

No dependencies required for the Python example (pure Python 3).

**Example A — Triangle (Java):**

```bash
# Compile and run the interactive classifier
javac -d build src/Triangle.java
java -cp build Triangle

# Run the JUnit suite (needs junit + hamcrest on the classpath)
javac -cp junit-4.13.2.jar -d build src/Triangle.java test/TriangleTest.java
java -cp build:junit-4.13.2.jar:hamcrest-core-1.3.jar org.junit.runner.JUnitCore TriangleTest
```

**Example B — Loan eligibility (Python):**

```bash
# Run the interactive demo
python3 src/loan_eligibility.py

# Run the full black-box test suite (built-in runner, no pytest needed)
python3 tests/test_loan_eligibility.py

# Or with pytest if available
python3 -m pytest tests/ -v
```

Expected result: the Python suite reports **29/29 tests pass**, and the Triangle TestCases table records
**29/29 pass**. Both suites are derived purely from their specifications, illustrating how a specification
maps directly onto an executable test suite.

---

## Assignment mapping (rubric → deliverable)

| Rubric criterion (5 pts each) | Where it is addressed |
|---|---|
| Topic introduction & quality of examples | Notes §1–§8 + worked problems §10 |
| Presentation delivery & concept understanding | `examples/presentation-outline.md` |
| Time management & class engagement | Presentation outline (timed) + discussion prompts |
| Document preparation | This repo — structured notes, runnable code, tests |

---

*EC1 assignment · Software Testing Methods · BITS.*
