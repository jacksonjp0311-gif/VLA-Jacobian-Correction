# VLA Jacobian Correction

**Independent mathematical audit of Proposition 2 in Variational Linear Attention**  
James Paul Jackson · v1.0.0 · 2026-12-01

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![arXiv](https://img.shields.io/badge/arXiv-2605.11196-b31b1b.svg)](https://arxiv.org/abs/2605.11196)

> Proposition 2 of Pandey & Singh (arXiv:2605.11196v1) asserts that the recurrence Jacobian \( J = I - a k^\top \) has spectral norm exactly 1 for every pair of unit vectors. The assertion is false. An explicit counterexample is given below; the exact spectral norm is supplied by a 2015 theorem of Wadenbäck.

## Concise Statement

For unit vectors \( a,k \in \mathbb{R}^d \) (\( d \ge 2 \)) with alignment \( c = a^\top k \),
\[
\|I - a k^\top\|_2^2 = \frac{3 - 2c + \sqrt{5 - 4c}}{2}.
\]
The norm equals 1 if and only if \( c = 1 \); otherwise it is strictly larger.

## Counterexample

\[
k = \begin{pmatrix}1\\0\end{pmatrix},\quad
a = \begin{pmatrix}3/5\\4/5\end{pmatrix},\quad
J = \begin{pmatrix}2/5 & 0\\-4/5 & 1\end{pmatrix}.
\]
For \( x = (1,-1)^\top/\sqrt{2} \) one has \( \|Jx\|^2 = 17/10 > 1 \). The exact squared norm is \( (9+\sqrt{65})/10 \approx 1.706226 \).

## December 5 supplement: Proposition 3 exact recovery

The [new mathematical supplement](docs/PROPOSITION3.md) gives an admissible one-key counterexample to the exact-recovery guarantee in §4.3. Under the published update, the recovered value is 6/√61 times the intended value, giving a 23.18% relative reconstruction error. It also distinguishes exact interpolation from regularized least-squares minimization. The original v1.0.0 evidence is preserved. Run `python code/verify_recovery.py` for the new exact rational checks. This is a scoped correction; the paper's empirical results and worldwide priority remain unverified.

## Directory

```
docs/          research note (Markdown + PDF)
code/          verification scripts and tests
figures/       spectral-norm figure
evidence/      raw numerical results and SHA-256 manifest
audit/         independent review report
```

## Reproduction

```bash
pip install -r code/requirements.txt
python code/verify.py
pytest code/tests/
```

All arithmetic is exact or high-precision; numerical SVD matches the closed form to machine precision across random seeds.

## Citation

If you use this correction, please cite both the original work and the prior-art result:

```bibtex
@article{wadenback2015orthogonal,
  title={A Result for Orthogonal Plus Rank-1 Matrices},
  author={Wadenbäck, Mårten},
  journal={arXiv preprint arXiv:1512.03715},
  year={2015}
}
```

## License

MIT. The original preprint is not redistributed.
