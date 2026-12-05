# Qubit and register statevectors

Chapter 1 built columns, norms, and tensor products. This chapter uses those columns as states of quantum systems. A qubit is one system with two outcomes. A register is several qubits described by one column. Gates stay in the next chapter.

The functions you write are in `src/qc_state/state.py`. Their bodies raise `NotImplementedError` until you replace them. Use `qc_math` for the norm, the modulus, the inner product, and the tensor product. The checks are in `tests/test_state.py`.

## 1. The computational basis

A qubit has two outcomes. The column that makes the first outcome certain is called `|0>`:

```text
|0> = [1, 0]
```

The column that makes the second outcome certain is called `|1>`:

```text
|1> = [0, 1]
```

These two columns are the computational basis. Each has norm 1, so each is a state. Their inner product is 0, so they are orthogonal. `ket0` returns `|0>`. `ket1` returns `|1>`.

## 2. A qubit

A qubit is a column of two complex entries whose norm is 1. `|0>` and `|1>` are qubits. So is any other normalized column of two entries, such as `normalize([1, 1j])` from `qc_math`.

`is_qubit` returns true only for that shape and that norm. A column of four entries can be a register state. It is not a qubit. A column of two entries whose norm is not 1 is not a state, so it is not a qubit.

## 3. Amplitudes and the Born rule

Each entry is the amplitude of one outcome. The probability of that outcome is the square of the modulus of the amplitude. For an entry `z`,

```text
probability = conj(z) * z = |z|²
```

`probabilities` returns those squares, one per entry. For `|0>` the result is `[1, 0]`. For `|1>` the result is `[0, 1]`.

If the column is a state, the norm is 1, so the probabilities sum to 1. `probabilities` still returns a square for each entry when the column is not a state. Those squares then do not sum to 1.

## 4. Global phase and relative phase

Multiply every entry of a state by the same complex number `c` whose modulus is 1. The new column is still a state. Every probability stays the same, because `|c * z| = |z|`. That factor `c` is a global phase. `1j * |0>` is `[1j, 0]`. It is the same state as `|0>` for every later probability calculation.

`same_probabilities` compares the probability columns. `global_phase_equivalent` is stricter: one column must be the other column multiplied by a single number of modulus 1.

A relative phase is a difference between entries, not a factor shared by the whole column. These two states have the same probabilities and are not a global phase apart:

```text
[1,  1] / sqrt(2)
[1, -1] / sqrt(2)
```

The minus sign sits on the second entry only. The probabilities are equal. The columns are not multiples of each other by one number of modulus 1.

## 5. A register

One column describes several qubits. The number of entries is `2` raised to the number of qubits. Two qubits have four entries. Three qubits have eight. The column is one state of the combined system, built with the tensor product from chapter 1.

The computational basis of two qubits is four columns. Read the bit string from left to right. The left bit is the first qubit. The index of the `1` is the integer value of that bit string:

```text
|00> = [1, 0, 0, 0]
|01> = [0, 1, 0, 0]
|10> = [0, 0, 1, 0]
|11> = [0, 0, 0, 1]
```

`basis_state("10")` returns `|10>`. `basis_state("0")` returns `|0>`. A string that is empty, or that contains a character other than `0` or `1`, is rejected.

A general two-qubit state can be a tensor product of two qubit columns. Each entry of the result is the amplitude of one pair of outcomes, in the same order as `|00>`, `|01>`, `|10>`, and `|11>`.

## 6. What to implement

Replace the body of each function in `src/qc_state/state.py`.

1. `ket0` and `ket1` return the two basis columns.
2. `is_qubit` checks the number of entries and the norm.
3. `probabilities` returns the squared modulus of each entry.
4. `same_probabilities` compares those squares.
5. `global_phase_equivalent` checks for one shared factor of modulus 1.
6. `basis_state` builds the column for a bit string.

From this directory:

```bash
python -m venv .venv
.venv\Scripts\python -m pip install -e ../01_qc_math
.venv\Scripts\python -m pip install -e ".[dev]"
.venv\Scripts\python -m pytest
```

## 7. Exercises

Work these before the capstone. The checks in `tests/test_state.py` are separate.

1. Write `|0>` and `|1>` as columns. Compute their inner product with `qc_math.inner`.
2. Decide which of these columns are qubits: `[1, 0]`, `[1, 1]`, `[1j, 0]`, `[1, 0, 0]`.
3. For a column `[a, b]`, write the probability of each outcome in terms of `a` and `b`.
4. Give a column that has the same probabilities as `|0>` and is not equal to `|0>`.
5. Take `[1, 1] / sqrt(2)` and `[1, -1] / sqrt(2)`. Compare their probabilities. Decide whether one is a global phase times the other.
6. Write the four basis columns of two qubits. Say which entry is 1 in `|10>`.

## 8. Capstone

`exercises/capstone.py` is the completion check. Build a four-entry column as a tensor product of two normalized two-entry columns. Multiply it by a global phase. Check that the four probabilities are unchanged.
