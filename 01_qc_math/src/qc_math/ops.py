"""Complex vectors and matrices for quantum states.

The inner product follows the physics convention: the first argument is
conjugated. ``inner(u, v)`` is ``<u|v>``.
"""

from __future__ import annotations

import numpy as np

Array = np.ndarray


def _complex(value: Array | complex | float) -> Array:
    return np.asarray(value, dtype=np.complex128)


def _vector(value: Array) -> Array:
    vector = _complex(value).reshape(-1)
    if vector.size == 0:
        raise ValueError("vector must contain at least one entry")
    return vector


def _square(value: Array) -> Array:
    matrix = _complex(value)
    if matrix.ndim != 2 or matrix.shape[0] != matrix.shape[1]:
        raise ValueError("expected a square matrix")
    return matrix


def conjugate(z: complex | Array) -> complex | Array:
    """Return the complex conjugate. ``3+4j`` becomes ``3-4j``."""
    return np.conjugate(z)


def modulus(z: complex) -> float:
    """Return ``|z|``, the distance of a complex number from 0."""
    return float(np.abs(z))


def inner(u: Array, v: Array) -> complex:
    """Return ``<u|v>``. The first vector is conjugated."""
    return complex(np.vdot(_vector(u), _vector(v)))


def norm(v: Array) -> float:
    """Return the Euclidean norm ``sqrt(<v|v>)``."""
    return float(np.sqrt(np.real(inner(v, v))))


def normalize(v: Array) -> Array:
    """Return ``v / ||v||``. The result has norm 1."""
    vector = _vector(v)
    length = norm(vector)
    if length == 0.0:
        raise ValueError("cannot normalize the zero vector")
    return vector / length


def is_normalized(v: Array, tol: float = 1e-10) -> bool:
    """Return whether ``||v||`` is 1 within ``tol``."""
    return abs(norm(v) - 1.0) <= tol


def is_orthogonal(u: Array, v: Array, tol: float = 1e-10) -> bool:
    """Return whether ``<u|v>`` is 0 within ``tol``."""
    return abs(inner(u, v)) <= tol


def adjoint(a: Array) -> Array:
    """Return the conjugate transpose, written ``A†``."""
    return np.conjugate(_complex(a).T)


def is_unitary(u: Array, tol: float = 1e-10) -> bool:
    """Return whether ``U† U`` is the identity."""
    matrix = _square(u)
    product = adjoint(matrix) @ matrix
    identity = np.eye(matrix.shape[0], dtype=np.complex128)
    return bool(np.allclose(product, identity, atol=tol))


def is_hermitian(a: Array, tol: float = 1e-10) -> bool:
    """Return whether ``A†`` equals ``A``.

    A measurement observable is Hermitian. Its eigenvalues are then real.
    """
    matrix = _square(a)
    return bool(np.allclose(matrix, adjoint(matrix), atol=tol))


def tensor(a: Array, b: Array) -> Array:
    """Return the Kronecker product of two vectors or two matrices."""
    return np.kron(_complex(a), _complex(b))


def eigen(a: Array) -> tuple[Array, Array]:
    """Return eigenvalues and eigenvectors of a square matrix.

    The returned vectors are columns. Column ``k`` is an eigenvector for
    eigenvalue ``k``.
    """
    values, vectors = np.linalg.eig(_square(a))
    return values, vectors


def preserves_norm(u: Array, v: Array, tol: float = 1e-10) -> bool:
    """Return whether ``||U v||`` equals ``||v||``."""
    matrix = _square(u)
    vector = _vector(v)
    if matrix.shape[0] != vector.shape[0]:
        raise ValueError("matrix and vector sizes do not match")
    return abs(norm(matrix @ vector) - norm(vector)) <= tol
