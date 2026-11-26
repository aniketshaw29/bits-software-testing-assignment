# Presentation Outline — Specification Based Testing

**Duration:** 10–15 minutes · **Format:** pair presentation · **Audience:** classmates + instructor

This is a slide-by-slide plan with talking points and timing. Keep slides light (a few bullets each) and
talk through the examples on the board / live.

---

### Slide 1 — Title (0:30)
- *Specification Based Testing* — Software Testing Methods, EC1 assignment.
- Presenter names + roll numbers.
- Hook: *"How do you test software the day before any code is written?"*

### Slide 2 — What & Why (1:30)
- Definition: design tests from the **specification**, not the code → "black box".
- The spec is the **test oracle**.
- Why it matters: starts early, usable by non-coders, validates requirements, survives refactors.
- Small table: Black-box vs White-box (basis, visibility, who, when).

### Slide 3 — The process (1:00)
- Read spec → identify inputs/outputs/rules → apply a method → derive cases + oracle → execute & compare.
- Emphasise: each method targets a *different class of defect*.

### Slide 4 — Equivalence Partitioning (2:00)  ⟵ *Presenter A*
- Idea: split input domain into classes that behave the same; one representative per class.
- **Live example:** voting age 18–120 → partitions `<18`, `18..120`, `>120`, non-integer.
- Punchline: 121 valid integers → **1** valid test. 4 tests total.

### Slide 5 — Boundary Value Analysis (2:00)  ⟵ *Presenter A*
- Idea: bugs cluster at edges (`>` vs `>=`, off-by-one).
- 3-value BVA on the same age field: 17/18/19 and 119/120/121.
- **Killer demo:** `if (age > 18)` bug — EP's "45" misses it, BVA's "18" catches it. Ask the class to spot
  the bug before revealing.

### Slide 6 — Decision Table Testing (2:30)  ⟵ *Presenter B*
- Idea: when output depends on **combinations** of conditions, test the combinations.
- **Live example:** loan approval with credit score ≥ 700 AND steady income → 4-rule table.
- Show how two rules collapse (don't-care) → systematic, nothing forgotten.

### Slide 7 — State Transition Testing (1:30)  ⟵ *Presenter B*
- Idea: behaviour depends on current state + event history.
- **Live example:** ATM 3-wrong-PIN → Blocked. Draw the state diagram.
- Security case: once Blocked, correct PIN must still be rejected (ST-4).

### Slide 8 — Cause–Effect Graphing (0:45)
- Brief: formal boolean graph of causes → effects → decision table.
- Position it as the "rigorous front-end" to decision tables. (Keep short.)

### Slide 9 — Putting it together: case study (2:00)
- Loan Eligibility Checker (age 21–60, income ≥ 25k, no existing loan).
- Show the combined EP + BVA + decision-table suite → **10 tests** cover everything.
- **Live:** run `python3 tests/test_loan_eligibility.py` → 29/29 pass. (Pre-test this on the room machine!)

### Slide 10 — Strengths, limits, selection guide (1:00)
- Strengths: early, requirement-driven, implementation-independent.
- Limits: can't find undocumented code paths; only as good as the spec; no structural coverage.
- One-line selection guide table (single input → EP/BVA; combinations → decision table; stateful → STT).

### Slide 11 — Summary + Q&A (0:30 + buffer)
- Black-box = test *what*, white-box = test *how thoroughly*; **use both**.
- Invite questions; have the triangle example (`3,4,7` degenerate) ready as a bonus discussion prompt.

---

## Timing summary

| Segment | Minutes |
|---|---|
| Intro + process (slides 1–3) | 3:00 |
| EP + BVA (slides 4–5) | 4:00 |
| Decision table + state (slides 6–7) | 4:00 |
| Cause–effect + case study (slides 8–9) | 2:45 |
| Wrap-up + Q&A (slides 10–11) | 1:30 + buffer |
| **Total** | **~13–15 min** |

## Class-engagement prompts (to hit the "class engagement" rubric)
1. *"Here's `if (age > 18)` — which single test value proves it's wrong?"* (Answer: 18.)
2. *"Is a triangle with sides 3, 4, 7 valid?"* (Answer: no — `3+4 = 7`, inequality is strict.)
3. *"Given 3 yes/no conditions, how many decision-table rules max?"* (Answer: 2³ = 8.)

## Division of effort
- **Presenter A:** Intro, process, Equivalence Partitioning, Boundary Value Analysis.
- **Presenter B:** Decision Table, State Transition, Cause–Effect, live case-study run.
- Both: build the notes document; rehearse hand-offs at slides 6 and 9.
