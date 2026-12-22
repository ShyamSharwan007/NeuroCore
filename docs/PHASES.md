# NeuroCore phase prompts

The master prompt lives in AGENTS.md. Paste one numbered prompt at a time. The study question is for you. Keep all staging and commits manual.

## Start in VS Code

Read AGENTS.md, docs/PHASES.md and docs/PROGRESS.md. Run Phase 00 only. Return the Obsidian note and stop. Leave all Git changes to me.

## Phase 00 - Set up the Windows workspace

~~~text
Follow AGENTS.md. Run Phase 00 only. Check the project root, Git status and available Python interpreters. Reuse a compatible local .venv or create one with Python 3.11 or 3.12. Use its python.exe directly. If prerequisites are missing, explain the smallest fix and stop. Set up pyproject.toml, src/neurocore, tests and examples. Install the local package in editable mode with NumPy and a pytest development extra inside .venv. Keep the starter instructions. Update README with PowerShell setup and test commands. Add an import smoke test. Do not implement Tensor yet.

Print the interpreter path, package source path and installed versions. Run the smoke test from the project root. Explain why a local import could accidentally use a different installation. Return the Obsidian note and stop.
~~~

**Check yourself**  Can I explain what the virtual environment isolates and why we use an editable install?

## Phase 01 - Build tensors and forward operations

~~~text
Follow AGENTS.md. Run Phase 01 only. Implement a small Tensor wrapper for float64 NumPy arrays. Define scalar and array construction, shape, ndim, dtype, a useful repr and a clear data ownership policy. Implement addition, subtraction, multiplication, division, negation, reflected scalar operations and matrix multiplication for rank two or higher. Use NumPy broadcasting. Explain the difference between elementwise and matrix multiplication. Leave gradients for the next phase.

Compare values and exact shapes with NumPy for scalars, a batch plus a bias, rectangular matrix products and a batched product. Test incompatible shapes and operand order. Show one worked example with two rows. Return the Obsidian note and stop.
~~~

**Check yourself**  If X has shape (4, 3), W is (3, 2) and b is (2,), what shape is X @ W + b?

## Phase 02 - Build reverse-mode autograd

~~~text
Follow AGENTS.md. Run Phase 02 only. Extend Tensor with requires_grad, parent links, local backward rules, deterministic topological traversal and backward(). Start with same-shape arithmetic and scalar expressions. Accumulate gradients at shared inputs. Document how gradients are cleared and how repeated calls behave. Keep constant inputs free of gradients. Reject unsupported differentiable operations explicitly until Phase 03. Explain the chain rule before showing the traversal.

For x = 3 and y = x*x + x, check y = 12 and dy/dx = 7. Cover a branched graph, frozen inputs, gradient reset and non-scalar output handling. Compare at least one derivative to a central finite difference. Return the Obsidian note and stop.
~~~

**Check yourself**  Why does assigning a gradient instead of adding it lose information when a variable appears twice?

## Phase 03 - Make gradients work across shapes

~~~text
Follow AGENTS.md. Run Phase 03 only. Implement gradients for broadcast arithmetic, batched matmul, sum, mean, reshape, transpose and slicing. Handle negative axes, tuples of axes and keepdims. Reverse broadcasting by reducing added axes and axes expanded from size one. Swap only the last two dimensions in batched matrix rules. Support a supplied upstream gradient matching a non-scalar output. Accumulate repeated indices correctly. Write a reusable float64 central-difference checker for scalar objectives.

Verify every new rule on small fixed arrays. Include a shared bias, a broadcast batch, repeated indices and a multi-axis reduction. Report analytic versus numerical gradients and justify the absolute and relative tolerances. Return the Obsidian note and stop.
~~~

**Check yourself**  For four rows sharing one bias, why does the backward pass sum four contributions?

## Phase 04 - Create layers and stable losses

~~~text
Follow AGENTS.md. Run Phase 04 only. Build Parameter, Module, recursive parameter discovery without duplicates, Linear, ReLU, Tanh and Sequential. Add differentiable exp and log and implement stable softmax and mean cross-entropy from logits. Use a documented stable log-sum-exp shift. Keep class indices as integers. Add mean squared error. Explain why subtracting the row maximum leaves softmax unchanged. Derive one small forward pass and its shapes.

Check parameter counts, shapes and gradient propagation through two layers. Test extreme finite logits, identical logits and incorrect targets. Compare smooth derivatives numerically, away from the ReLU kink. Two equal logits should give a loss near ln(2). Return the Obsidian note and stop.
~~~

**Check yourself**  Why can applying softmax twice give the wrong cross-entropy result?

## Phase 05 - Implement optimizers and a training step

~~~text
Follow AGENTS.md. Run Phase 05 only. Implement SGD, optional momentum and Adam with per-parameter state, bias correction and an explicit step counter. Keep updates outside the computation graph. Define zero_grad and a consistent treatment of missing gradients. Build a tiny training example that clears gradients, computes loss, calls backward and updates parameters. Explain the order and the effect of the learning rate. Keep the full classification experiment for Phase 06.

Hand-check the first two updates for a scalar with known gradients. Check separate states, skipped parameters and graph isolation. On a fixed small quadratic, confirm loss decreases with a sensible step size. Show what happens if gradients are left uncleared. Return the Obsidian note and stop.
~~~

**Check yourself**  What do the two moving averages in Adam track, and why correct their initial bias?

## Phase 06 - Train a small classifier from scratch

~~~text
Follow AGENTS.md. Run Phase 06 only. Generate a reproducible noisy two-moons dataset locally using NumPy. Split before preprocessing. Fit normalization on the training split only. Train a small multilayer perceptron with mini-batches using our own engine. Compare with a linear classifier on the same split. Choose settings on validation data and evaluate the fixed choice on held-out test data. Keep the run CPU-friendly. Record seeds, data sizes, parameter counts, loss, accuracy and elapsed time. Save generated artifacts under ignored paths.

Overfit a tiny fixed batch first, then run the experiment. Check split separation and repeatability. Show actual metrics for both models, explain a failure case and report whether the nonlinear model helped. Do not tune on the test set. Return the Obsidian note and stop.
~~~

**Check yourself**  How would I tell a broken backward pass apart from a learning rate that is too large?

## Phase 07 - Verify and document version 1

~~~text
Follow AGENTS.md. Run Phase 07 only. Audit Phases 00 to 06. Add a reproducible check for a tiny network against central differences. If PyTorch is available, compare the same float64 weights, inputs, logits, mean loss and gradients against a reference model. Otherwise record the skipped comparison and provide an optional command. Keep PyTorch outside the runtime dependencies. Benchmark a small forward and backward pass with warm-up and repeated timings. Document setup, architecture, example commands, limitations and observed results in README.

Run the full suite and the demo. Report errors, tolerances, hardware context and median timing. Separate skipped checks from passes. Give a 60-second explanation and two resume bullets supported by the log. Treat this as the version 1 milestone. Return the Obsidian note and stop.
~~~

**Check yourself**  Can I trace one training batch from input to parameter update and justify every number on my resume?

## Phase 08 - Prepare text and embeddings

~~~text
Follow AGENTS.md. Run Phase 08 only. Start the optional tiny GPT extension. Use a small original local text fixture with repeated patterns. Split the raw text before generating windows and fit the character vocabulary on training text only. Define an unknown character policy. Implement encode, decode, next-character batches, token embeddings and learned positional embeddings using our engine. Explain batch size B, context length T, vocabulary size V and model width C with actual small values.

Test round trips on known text, unknown characters, shifted targets, split boundaries and repeated token gradient accumulation. Show tokens of shape (B, T) becoming embeddings of shape (B, T, C). Return the Obsidian note and stop.
~~~

**Check yourself**  How can splitting overlapping windows after window creation leak validation text into the training set?

## Phase 09 - Build causal self-attention

~~~text
Follow AGENTS.md. Run Phase 09 only. Implement query, key and value projections, head splitting, scaled dot-product attention, a causal mask, stable row softmax, head merging and an output projection. Use only our differentiable operations for trainable paths. Add any missing primitive with its backward rule and a test first. Require width divisible by head count. Trace one sequence of length three and show which keys each query may see.

Check attention rows sum to one and masked weights are zero. Change a future token and confirm earlier outputs are unchanged. Verify gradients on a tiny smooth example. Check finite outputs and the invalid head-count case. Return the Obsidian note and stop.
~~~

**Check yourself**  Why divide by the square root of the head dimension, and where does the causal mask go?

## Phase 10 - Assemble the decoder

~~~text
Follow AGENTS.md. Run Phase 10 only. Implement LayerNorm over the final feature axis with epsilon, trainable gain and bias. Add a two-layer feed-forward network, residual paths, a pre-normalized decoder block and a final vocabulary projection. Start with one block, two heads, width 32 and context 16. Keep dropout off for deterministic tests. Compute next-token cross-entropy by flattening the batch and time axes consistently. Document every shape and parameter count.

Check output shape (B, T, V), finite gradients on a constant input, parameter discovery and model-level causality. Numerically check LayerNorm and selected block parameters. Confirm that a tiny fixed batch can be memorized before proceeding. Return the Obsidian note and stop.
~~~

**Check yourself**  How does a residual connection change the path a gradient can follow?

## Phase 11 - Train, sample and explain the tiny GPT

~~~text
Follow AGENTS.md. Run Phase 11 only. Run a short CPU training experiment on the Phase 08 fixture. Log the exact command, seed, split sizes, configuration, token count, runtime, training and validation losses. Compute perplexity from mean token loss in natural logs. Compare with a uniform vocabulary baseline and explain what this tiny dataset can establish. Implement seeded sampling with positive temperature, context cropping and a greedy option. Save and reload weights plus model and vocabulary metadata without pickle.

Check identical logits after reloading, repeatable greedy generation and valid token IDs. Run the full suite. Present a short actual sample, limitations, a project diagram in words and an evidence-based resume update. Stop. Leave packaging, BPE and KV caching for a later decision. Return the Obsidian note and stop.
~~~

**Check yourself**  Why can training loss fall while validation perplexity rises? What would a better evaluation need?

# Help between phases

## Resume in a fresh chat

Read AGENTS.md, docs/PHASES.md and docs/PROGRESS.md. Inspect the current files and read-only Git status. Tell me what has passed, what is unverified and which phase comes next. Do not edit anything. Wait for my explicit phase request.

## Fix a failed check

Stay in the current phase. Reproduce the failure below, explain its cause with a small example and make the smallest correct repair. Preserve my edits. Run the focused test and full suite. Update the progress log and return a corrected Obsidian note. Stop. I will paste the error below.

## Explain a confusing function

Stay in teaching mode. Make no file changes. Walk through the function I name below using tiny values. Explain the inputs, shapes and each important line. Show one common mistake and its consequence. Ask me to trace a second example, then wait for my answer.

## Practise an interview

Use the latest completed phase and act as my technical interviewer. Make no edits. Ask one question at a time. Cover the math, one code path, an edge case, a test and a design trade-off. Let me answer before giving feedback. Finish with a short Obsidian revision list based on my mistakes.

## Review before I commit

Review the current phase without changing files or Git state. Include untracked files in the review. Flag correctness bugs, missing tests, generated artifacts and unsupported README claims. Tell me which files to inspect and suggest one commit message as plain text. I will do all staging and commits.
