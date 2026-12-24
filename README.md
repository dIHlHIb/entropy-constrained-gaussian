# Convergence of optimal inputs for the entropy-constrained Gaussian channel

**dIHlHIb · 24 December 2026**  
[Paper](paper.pdf) · [LaTeX source](paper.tex) · [Exact checks](reproduce.py)

## Prior work and question

[Girish, Shamai and Telatar, Theorem 1 and the paragraph below it](https://arxiv.org/pdf/2601.09864#page=3) identify a discrete Gaussian that eventually beats each fixed competitor. The threshold may depend on the competitor. Their [ISIT talk, last slide](https://adwaygirish.github.io/files/talks/isit2026_ent-const-cap.pdf#page=53) asks what happens when the input is optimized separately at each signal-to-noise ratio. [Wu and Verdú](https://doi.org/10.1109/ALLERTON.2010.5706965) treated a fixed bound on the number of symbols. [Calmon, Polyanskiy and Wu, Eq. (18)](https://arxiv.org/pdf/1512.06429#page=8) give the interval contraction behind the proof.

## Result

For every fixed entropy budget $0<h<\infty$ in nats and a unit power bound on the real Gaussian channel, every sequence of optimizers converges to the prescribed discrete Gaussian as the signal-to-noise ratio $s$ tends to infinity. Convergence holds in distribution and in quadratic Wasserstein distance.

Write $d$ for the lattice spacing of this Gaussian. Theorem 1 gives the exact limit $-s^{-1}\log(h-C_h(s))\to d^2/8$. The same convergence of input laws holds for feasible inputs with mutual information $I_s$ satisfying $\liminf_{s\to\infty} -s^{-1}\log(h-I_s)\ge d^2/8$.

The proof controls residual entropy inside every sufficiently short interval. Bounding only the mass inside such intervals would allow tiny clusters to retain positive entropy.

## Reproduce the checks

From this directory, with Python 3.9 or later and only its standard library, run

```sh
python3 reproduce.py
```

The program checks 1,314 finite channel cases, 4,748 pairs on shifted grids, 5,670 variance comparisons and 6 examples of collapsing mass. It uses exact integer products for exponentiated entropies. No files, downloads or random seeds are needed. The finite channel serves as a test of the information inequality. The proof of the Gaussian limit is analytic.

## Limits and review

The theorem makes no claim about uniqueness at finite noise, convergence in total variation or convergence of the minimum spacing. A vanishing information gap alone is insufficient.

The published [ISIT record](https://doi.org/10.1109/ISIT62367.2026.11654123) was located. Its six-page text was unavailable for comparison with the public full version and talk. A search through 24 December 2026 found no earlier proof of this moving-input statement. Some citation queries were rate-limited and recent deposits may be missing from indexes. Priority remains uncertain.

The proofs, programs and text were produced with heavy use of AI systems. Independent AI reviews re-derived the main proof during the research. No human expert or journal has reviewed this work.

**Optional appendix.** An independent AI review also checked the [rate bound](rate.tex) for exact maximizers. To omit it, leave that file out of the build directory. The main proof and checks run unchanged. To rebuild the paper, run `pdflatex paper.tex` twice with a standard LaTeX installation.

## Citation and licenses

Use [CITATION.cff](CITATION.cff) for the paper or software. The code uses the MIT License and the original text uses CC BY 4.0. See [LICENSE](LICENSE).
