# Progress

Source of truth for a new chat, together with `.cursor/rules/learning-progress.mdc`. Update both when the step changes.

## Current step

Chapter 2, `02_qc_state`, is in progress. The lesson, signatures, and tests are written. The learner implements `src/qc_state/state.py`, then `exercises/capstone.py`. Do not fill the function bodies or the two `None` lines.

In practice tasks, do not give the norm, the modulus, or the final result. Chapter 3 does not start until chapter 2 is done and its own content, goals, and completion check are agreed.

## Decisions that stay in force

- One folder per chapter, numbered `01_` to `14_` so the explorer matches study order. Python import names have no number.
- Learning files are written in English. Chat follows the language of the user's message.
- Before writing a chapter: agree on content, goals, and how we know it is finished.
- All of a chapter's materials live only in that folder.
- Chapters `01_qc_math` through `10_qc_shor` are a NumPy simulator. `11_qc_variational` through `14_qc_hardware` use Qiskit.
- In `qc_math`, `inner(u, v)` is the physics inner product `<u|v>`.
- In practice tasks, do not give the norm, the modulus, or the final number. The learner calculates those.
- From chapter 2 on, the learner implements the library functions, such as `normalize` and `tensor`. The lesson, signatures, and tests can be written ahead. The function bodies stay empty until the learner fills them in. Chapter 1's `ops.py` stays as already written.
- Chapter 1 explanations use `01_qc_math/summary.md`, including its wording, order, and examples.
- Chapter 2 explanations use `02_qc_state/summary.md`, including its wording, order, and examples.
- The files are stored at https://github.com/tbenshalom/quantum-computing-learning. The local Python environment `01_qc_math/.venv` is not in that repository.

## Chapter 1 agreement

Goals:

- Read a normalized complex vector as a state.
- Check normalization, orthogonality, and unitarity in code.
- Build a tensor product of two vectors.

Done when:

- `tests/test_ops.py` passes.
- The learner builds a length-4 vector as a tensor product, multiplies it by a unitary, and checks that the norm stays 1.

## Open review

Assigned 2026-12-05. Answers are not recorded here.

1. Conjugate of `2 - 5j`, and modulus of `6 + 8j`.
2. Conjugate of `-3j`, and modulus of `1 - 1j`.
3. Normalize `[6, 8]`.
4. Normalize `[1, 1j]`.
5. `<u|v>` for `u = [1, 2j]`, `v = [2j, 1]`.
6. `<u|v>` for `u = [1, -1]`, `v = [1, 1]`.
7. Adjoint of `[[2, -1j], [4, 3+2j]]`.
8. Adjoint of `[[0, 5], [1j, -2]]`.
9. `U† U` for `[[1, 0], [0, 1j]]`.
10. `U† U` for `[[2, 0], [0, 1]]`.
11. `[1, 2] ⊗ [3, 4]`.
12. `[1j, 1] ⊗ [2, -1j]`.
13. `[[4, 0], [0, -2]]` times `[1, 0]` and times `[0, 1]`, with each scale factor.
14. `[[1, 1], [1, 1]]` times `[1, 1]` and times `[1, -1]`, with each scale factor.

## Log

- 2026-12-04: Created the 14-chapter curriculum and numbered the folders.
- 2026-12-04: Agreed chapter 1 topics, goals, and completion check. Wrote `lesson.md`, `src/qc_math/ops.py`, `tests/test_ops.py`, and a capstone stub. Installed `01_qc_math/.venv`. 9 tests passed (numpy 2.5.5, pytest 9.2.0, Python 3.13). Capstone left for the learner.
- 2026-12-04: Uploaded the project to https://github.com/tbenshalom/quantum-computing-learning. That repository was already public and empty.
- 2026-12-04: The learner normalized `[3, 4]` to `[3/5, 4/5]` and showed the norm is 1. Asked that later tasks leave the norm, the modulus, and the final result for them to calculate.
- 2026-12-04: Both assigned inner products were `0`. The adjoint `[[-2j, 5], [1-1j, 3j]]` was correct.
- 2026-12-04: The learner recomputed `U† U` and got the identity, so `U` is unitary. Stopped on this open tensor product: `[1+1j, 2] ⊗ [1j, 3]`.
- 2026-12-05: The tensor product was corrected to `[-1+1j, 3+3j, 2j, 6]`.
- 2026-12-05: Eigenvalues were correct, with scale factors `1` and `-1`.
- 2026-12-05: Before the capstone, a review of two exercises per chapter topic was assigned.
- 2026-12-05: Saved the agreed chapter 1 concept summary in `01_qc_math/summary.md`. Later explanations of this chapter use that file.
- 2026-12-05: Review exercises 1–14 are correct. Exercise 14 gave eigenvalues `2` and `0`. The capstone file is the open task.
- 2026-12-05: From chapter 2 on, the learner implements the library functions. Function bodies are left empty.
- 2026-12-05: The capstone passed. `state` is `tensor(left, right)` and `gate` is `tensor(hadamard, hadamard)`. Chapter 1 is done.
- 2026-12-05: Agreed chapter 2 topics, goals, and completion check. Wrote `lesson.md`, `summary.md`, function signatures in `src/qc_state/state.py`, `tests/test_state.py`, and a capstone stub. Function bodies left for the learner.
