import pytest
import numpy as np
from numpy.linalg import norm, svd
from verify import spectral_norm_squared, counterexample

def test_counterexample():
    num, form = counterexample()
    assert np.isclose(num, 1.7)
    assert np.isclose(form, (9 + np.sqrt(65))/10)

def test_formula_boundary():
    assert np.isclose(spectral_norm_squared(1.0), 1.0)
    assert np.isclose(spectral_norm_squared(-1.0), 4.0)

def test_random_consistency():
    rng = np.random.default_rng(0)
    for _ in range(20):
        a = rng.normal(size=4); a /= norm(a)
        k = rng.normal(size=4); k /= norm(k)
        c = a @ k
        J = np.eye(4) - np.outer(a, k)
        s = svd(J, compute_uv=False)[0]
        assert np.isclose(s**2, spectral_norm_squared(c), atol=1e-10)
