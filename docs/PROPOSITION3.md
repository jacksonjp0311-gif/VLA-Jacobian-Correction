# Supplement: VLA Proposition 3 — exact recovery

James Paul Jackson · 2026-12-05 · Supplement to v1.0.0

## Scope

This supplement audits Proposition 3 of [Pandey and Singh, Variational Linear Attention: Stable Associative Memory for Long-Context Transformers, arXiv:2605.11196v1, §4.3](https://arxiv.org/html/2605.11196v1#S4.SS3), using Eqs. (7)–(10). The arXiv submission history was checked on 2026-12-05 and listed v1 only. This is a mathematical correction to a stated universal guarantee, not a refutation of the reported experiments, a claim of industry adoption, or a claim of worldwide priority. Independent peer review remains open.

## Counterexample to the stated recurrence guarantee

Proposition 3 asserts exact recovery of linearly independent normalized keys for n ≤ d_h. Choose d_h=2, n=1, S_0=0, regularizer λ_0=1/10 (the paper's stated value), normalized key k=e_1, value v=e_1, and learned unit penalty direction u=(e_1+e_2)/√2. This u can be obtained by a linear projection of k followed by normalization. The single nonzero key is linearly independent, and inputs are bounded.

By Eq. (8),
\[
M_1=\begin{pmatrix}3/5&1/2\\1/2&3/5\end{pmatrix}, \qquad
A_1=M_1^{-1}=\frac1{11}\begin{pmatrix}60&-50\\-50&60\end{pmatrix}.
\]

Equation (9) gives the same inverse via Sherman–Morrison. Equation (10) therefore gives
\[
\hat\alpha_1=\frac{(6,-5)^\top}{\sqrt{61}},\qquad
S_1=v\hat\alpha_1^\top,\qquad S_1 k=\frac{6}{\sqrt{61}}v.
\]

Since 36 ≠ 61, exact recovery fails. Relative Euclidean reconstruction error is 1−6/√61 ≈ 0.2317787204. No finite-precision or model-training assumption is involved. This is a statement about the memory matrix, not the final vocabulary prediction.

## The regularized objective cannot guarantee exact interpolation either

Let K have the normalized keys as columns and V the values. For the stated positive-definite M, the objective in Eq. (7) is strictly convex and its unique minimizer satisfies

\[
S(KK^\top+M)=VK^\top.
\]

If SK=V exactly, this implies SM=0, hence S=0 because M is invertible, and therefore V=0. For any nonzero value matrix, exact interpolation cannot hold at that minimizer. The correct distinction is between the ability of an unconstrained memory matrix to represent arbitrary values on independent keys and a specific regularized update achieving that representation. The latter needs additional conditions or a revised objective. This is elementary ridge-regression algebra, not a new general theorem.

## Reproduction

The companion standard-library verifier uses exact rational arithmetic to check M_1 A_1 = I, the Sherman–Morrison update, and the squared normalized retrieval coefficient 36/61 < 1. Run:

    python code/verify_recovery.py

The original Proposition 2 materials remain unchanged. No model inference, deployment, or empirical speed claim was made.
