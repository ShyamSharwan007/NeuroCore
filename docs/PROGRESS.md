# NeuroCore progress

Phase 01 passed. The original setup attempts are recorded below.

Append one short entry per attempt. Keep prior results when retrying.

- Phase and status (passed, partial or blocked)
- Files and decisions
- Exact checks, environment, seed and observed results
- Skips or blockers
- What I should explain before continuing

## Phase 00 - Blocked (2026-12-23)

- `Get-Location` confirmed the NeuroCore root. `git status --short --branch` showed a clean `main...origin/main`. `Test-Path .venv` returned False.
- `Get-Command py,python,python3 -All` found the Windows launcher and Anaconda. `py -0p` initially failed in the sandbox, then listed only 3.14 and 3.13 on retry. `python -c "import sys; print(sys.executable,sys.version)"` reported Anaconda 3.13.9. `Get-Command python3.11,python3.12,uv -ErrorAction SilentlyContinue` found none. `conda env list` showed base and another project's environment.
- Only this log changed. Setup, editable installation, package checks, smoke test and full suite skipped. No randomness or numerical comparisons.
- Make Python 3.12 or 3.11 available to the launcher before retrying. Explain how the interpreter selects installed packages and how to check the imported source path.

## Phase 00 - Passed on retry (2026-12-23)

- `Get-Location`, `git status --short --branch`, `Get-ChildItem -Force -Name` and `py -0p` confirmed the project root, only the prior progress edit, no local environment and Python 3.12 available alongside 3.13 and 3.14.
- Added `pyproject.toml`, `src/neurocore/__init__.py`, `tests/test_import.py` and `examples/README.md`. Updated `README.md` and this log. No Tensor code.
- Ran `py -3.12 -m venv .venv`. From the root, used ` .\.venv\Scripts\python.exe ` for each command below. The install succeeded with network access after WinError 10013.

```powershell
.\.venv\Scripts\python.exe -m pip install -e ".[dev]"
.\.venv\Scripts\python.exe -c "import sys, neurocore, numpy, pytest; print(sys.executable); print(neurocore.__file__); print(sys.version)"
.\.venv\Scripts\python.exe -m pip list
.\.venv\Scripts\python.exe -m pip check
.\.venv\Scripts\python.exe -m pytest -q tests/test_import.py
.\.venv\Scripts\python.exe -m pytest -q
```

- Verified Python 3.12.10 in `.venv`, editable NeuroCore 0.1.0 from `src/neurocore/__init__.py`, NumPy 2.5.5, pytest 9.2.0 and pip 25.0.1. No broken requirements. Smoke test 1 passed (0.03s), full suite 1 passed (0.02s).
- No skips or remaining blockers. Exact path equality needs no seed or tolerance. Explain how the interpreter selects dependencies and how an editable install points to local source.

## Phase 01 - Passed (2026-12-23)

- Added `src/neurocore/tensor.py` and `tests/test_tensor.py`. Exported Tensor in `src/neurocore/__init__.py`. Each tensor owns a writable float64 copy. Arithmetic broadcasts, and both operands of `@` must have rank at least two.
- Local Python 3.12.10 and NumPy 2.5.5. From the project root, the prerequisite passed (1 test), focused suite passed (24 tests, 0.33s) and full suite passed (25 tests, 0.30s). Example returned `[[14., 25.], [20., 31.]]` with shape (2, 2).

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests/test_import.py
.\.venv\Scripts\python.exe -m pytest -q tests/test_tensor.py
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe -c "from neurocore import Tensor; x=Tensor([[1,2,3],[4,5,6]]); w=Tensor([[1,0],[0,1],[1,1]]); print(x @ w + Tensor([10,20]))"
```

- Fixed inputs require no seed. Compare exact shapes and values because the reference uses the same float64 NumPy operations in the same order. No skips or blockers. Explain bias broadcasting, reflected division and how `*` differs from `@`. Gradients remain out of scope.
