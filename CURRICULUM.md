# Quantum software curriculum

Current step: chapter 1 (`01_qc_math`) is in progress. The learner reads `01_qc_math/lesson.md` and finishes `01_qc_math/exercises/capstone.py`. Details and the decision log are in `PROGRESS.md`.

A working software developer learns quantum programming by building one library per chapter. Lessons, exercises, and code for a chapter live only in that chapter's directory. Everything in those directories is written in English.

Before a chapter starts, agree in chat on its content, goals, and completion check. Do not fill in a chapter before that agreement.

## Order

Chapters 1–10 are a small statevector simulator written with NumPy. Each library imports only earlier libraries. Chapters 11–14 use Qiskit.

| # | Folder | Subject | Status |
|---|---|---|---|
| 1 | `01_qc_math` | Complex vectors, unitary matrices, tensor products | in progress |
| 2 | `02_qc_state` | Qubit and register statevectors | not started |
| 3 | `03_qc_gates` | Single-qubit and two-qubit gates | not started |
| 4 | `04_qc_circuit` | Circuits, probabilities, and shots | not started |
| 5 | `05_qc_entanglement` | Bell states and partial measurement | not started |
| 6 | `06_qc_protocols` | Teleportation and superdense coding | not started |
| 7 | `07_qc_oracles` | Deutsch and Deutsch–Jozsa | not started |
| 8 | `08_qc_grover` | Grover search | not started |
| 9 | `09_qc_fourier` | Quantum Fourier transform and phase estimation | not started |
| 10 | `10_qc_shor` | Period finding and factoring | not started |
| 11 | `11_qc_variational` | Parameterized circuits and expectation values | not started |
| 12 | `12_qc_vqe` | Variational quantum eigensolver | not started |
| 13 | `13_qc_qaoa` | QAOA on MaxCut | not started |
| 14 | `14_qc_hardware` | Noise, transpilation, and hardware | not started |

Topic lists for each chapter are in that library's `README.md`.
