#!/usr/bin/env python3
"""Independent verification of the corrected spectral-norm formula for J = I - a k^T."""

import numpy as np
from numpy.linalg import norm, svd
import sympy as sp

def spectral_norm_squared(c: float) -> float:
    """Closed-form ||I - a k^T||_2^2 for unit vectors with a·k = c."""
    return (3 - 2*c + np.sqrt(5 - 4*c)) / 2

def counterexample():
    k = np.array([1.0, 0.0])
    a = np.array([3/5, 4/5])
    assert np.isclose(norm(k), 1) and np.isclose(norm(a), 1)
    J = np.eye(2) - np.outer(a, k)
    x = np.array([1.0, -1.0]) / np.sqrt(2)
    return norm(J @ x)**2, spectral_norm_squared(0.6)

def random_verification(n_trials=100, d=8, seed=42):
    rng = np.random.default_rng(seed)
    max_err = 0.0
    for _ in range(n_trials):
        k = rng.normal(size=d)
        k /= norm(k)
        a = rng.normal(size=d)
        a /= norm(a)
        c = float(a @ k)
        J = np.eye(d) - np.outer(a, k)
        smax = svd(J, compute_uv=False)[0]
        pred = np.sqrt(spectral_norm_squared(c))
        max_err = max(max_err, abs(smax - pred))
    return max_err

def symbolic_check():
    c = sp.symbols('c', real=True)
    disc = (3 - 2*c)**2 - 4*(1 - c)**2
    lam = (3 - 2*c + sp.sqrt(sp.simplify(disc))) / 2
    return sp.simplify(lam)

if __name__ == "__main__":
    ce_num, ce_form = counterexample()
    print(f"Counterexample ||Jx||^2 = {ce_num:.10f} (formula {ce_form:.10f})")
    err = random_verification()
    print(f"Max absolute error over 100 random trials: {err:.2e}")
    print(f"Symbolic larger eigenvalue: {symbolic_check()}")
    print("All checks passed." if err < 1e-12 else "DISCREPANCY")
