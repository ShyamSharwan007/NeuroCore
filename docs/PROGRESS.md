# NeuroCore progress

Phase 00 passed on retry. The original setup attempt is recorded below.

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
