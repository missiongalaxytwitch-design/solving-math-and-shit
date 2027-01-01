# solving-math-and-shit
solving maths

## The Collatz notebook

**Open · 31 December 2026** &nbsp; | &nbsp; [Research log](collatz/LOG.md) · [Reading notes](collatz/SOURCES.md) · [Commit history](https://github.com/missiongalaxytwitch-design/solving-math-and-shit/commits/main/)

Take a positive integer. Halve it if it is even. If it is odd, triple it and add one. Does every starting value eventually reach 1?

This public notebook follows a search for a proof or a counterexample. The first research checkpoint is **31 March 2027**. No resolution is claimed.

### What we are working on

* **Merging orbits.** A least counterexample could never share a later value with a smaller start. How much work can it take to certify such a meeting?
* **Density.** Recent work on predecessors links a single exception to a positive proportion of exceptions. The missing step is to prove that the proportion reaching **exactly 1** approaches one along some sequence of cutoffs.
* **Failure modes.** A proof has to exclude both a second positive cycle and an orbit escaping to infinity. Evidence against only one leaves the other open.

### How to read this project

Dated entries distinguish arguments developed here, results borrowed from other authors, finite experiments and unresolved questions. A calculation is evidence only over its declared range. A formalization reported by another project is labelled separately from a build replayed here. Corrections belong in the public history.

Research and writing are AI-assisted with OpenAI Codex. The purpose of publishing intermediate work is to make every claim checkable, including the ones that fail.
