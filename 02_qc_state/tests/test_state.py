import numpy as np
import pytest

from qc_state import (
    basis_state,
    global_phase_equivalent,
    is_qubit,
    ket0,
    ket1,
    probabilities,
    same_probabilities,
)


def test_computational_basis_columns():
    assert np.allclose(ket0(), np.array([1, 0], dtype=complex))
    assert np.allclose(ket1(), np.array([0, 1], dtype=complex))
    assert is_qubit(ket0())
    assert is_qubit(ket1())


def test_is_qubit_rejects_other_columns():
    assert not is_qubit(np.array([1, 1], dtype=complex))
    assert not is_qubit(np.array([1, 0, 0], dtype=complex))
    assert not is_qubit(np.array([0, 0], dtype=complex))


def test_probabilities_are_squared_moduli():
    assert np.allclose(probabilities(ket0()), np.array([1.0, 0.0]))
    assert np.allclose(probabilities(np.array([3, 4], dtype=complex)), np.array([9.0, 16.0]))
    phased = np.array([1j, 0], dtype=complex)
    assert np.allclose(probabilities(phased), np.array([1.0, 0.0]))


def test_global_phase_keeps_probabilities_and_relative_phase_does_not_match():
    zero = ket0()
    phased = 1j * zero
    assert same_probabilities(zero, phased)
    assert global_phase_equivalent(zero, phased)

    plus = np.array([1, 1], dtype=complex) / np.sqrt(2)
    minus = np.array([1, -1], dtype=complex) / np.sqrt(2)
    assert same_probabilities(plus, minus)
    assert not global_phase_equivalent(plus, minus)
    assert not same_probabilities(ket0(), ket1())


def test_basis_state_places_one_at_the_integer_index():
    assert np.allclose(basis_state("0"), ket0())
    assert np.allclose(basis_state("1"), ket1())
    assert np.allclose(basis_state("00"), np.array([1, 0, 0, 0], dtype=complex))
    assert np.allclose(basis_state("01"), np.array([0, 1, 0, 0], dtype=complex))
    assert np.allclose(basis_state("10"), np.array([0, 0, 1, 0], dtype=complex))
    assert np.allclose(basis_state("11"), np.array([0, 0, 0, 1], dtype=complex))


def test_basis_state_rejects_bits_that_are_not_zero_or_one():
    with pytest.raises(ValueError):
        basis_state("")
    with pytest.raises(ValueError):
        basis_state("2")
    with pytest.raises(ValueError):
        basis_state("01a")
