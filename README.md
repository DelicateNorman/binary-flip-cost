# The cost of an almost perfect binary flip

The [research note](proof.pdf) addresses one-lag prediction in autonomous stationary finite-state Markov models. Given mean entropy budget S over the delay, minimize the probability that the two binary outputs agree. We propose the sharp leading term 2/√(πS) and ask whether the largest improvement over it is O(S^(−3/2)).

![Opposite readouts and the scaled improvements for six finite chains](flip.png)

## Reproduce

Run from this directory

```sh
sh run.sh > results.txt
diff -u output.txt results.txt
```

Tested with Python 3.12.3, python-flint 0.9.0, mpmath 1.3.0, NumPy 2.5.5, SciPy 1.18.1. The six finite ring enclosures are rigorous conditional on the Fourier formula and tail estimate in Section 11. Last-place printing of ball radii can vary across systems.

- [ring.py](ring.py) uses ball arithmetic on the finite ring Fourier sum with the stated analytic tail. The rows in [examples.json](examples.json) are [S, v, m, K, lower, upper]. S, v, lower and upper are positive rational strings. The number of sites is 2m and K is the frequency cutoff. Lower and upper bound S^(3/2) times the improvement over 2/√(πS) strictly. Check another file with `python3 -B ring.py other.json`.
- [controls.py](controls.py) challenges the record format and numerical comparisons.
- [independent.py](independent.py) computes the smallest example by the distribution of the displacement, compares a separate set of small rings to matrix exponentials, and checks derivatives of the time-dependent concave function.
- [budget.py](budget.py) uses an alternative characteristic function and Owen's T function. It compares 12 examples of the integrated budget identity and tests the split edge estimates. These checks use floating point and supplement the analytical proof.
- [figure.py](figure.py) draws the example with Matplotlib 3.11.2. The left diagram is schematic. Compile [proof.tex](proof.tex) with latexmk and TeX Live including newtx.

The code checks examples and identities. The all-network proof requires analytical review. See the [audit](audit.md), [development record](log.md) and [selected actions](actions.jsonl).

## Credit and reuse

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST) contributed equally as proposers, 50% each, including supervision and computing resources. OpenAI Codex (gpt-6.3-astra high) assisted with research, derivations, computation, verification, graphics and writing.

Original text, data and figures are licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Code is licensed under [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0).
