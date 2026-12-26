# The time cost of limiting peak stirring speed

[17-page note](proof.pdf) · [Source](proof.md) · [Integer certificate](bounds.py) · [Clocks](clocks.py) · [Local routing](tiles.py) · [Selected technical checks](trace.jsonl)

An initially striped, binary passive scalar on the unit square torus is advected by smooth incompressible velocities up to, but not including, the final time. The energy budget is instantaneous and the scalar is required to converge weakly to zero. We ask for the leading delay from a pointwise speed cap $B$ on top of the unit root mean square speed budget.

The note gives an exact reduction of the **infimum** to a one-dimensional problem and bounds on the scaled delay for review. The uncapped starting point, including the optimal averaged path, is due to [B. Gebhard](https://arxiv.org/abs/2409.16886v1). The proof here uses thin moving layers followed by an infinite sequence of local color corrections. In particular, the argument addresses his smooth-approximation question. It gives neither an attaining smooth flow at the infimum nor a sharp delay constant.

![Two startup strategies and their cumulative costs](startup.png)

For each shape the larger of the energy and speed time requirements applies. Compare the final cumulative costs at $R=4$, where the modified shape rejoins the original. The plotted rates there use the left limit. Before this point the two paths generally have different spatial profiles at the same scaled width.

## How to verify

Use Python 3.12 with assertions enabled. The first two commands need only the standard library:

```sh
python3 -I bounds.py
python3 -I tiles.py
```

- `bounds.py` encloses the integral in Section 15 over a 2048 by 1024 grid, with exactly integrated weights and outward integer rounding. The coefficient for this particular path lies in (0.26250, 0.26495). The lower end of that interval is **not** a lower bound for the optimum.
- `tiles.py` checks the permutations for all 41,784 cases on 2 by 2, 2 by 3, 3 by 2 and 2 by 4 boards. It also tries 200 larger or random boards with a separate tree transfer test. It checks discrete steps, not a smooth numerical flow. See Sections 7–9 for the analytic construction, including control between grid times.

For numerical cross-checks and the illustration:

```sh
python -m pip install numpy==2.5.5 scipy==1.18.1 matplotlib==3.11.2
python clocks.py
python figure.py
```

The independent calculation in `clocks.py` starts with the shapes before differentiation, at five cap sizes. It differentiates in physical coordinates and computes separate velocities in the two colors. At the largest cap the discrepancy from the limiting energy clock on the sampled startup grid was below 4e-9. Numerical phase integration gives 0.26372265 for the trial delay. A coarse parameter search in the trace explored other amplitudes and cutoffs, with quadrature that need not resolve narrow changes of the active constraint. The final certificate uses a fixed amplitude 1/4 and cutoff 4 and needs no switch locations.

Build from this directory with Pandoc and TeX Live (including newtx and sourcesanspro):

```sh
pandoc proof.md -o proof.pdf -H layout.tex --pdf-engine=pdflatex -V geometry:margin=1.15in -V papersize:a4 -V fontsize=12pt -V colorlinks=true -V fontfamily=newtxtext
```

## Sources and scope

See Section 17. Additional comparisons: [Emerick and Bamieh](https://arxiv.org/abs/2504.01109) study optimal transport for mixing; [Gebhard and Kolumbán](https://arxiv.org/abs/2505.03278) consider a Rayleigh–Taylor problem. The latter was the citing work returned for Gebhard's energy-constrained paper in both OpenAlex and Semantic Scholar. We checked arXiv, Crossref, DataCite, OpenAlex, Semantic Scholar, Physics Commons and GitHub on 26 December 2026 for optimal stirring, energy and speed constraints, perfect mixing and related discrete rearrangements. Some broad searches were rate-limited. This is a dated search, not a guarantee of novelty.

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST) are equal proposers, including supervision and computing resources. Tools: OpenAI Codex (gpt-6.3-astra xhigh) for research, derivation, programming, verification and writing, Python, NumPy, SciPy, Matplotlib, Ruff, Pandoc, TeX Live, Poppler, ImageMagick, Git, GitHub CLI and curl. The trace has selected redacted tool summaries and output excerpts only. Text and data CC BY 4.0; code Apache-2.0.
