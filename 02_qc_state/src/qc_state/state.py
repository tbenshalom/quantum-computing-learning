"""Qubit and register columns.

A state is a column whose norm is 1. A qubit has two entries. A register of
n qubits has 2**n entries. Outcome probabilities are squared moduli.

Implement each function. Use ``qc_math`` for the norm, the modulus, and the
inner product. Do not change the function signatures.
"""

from __future__ import annotations

import numpy as np

Array = np.ndarray


def ket0() -> Array:
    """Return the column ``|0>``, which is ``[1, 0]``."""
    raise NotImplementedError


def ket1() -> Array:
    """Return the column ``|1>``, which is ``[0, 1]``."""
    raise NotImplementedError


def is_qubit(state: Array, tol: float = 1e-10) -> bool:
    """Return whether ``state`` has two entries and norm 1.

    A register of more than one qubit is not a qubit.
    """
    raise NotImplementedError


def probabilities(state: Array) -> Array:
    """Return the squared modulus of each entry, as a real column.

    For a state, these values are the outcome probabilities and they sum to 1.
    """
    raise NotImplementedError


def same_probabilities(left: Array, right: Array, tol: float = 1e-10) -> bool:
    """Return whether the two columns give the same probability for each outcome."""
    raise NotImplementedError


def global_phase_equivalent(left: Array, right: Array, tol: float = 1e-10) -> bool:
    """Return whether ``right`` is ``left`` times one complex number of modulus 1.

    Matching probabilities are not enough. A relative phase is not a global phase.
    """
    raise NotImplementedError


def basis_state(bits: str) -> Array:
    """Return the computational-basis column named by ``bits``.

    ``bits`` contains only the characters ``0`` and ``1``. The left character
    is the first qubit. The column has ``2 ** len(bits)`` entries. The entry
    whose index is the integer value of ``bits`` is 1, and every other entry
    is 0. ``basis_state("0")`` is ``|0>``. ``basis_state("10")`` is ``|10>``.
    """
    raise NotImplementedError
