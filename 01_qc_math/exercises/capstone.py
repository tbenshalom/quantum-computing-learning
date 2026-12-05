"""Finish this file yourself.

Build a length-4 vector as a tensor product of two normalized length-2
vectors. Multiply it by a 4x4 unitary matrix. Check that the norm stays 1.

Run it from the 01_qc_math directory, after installing the package:

    .venv\\Scripts\\python exercises/capstone.py
"""

from __future__ import annotations

import numpy as np

from qc_math import is_unitary, norm, normalize, preserves_norm, tensor


def main() -> None:
    left = normalize(np.array([1, 1j], dtype=complex))
    right = normalize(np.array([2, -1], dtype=complex))

    # Replace the next line. state must be tensor(left, right).
    state = tensor(left, right)

    hadamard = np.array([[1, 1], [1, -1]], dtype=complex) / np.sqrt(2)
    # Replace the next line. gate must be a 4x4 unitary built with tensor.
    gate = tensor(hadamard, hadamard)

    if state is None or gate is None:
        raise NotImplementedError("build state and gate, then remove this guard")

    if state.shape != (4,):
        raise AssertionError(f"expected a length-4 vector, got shape {state.shape}")
    if not is_unitary(gate):
        raise AssertionError("gate is not unitary")
    if not preserves_norm(gate, state):
        raise AssertionError("the unitary changed the norm")
    if norm(gate @ state) != np.float64(1.0) and abs(norm(gate @ state) - 1.0) > 1e-10:
        raise AssertionError("norm after the gate is not 1")

    print("capstone passed")
    print("norm before", norm(state))
    print("norm after", norm(gate @ state))


if __name__ == "__main__":
    main()
