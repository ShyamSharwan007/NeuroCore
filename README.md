# NeuroCore

A CPU deep learning framework built from scratch in Python and NumPy. The goal is to trace an input through tensor operations, reverse-mode differentiation and a complete training step, then check the gradients against independent numerical estimates.

**Status** — Project setup. No training or benchmark results yet.

## Milestones

- [ ] Build tensors, broadcasting and reverse-mode automatic differentiation.
- [ ] Add layers, loss functions, SGD and Adam.
- [ ] Train a classifier and compare it with a linear baseline.
- [ ] Verify gradients, measure performance and document limitations.
- [ ] Extend the framework with causal self-attention and a small character-level language model.

## Development

Run these PowerShell commands from the project root. Create the environment
once with Python 3.12 (or use `py -3.11` for Python 3.11). Skip this step if
you already have a compatible local `.venv`.

```powershell
py -3.12 -m venv .venv
```

Install NeuroCore in editable mode with NumPy and the pytest development extra.
Using the environment's executable directly works without activation.

```powershell
.\.venv\Scripts\python.exe -m pip install -e ".[dev]"
.\.venv\Scripts\python.exe -c "import sys, neurocore; print(sys.executable); print(neurocore.__file__)"
```

Check that the paths end in `.venv\Scripts\python.exe` and
`src\neurocore\__init__.py` inside this checkout. A bare `python` command
may select another environment with its own copy of NeuroCore.

Run the import smoke test, then the full suite.

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests/test_import.py
.\.venv\Scripts\python.exe -m pytest -q
```

The [phase guide](docs/PHASES.md) lists implementation steps and verification checks. See the [progress log](docs/PROGRESS.md) for completed work.
