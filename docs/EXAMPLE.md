# NeuroCore P02 - Why gradients add
#neurocore #phase02

## What changed and why
When an input reaches the answer through several paths, each path has a say in the final derivative. We add those contributions.

## Learn in this order
- [[Derivative]] tells us how sensitive an output is to an input.
- [[Chain rule]] connects slopes along one path.
- [[Gradient accumulation]] adds contributions from different paths.

## Trace it by hand
Take $y=x^2+x$ at $x=3$. The forward pass gives $9+3=12$.
The product uses $x$ twice. Each use contributes $3$.
The extra $+x$ contributes $1$. So $dy/dx=3+3+1=7$.

```python
x = 3.0
y = x * x + x
dy_dx = x + x + 1
```

## Verify it
- Expected output is 12 and the expected derivative is 7.
- A check at one value cannot establish correctness for every graph.

## Interview practice
**Why add gradients?** Assigning the last one would erase earlier paths.
**Try it yourself.** Trace $y=(x+1)^2+x$ at $x=2$.
- [ ] I can identify all the paths without looking at the answer.
- [ ] I can explain why visiting one node once still allows several contributions.
