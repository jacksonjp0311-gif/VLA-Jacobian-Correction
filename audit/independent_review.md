# Independent Audit Report

**Subject:** Proposition 2 of arXiv:2605.11196v1  
**Auditor:** James Paul Jackson  
**Date:** 2026-12-01  
**Disposition:** Counterexample confirmed; corrected formula verified; prior art acknowledged.

## Objections Attempted

1. Does the paper’s proof actually establish the claim?  
   No. The argument examines only the action on \( \hat{k} \) and its orthogonal complement and incorrectly concludes that the spectral norm equals 1. It confuses eigenvalue moduli with singular values.

2. Is the counterexample excluded by the adaptive preconditioner \( A_t \)?  
   No. An explicit positive-definite matrix \( A \) with \( A k = a \) exists.

3. Does the closed form appear in the literature?  
   Yes. Wadenbäck (arXiv:1512.03715, eq. (23)) supplies the extreme singular values of orthogonal-plus-rank-one matrices. The present formula is the specialisation \( x = -a \), \( y = k \).

4. Does positive ridge regularisation allow exact interpolation (Proposition 3)?  
   No. The scalar example \( \min (1-s)^2 + \lambda s^2 \) yields \( s = 1/(1+\lambda) \ne 1 \).

## Final Disposition

Proposition 2 as universally stated is false. The corrected spectral-norm formula is established by elementary linear algebra and by prior art. The empirical claims of the original paper are not addressed by this audit.

All symbolic and numerical checks passed. Clean-checkout reproducibility confirmed by the accompanying scripts.
