"""Finish this file yourself.

Build one column for two qubits as a tensor product of two normalized
columns. Multiply that column by a global phase. Check that the four
probabilities stay the same.

Run it from the 02_qc_state directory, after installing both packages:

    .venv\\Scripts\\python -m pip install -e ../01_qc_math
    .venv\\Scripts\\python -m pip install -e ".[dev]"
    .venv\\Scripts\\python exercises/capstone.py
"""

from __future__ import annotations

import numpy as np

from qc_math import normalize, tensor
from qc_state import global_phase_equivalent, probabilities, same_probabilities


def main() -> None:
    left = normalize(np.array([1, 1j], dtype=complex))
    right = normalize(np.array([1, -1], dtype=complex))

    # Replace the next line. state must be tensor(left, right).
    state = None
    # Replace the next line. phased must be state multiplied by one global phase.
    phased = None

    if state is None or phased is None:
        raise NotImplementedError("build state and phased, then remove this guard")

    if state.shape != (4,):
        raise AssertionError(f"expected 4 entries, got shape {state.shape}")

    probs = probabilities(state)
    if probs.shape != (4,):
        raise AssertionError(f"expected 4 probabilities, got shape {probs.shape}")
    if abs(float(np.sum(probs)) - 1.0) > 1e-10:
        raise AssertionError("probabilities do not sum to 1")
    if not same_probabilities(state, phased):
        raise AssertionError("the global phase changed the probabilities")
    if not global_phase_equivalent(state, phased):
        raise AssertionError("phased is not a global phase of state")

    print("capstone passed")
    print("probabilities", probs)


if __name__ == "__main__":
    main()
