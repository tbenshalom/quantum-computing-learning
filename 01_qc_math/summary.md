# Chapter 1 concepts

Use this wording when explaining chapter 1. Each concept builds on the ones above it.

**Complex number** (מספר מרוכב). A number written as `a + bj`, with a real part (חלק ממשי) `a` and an imaginary part (חלק מדומה) `b`. Python uses `j` for the imaginary unit (יחידה מדומה). For example, `3 + 4j`.

**Conjugate** (צמוד). Flip the sign of the imaginary part of a complex number. The conjugate of `3 + 4j` is `3 - 4j`. A real number such as `3` stays `3`.

**Modulus** (מודולוס). The length of one complex number. The square of the modulus is the number multiplied by its conjugate: `conj(z) * z`. For `z = a + bj`,

```text
|a + bj| = sqrt( conj(a + bj) * (a + bj) ) = sqrt( (a - bj) * (a + bj) ) = sqrt(a² + b²)
```

`|3 + 4j| = sqrt( (3 - 4j) * (3 + 4j) ) = sqrt(9 + 16) = 5`. For `1j`, `conj(1j) * 1j = 1`, so the modulus is 1. The product `1j * 1j` is `-1`, and that product is not the squared modulus.

**Column** (עמודה). A vertical list of complex numbers. For example, `[3, 4]` and `[1, 1j]` are columns.

**Norm** (נורמה). The length of a whole column. Take the modulus of each entry, square those moduli, add them, and take the square root. Squaring a modulus is multiplication by the conjugate, so for `v = [e, f]` the norm is `sqrt( conj(e)*e + conj(f)*f )`. The norm of `[3, 4]` is `sqrt(3² + 4²) = 5`.

**Normalization** (נרמול). Divide every entry of a column by its norm. The resulting column has norm 1. `[3, 4]` becomes `[3/5, 4/5]`.

**Inner product** (מכפלה פנימית). Combine two columns into one complex number. Conjugate each entry of the first column, multiply it by the matching entry of the second, and add. For `u = [a, b]` and `v = [c, d]`,

```text
<u|v> = conj(a)*c + conj(b)*d
```

There is one product per position. `a` is paired only with `c`, and `b` is paired only with `d`.

**Orthogonal** (אורתוגונלי). Two columns are orthogonal when their inner product is 0.

**Matrix** (מטריצה). A rectangular array of complex numbers. For example, `[[1, 2j], [3 - 1j, 4]]`.

**Matrix multiplication** (כפל מטריצות). Build each entry of a product from one row of the left matrix and one column of the right matrix. It is not entry-by-entry multiplication. For two 2 by 2 matrices, the four entries are four separate row-column calculations:

```text
[ a  b ] [ e  f ]   =  [ a*e + b*g    a*f + b*h ]
[ c  d ] [ g  h ]      [ c*e + d*g    c*f + d*h ]
```

The top-left entry uses the first row `[a, b]` and the first column `[e, g]`. The top-right entry uses that same row and the second column `[f, h]`.

**Adjoint** (הצמדת מטריצה). Turn each row of a matrix into a column, then conjugate every entry. For

```text
M = [ a  b ]
    [ c  d ]
```

the first row `[a, b]` becomes the first column, and the second row `[c, d]` becomes the second column. After conjugation,

```text
M† = [ conj(a)  conj(c) ]
     [ conj(b)  conj(d) ]
```

**Unitary matrix** (מטריצה אוניטרית). A matrix `U` is unitary when the matrix product of its adjoint `U†` with the original `U` is the identity matrix (מטריצת היחידה). The adjoint is on the left and the original matrix is on the right: `U† U = [[1, 0], [0, 1]]`. Multiplying a column by a unitary matrix leaves that column's norm unchanged. For

```text
U = [ a  b ]
    [ c  d ]
```

the adjoint is

```text
U† = [ conj(a)  conj(c) ]
     [ conj(b)  conj(d) ]
```

and the matrix product that must equal the identity is

```text
[ conj(a)  conj(c) ] [ a  b ]   =  [ 1  0 ]
[ conj(b)  conj(d) ] [ c  d ]      [ 0  1 ]
```

**Tensor product** (מכפלה טנזורית). Build one longer column from two columns. Each entry of the first column multiplies the whole second column. `[1 + 1j, 2] ⊗ [1j, 3] = [-1 + 1j, 3 + 3j, 2j, 6]`.

The same rule combines matrices. Each entry of the first matrix multiplies the whole second matrix. Two 2 by 2 matrices produce one 4 by 4 matrix:

```text
[ a  b ]  ⊗  [ e  f ]  =  [ a*e  a*f  b*e  b*f ]
[ c  d ]     [ g  h ]     [ a*g  a*h  b*g  b*h ]
                          [ c*e  c*f  d*e  d*f ]
                          [ c*g  c*h  d*g  d*h ]
```

The top-left block is `a` times the second matrix. Beside it, `b` times that same matrix. The bottom row is `c` times the second matrix, then `d` times that same matrix.

**Eigenvector and eigenvalue** (וקטור עצמי וערך עצמי). An eigenvector is a column that a matrix only stretches. The eigenvalue is that stretch factor. In symbols,

```text
M v  =  λ v
```

`M` is the matrix. `v` is the column. `λ` is one number, the eigenvalue. The left side is the matrix product of `M` with `v`. The right side is that same column multiplied by `λ`. A matrix multiplies a column by combining each row with that column:

```text
[ a  b ] [ e ]   =  [ a*e + b*f ]
[ c  d ] [ f ]      [ c*e + d*f ]
```

Here `M` is `[[a, b], [c, d]]` and `v` is `[e, f]`. The column `v` is an eigenvector when this result equals `λ` times `v`. `[[0, 1], [1, 0]]` times `[1, 1]` equals `1 * [1, 1]`, so `λ` is 1.
