# Progress

Source of truth for a new chat, together with `.cursor/rules/learning-progress.mdc`. Update both when the step changes.

## Current step

Chapter 1, `01_qc_math`, is in progress. The learner studies `lesson.md` and finishes `exercises/capstone.py`. Chapter 2 does not start until that capstone passes and the chapter is marked done.

## Decisions that stay in force

- One folder per chapter, numbered `01_` to `14_` so the explorer matches study order. Python import names have no number.
- Learning files are written in English. Chat follows the language of the user's message.
- Before writing a chapter: agree on content, goals, and how we know it is finished.
- All of a chapter's materials live only in that folder.
- Chapters `01_qc_math` through `10_qc_shor` are a NumPy simulator. `11_qc_variational` through `14_qc_hardware` use Qiskit.
- In `qc_math`, `inner(u, v)` is the physics inner product `<u|v>`.
- The files are stored at https://github.com/tbenshalom/quantum-computing-learning. The local Python environment `01_qc_math/.venv` is not in that repository.

## Chapter 1 agreement

Goals:

- Read a normalized complex vector as a state.
- Check normalization, orthogonality, and unitarity in code.
- Build a tensor product of two vectors.

Done when:

- `tests/test_ops.py` passes.
- The learner builds a length-4 vector as a tensor product, multiplies it by a unitary, and checks that the norm stays 1.

## Log

- 2026-12-04: Created the 14-chapter curriculum and numbered the folders.
- 2026-12-04: Agreed chapter 1 topics, goals, and completion check. Wrote `lesson.md`, `src/qc_math/ops.py`, `tests/test_ops.py`, and a capstone stub. Installed `01_qc_math/.venv`. 9 tests passed (numpy 2.5.5, pytest 9.2.0, Python 3.13). Capstone left for the learner.
- 2026-12-04: Uploaded the project to https://github.com/tbenshalom/quantum-computing-learning. That repository was already public and empty.
