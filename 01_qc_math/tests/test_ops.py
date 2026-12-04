import numpy as np
import pytest

from qc_math import (
    adjoint,
    conjugate,
    eigen,
    inner,
    is_hermitian,
    is_normalized,
    is_orthogonal,
    is_unitary,
    modulus,
    norm,
    normalize,
    preserves_norm,
    tensor,
)


def test_conjugate_and_modulus():
    z = 3 + 4j
    assert conjugate(z) == 3 - 4j
    assert modulus(z) == 5


def test_normalize_scales_a_real_vector_to_unit_length():
    vector = normalize(np.array([3, 4]))
    assert np.allclose(vector, np.array([0.6, 0.8]))
    assert is_normalized(vector)


def test_normalize_rejects_the_zero_vector():
    with pytest.raises(ValueError):
        normalize(np.array([0, 0]))


def test_inner_product_uses_the_physics_convention():
    zero = np.array([1, 0])
    one = np.array([0, 1])
    assert inner(zero, one) == 0
    assert is_orthogonal(zero, one)

    tilted = np.array([1, 1j])
    assert inner(tilted, tilted) == pytest.approx(2)


def test_adjoint_conjugates_and_transposes():
    matrix = np.array([[1, 1j], [0, 2]])
    assert np.allclose(adjoint(matrix), np.array([[1, 0], [-1j, 2]]))


def test_hadamard_is_unitary_and_a_plain_scaling_is_not():
    hadamard = np.array([[1, 1], [1, -1]], dtype=complex) / np.sqrt(2)
    assert is_unitary(hadamard)
    assert not is_unitary(np.array([[2, 0], [0, 1]], dtype=complex))


def test_pauli_z_is_hermitian_with_real_eigenvalues():
    pauli_z = np.array([[1, 0], [0, -1]], dtype=complex)
    assert is_hermitian(pauli_z)
    values, vectors = eigen(pauli_z)
    assert set(np.round(values.real, decimals=10)) == {1.0, -1.0}
    assert np.allclose(vectors[:, np.argmin(np.abs(values - 1))], [1, 0])
    assert np.allclose(vectors[:, np.argmin(np.abs(values + 1))], [0, 1])


def test_tensor_of_basis_vectors_builds_a_length_4_vector():
    ket0 = np.array([1, 0])
    ket1 = np.array([0, 1])
    assert np.allclose(tensor(ket0, ket1), np.array([0, 1, 0, 0]))


def test_unitary_tensor_preserves_the_norm():
    hadamard = np.array([[1, 1], [1, -1]], dtype=complex) / np.sqrt(2)
    big = tensor(hadamard, hadamard)
    state = tensor(normalize(np.array([1, 1j])), normalize(np.array([2, -1])))
    assert state.shape == (4,)
    assert is_unitary(big)
    assert is_normalized(state)
    assert preserves_norm(big, state)
    assert norm(big @ state) == pytest.approx(1.0)
