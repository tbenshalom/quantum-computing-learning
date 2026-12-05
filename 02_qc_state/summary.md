# Chapter 2 concepts

Use this wording when explaining chapter 2. Each concept builds on chapter 1 and on the ones above it. A column's length is its norm.

**Computational basis** (the outcomes `|0>` and `|1>`). `|0>` is the column `[1, 0]`. `|1>` is the column `[0, 1]`. The first outcome is certain in `|0>`. The second outcome is certain in `|1>`.

**Qubit**. A column of two complex entries whose norm is 1. `|0>` and `|1>` are qubits. A column of any other number of entries is not a qubit.

**Amplitude**. One entry of a state column. It is a complex number, and it belongs to one outcome.

**Born rule**. The probability of an outcome is the squared modulus of its amplitude. For an entry `z`,

```text
|z|² = conj(z) * z
```

For `|0> = [1, 0]` the probabilities are `[1, 0]`. For a state, the probabilities sum to 1.

**Global phase**. One complex number `c` of modulus 1, multiplying every entry. If `v = [a, b]`, the phased column is `[c*a, c*b]`. The probabilities stay the same. `1j * [1, 0]` is `[1j, 0]`, and both entries still give probabilities `1` and `0`.

**Relative phase**. A phase difference between entries. These two columns have the same probabilities and are not a global phase apart:

```text
[1,  1] / sqrt(2)
[1, -1] / sqrt(2)
```

The second entry changes sign. No single factor of modulus 1 turns the first column into the second.

**Register**. One column for several qubits. `n` qubits use `2^n` entries. Two qubits use four entries. The column is the state of the combined system.

**Basis state of a register**. A column with a single `1` and every other entry `0`. The bit string is read left to right, and the index of the `1` is the integer value of that string:

```text
|00> = [1, 0, 0, 0]
|01> = [0, 1, 0, 0]
|10> = [0, 0, 1, 0]
|11> = [0, 0, 0, 1]
```
