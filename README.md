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

The [phase guide](docs/PHASES.md) lists implementation steps and verification checks. See the [progress log](docs/PROGRESS.md) for completed work.
