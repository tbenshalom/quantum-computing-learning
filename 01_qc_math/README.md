# 01_qc_math

Status: done

Complex linear algebra for quantum states and gates. NumPy only. No qubits yet. The folder is numbered so it sorts first. The Python package inside it is still imported as `qc_math`. Explanations of this chapter use `summary.md`.

## Goals

- Read a normalized complex vector as a state.
- Check normalization, orthogonality, and unitarity in code.
- Build a tensor product of two vectors.

## Topics

- Complex numbers: rectangular form, conjugate, modulus
- Complex vectors and normalization
- Inner product and orthogonality
- Matrix multiplication and the adjoint
- Unitary matrices
- Tensor (Kronecker) product
- Eigenvalues and eigenvectors, enough to read a measurement operator

## How to study

1. Read `lesson.md`.
2. Read `src/qc_math/ops.py` and match each function to the lesson.
3. From this directory, install the chapter and run the tests:

```bash
python -m venv .venv
.venv\Scripts\python -m pip install -e ".[dev]"
.venv\Scripts\python -m pytest
```

4. Do `exercises/capstone.py` yourself. The chapter is finished when that script runs and the library tests pass.

## Done when

- The functions in `src/qc_math/ops.py` pass `tests/test_ops.py`.
- You build a length-4 vector as a tensor product, multiply it by a unitary matrix, and check that the norm stays 1.
