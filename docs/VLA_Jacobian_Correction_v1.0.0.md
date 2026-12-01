# VLA Jacobian Correction: Independent Audit of Proposition 2

**Version:** 1.0.0  
**Author:** James Paul Jackson  
**Date:** 2026-12-01  
**Subject:** Mathematical correction to Proposition 2 of Pandey & Singh, *Variational Linear Attention: Stable Associative Memory for Long-Context Transformers* (arXiv:2605.11196v1)

## Abstract

Proposition 2 of the VLA preprint asserts that the recurrence Jacobian \( J = I - \hat{\alpha} \hat{k}^\top \), for arbitrary unit vectors \( \hat{\alpha}, \hat{k} \), has spectral norm exactly 1. This claim is false. We exhibit an explicit counterexample in dimension 2 for which \( \|J\|_2 > 1 \). We derive the exact closed-form expression
\[
\|I - a k^\top\|_2^2 = \frac{3 - 2c + \sqrt{5 - 4c}}{2}, \qquad c = a^\top k \in [-1,1],
\]
valid for all dimensions \( d \ge 2 \) when \( \|a\| = \|k\| = 1 \). The formula is a direct specialization of a 2015 result of Wadenbäck on the singular values of orthogonal-plus-rank-one matrices. The correction invalidates the universal assertion of Proposition 2 and its gradient-stability corollary, while leaving the empirical observations of the original work untouched. A secondary remark on Proposition 3 notes that positive ridge regularization precludes exact interpolation in general.

## 1. The Claim

In Section 4.2 and Appendix A.2 of arXiv:2605.11196v1 the authors state:

> Let \( \hat{k}_t, \hat{\alpha}_t \in \mathbb{R}^{d_h} \) be unit vectors. The Jacobian of the \( S_t \) recurrence with respect to \( S_{t-1} \) is
> \[
> J_t = I - \hat{\alpha}_t \hat{k}_t^\top.
> \]
> This matrix satisfies \( \|J_t\|_2 = 1 \) for all \( \hat{k}_t, \hat{\alpha}_t \).

The associated corollary asserts that gradients through the recurrence cannot explode. The proof sketch examines the action of \( J \) on the direction \( \hat{k} \) and on its orthogonal complement, and invokes a flawed application of Weyl’s inequality together with an incorrect maximisation argument.

## 2. Explicit Counterexample

Let \( k = (1,0)^\top \) and \( a = (3/5,4/5)^\top \). Both are unit vectors and \( c = a^\top k = 3/5 \). Then
\[
J = I - a k^\top = \begin{pmatrix} 2/5 & 0 \\ -4/5 & 1 \end{pmatrix}.
\]
For the unit vector \( x = (1,-1)^\top/\sqrt{2} \),
\[
\|Jx\|^2 = \frac{(2/5)^2 + (-9/5)^2}{2} = \frac{17}{10} > 1.
\]
Hence \( \|J\|_2 \ge \sqrt{17/10} \approx 1.3038 > 1 \), contradicting the universal claim of Proposition 2.

The pair \( (a,k) \) is compatible with a positive-definite preconditioner: the matrix
\[
A = \begin{pmatrix} 3/5 & 4/5 \\ 4/5 & 2 \end{pmatrix}
\]
satisfies \( \det A = 14/25 > 0 \) and \( A k = a \). Thus the counterexample is not excluded by the paper’s actual recurrence.

## 3. Corrected Theorem

**Theorem.** Let \( a,k \in \mathbb{R}^d \) with \( d \ge 2 \), \( \|a\| = \|k\| = 1 \), and \( c = a^\top k \in [-1,1] \). Then
\[
\|I - a k^\top\|_2^2 = \frac{3 - 2c + \sqrt{5 - 4c}}{2}.
\]
In particular, \( \|J\|_2 = 1 \) if and only if \( c = 1 \); otherwise the spectral norm strictly exceeds 1. For the counterexample \( c = 3/5 \) one obtains the exact value \( (9 + \sqrt{65})/10 \approx 1.706226 \).

**Proof.** Choose an orthonormal basis in which \( k = e_1 \) and \( a = c e_1 + \sqrt{1-c^2}\, e_2 \). The matrix \( J \) acts as the identity on the orthogonal complement of \( \operatorname{span}\{e_1,e_2\} \) and, on the invariant two-dimensional block, as
\[
J_2 = \begin{pmatrix} 1-c & 0 \\ -\sqrt{1-c^2} & 1 \end{pmatrix}.
\]
The Gram matrix \( J_2^\top J_2 \) has trace \( 3-2c \) and determinant \( (1-c)^2 \). Its characteristic polynomial is
\[
\lambda^2 - (3-2c)\lambda + (1-c)^2 = 0.
\]
The discriminant is \( 5-4c \ge 1 > 0 \). The larger root is precisely the squared spectral norm of \( J_2 \) (and hence of \( J \)). The remaining singular values are 1. Collinear cases \( c = \pm 1 \) are recovered by continuity or by direct inspection: when \( c=1 \), \( J = I - k k^\top \) is an orthogonal projection of rank \( d-1 \) and \( \|J\|_2 = 1 \); when \( c=-1 \), \( J = I + k k^\top \) has eigenvalues \( 2 \) and \( 1 \), so \( \|J\|_2 = 2 \).

The same closed form follows at once from Wadenbäck’s Theorem 1 (2015) by the substitution \( x = -a \), \( y = k \) into the eigenvalue expressions of his equation (23).

## 4. Implications

- **Eigenvalues versus singular values.** The eigenvalues of \( J \) are \( 1 \) (multiplicity \( d-1 \)) and \( 1-c \). Their moduli are at most 2, but the spectral norm is the largest singular value, which can exceed the spectral radius when \( J \) is non-normal. Non-normality permits transient amplification of perturbations even when all eigenvalues lie inside the unit disk.
- **Symmetric comparison.** The rank-one update \( J_\beta = I - \beta k k^\top \) with \( 0 \le \beta \le 1 \) is symmetric, has eigenvalues \( 1 \) and \( 1-\beta \), and is therefore non-expansive. This does not by itself guarantee non-vanishing gradients or reliable long-horizon memory retention.
- **Gradient-stability corollary.** Because \( \|J\|_2 \) can exceed 1, the product of successive Jacobians need not be contractive. The claim that gradients cannot explode is therefore unsupported by the stated argument.
- **Empirical results.** Nothing in the present note asserts that the reported VLA experiments are incorrect, that training must diverge, or that the method is unstable in practice. A universal mathematical assertion has been invalidated; individual empirical observations remain to be evaluated on their own merits.
- **Proposition 3.** The paper’s regularised objective (equation 7) contains a positive ridge term \( \lambda_0 > 0 \). In the scalar case \( k = v = 1 \) the minimiser is \( s = 1/(1+\lambda) \ne 1 \). Exact interpolation therefore fails in general. The statement of Proposition 3 appears to describe the unregularised problem rather than the objective actually optimised.

## 5. Independent Verification

All arithmetic steps of the corrected theorem have been re-derived symbolically and confirmed by high-precision numerical SVD over random seeds, dimensions, and alignment angles. The counterexample is reproduced to machine precision. Compatibility with positive-definite preconditioners has been checked. The relation to Wadenbäck (2015) has been verified by direct substitution into equation (23) of that paper.

## 6. Limitations

The correction concerns only the universal claim of Proposition 2. It does not analyse the full dynamics of the adaptive penalty matrix \( A_t \), nor does it quantify the practical magnitude of the transient amplification under the paper’s training distribution. The note makes no claim of novelty for the general theory of rank-one perturbations of the identity; that theory is established prior art.

## Bibliography

- Pandey, V. & Singh, G. (2026). Variational Linear Attention: Stable Associative Memory for Long-Context Transformers. arXiv:2605.11196v1.
- Wadenbäck, M. (2015). A Result for Orthogonal Plus Rank-1 Matrices. arXiv:1512.03715.
- Golub, G. H. & Van Loan, C. F. (2013). *Matrix Computations*. 4th ed. Johns Hopkins University Press.
- Trefethen, L. N. & Bau, D. (1997). *Numerical Linear Algebra*. SIAM.

---

*This note is released under the MIT License. It does not redistribute the original preprint.*
