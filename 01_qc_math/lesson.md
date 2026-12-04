# Complex linear algebra for quantum states

A quantum state in this curriculum is a column of complex numbers whose length is 1. A gate is a matrix that multiplies that column and keeps the length equal to 1. This chapter builds those two operations and nothing else. Qubits start in the next chapter.

The code is in `src/qc_math/ops.py`. The inner product here follows the physics convention: `inner(u, v)` means `<u|v>`, and the first vector is conjugated.

## Complex numbers

A complex number has the rectangular form `a + bj`. `a` is the real part and `b` is the imaginary part. `j` is the imaginary unit, and `j * j` is `-1`.

The conjugate flips the sign of the imaginary part. The conjugate of `3 + 4j` is `3 - 4j`.

The modulus is the distance from 0. For `3 + 4j` it is `sqrt(3² + 4²) = 5`.

```python
from qc_math import conjugate, modulus

conjugate(3 + 4j)  # 3 - 4j
modulus(3 + 4j)    # 5.0
```

## Vectors and normalization

A state vector is a one-dimensional NumPy array of complex numbers. Its norm is

```text
||v|| = sqrt(<v|v>)
```

A valid state has norm 1. `normalize` divides a nonzero vector by its norm. `normalize([3, 4])` is `[0.6, 0.8]`. The zero vector has no direction, so `normalize` rejects it.

```python
from qc_math import is_normalized, normalize

is_normalized(normalize([3, 4]))  # True
```

## Inner product and orthogonality

`<u|v>` multiplies matching entries of `u` and `v`, after conjugating `u`, then adds those products. Two vectors are orthogonal when the inner product is 0.

The computational basis vectors `[1, 0]` and `[0, 1]` are orthogonal. Their inner product is 0.

Conjugation matters. For `u = [1, 1j]`:

```text
<u|u> = 1*1 + (-1j)*(1j) = 1 + 1 = 2
```

`(-1j) * (1j)` is `1` because the first entry was conjugated. Without that conjugation the product would not be a reliable length.

```python
from qc_math import inner, is_orthogonal

inner([1, 0], [0, 1])  # 0
is_orthogonal([1, 0], [0, 1])  # True
inner([1, 1j], [1, 1j])  # 2
```

## Matrices and the adjoint

A matrix acts on a vector by ordinary multiplication, `M @ v` in NumPy. The adjoint `M†` is the conjugate transpose: transpose the matrix, then conjugate every entry.

```text
[[1, 1j],  †     [[1,  0],
 [0,  2]]    =    [-1j, 2]]
```

```python
from qc_math import adjoint

adjoint([[1, 1j], [0, 2]])
```

## Unitary matrices

A matrix `U` is unitary when `U† U` is the identity. Unitary matrices are the gates of the later chapters. They preserve the norm: if `||v|| = 1`, then `||U v|| = 1`.

The Hadamard matrix is unitary:

```text
H = (1 / sqrt(2)) * [[1,  1],
                     [1, -1]]
```

The diagonal matrix `diag(2, 1)` stretches a vector, so it is not unitary.

```python
from qc_math import is_unitary

hadamard = [[1, 1], [1, -1]] / sqrt(2)
is_unitary(hadamard)  # True
```

## Tensor product

Two systems are combined with the Kronecker product. For length-2 vectors the result has length 4:

```text
[a, b] ⊗ [c, d] = [a*c, a*d, b*c, b*d]
```

So `[1, 0] ⊗ [0, 1] = [0, 1, 0, 0]`. The same function combines matrices. The tensor product of two unitary matrices is unitary, which is why a gate on one qubit can be placed inside a larger register.

```python
from qc_math import tensor

tensor([1, 0], [0, 1])  # [0, 1, 0, 0]
```

## Eigenvalues

Multiplying an eigenvector by a matrix only scales it. The scale factor is the eigenvalue. `eigen` returns both. Column `k` of the vector matrix is an eigenvector for eigenvalue `k`.

A measurement observable is Hermitian: it equals its own adjoint. Hermitian matrices have real eigenvalues. Pauli Z is the example to read:

```text
Z = [[1,  0],
     [0, -1]]
```

Its eigenvalues are `+1` and `-1`. The eigenvector for `+1` is `[1, 0]`. The eigenvector for `-1` is `[0, 1]`. In the next chapter those two vectors are the outcomes of a measurement in the computational basis.

```python
from qc_math import eigen, is_hermitian

is_hermitian([[1, 0], [0, -1]])  # True
values, vectors = eigen([[1, 0], [0, -1]])
```

## Capstone

`exercises/capstone.py` is the completion check. Build a length-4 vector as a tensor product of two normalized length-2 vectors. Multiply it by a 4×4 unitary. Check that the norm is still 1. `preserves_norm` is the library function that performs that check.
