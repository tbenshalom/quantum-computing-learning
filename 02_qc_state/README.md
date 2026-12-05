# 02_qc_state

Status: in progress

A qubit and a register as statevectors. Depends on `01_qc_math`. The Python package is imported as `qc_state`. Explanations of this chapter use `summary.md`.

The lesson, the function signatures, and the tests are written. The function bodies in `src/qc_state/state.py` are left for the learner.

## Goals

- Read a column as the state of a qubit, and compute the probability of each outcome.
- Tell a global phase apart from a relative phase.
- Build a two-qubit register and match each entry to a pair of outcomes.

## Topics

- Computational basis states `|0>` and `|1>`
- A qubit: a column of two entries whose norm is 1
- Amplitudes and the Born rule
- Global phase and relative phase
- A register: one column of `2^n` entries
- Basis states `|00>`, `|01>`, `|10>`, and `|11>`

## How to study

1. Read `lesson.md` one section at a time.
2. Implement the functions in `src/qc_state/state.py`. Use `qc_math` inside them.
3. From this directory, install both packages and run the tests:

```bash
python -m venv .venv
.venv\Scripts\python -m pip install -e ../01_qc_math
.venv\Scripts\python -m pip install -e ".[dev]"
.venv\Scripts\python -m pytest
```

4. Do the exercises in `lesson.md`.
5. Do `exercises/capstone.py` yourself.

## Done when

- The functions in `src/qc_state/state.py` pass `tests/test_state.py`.
- You build a four-entry column as a tensor product, multiply it by a global phase, and check that the probabilities stay the same.
