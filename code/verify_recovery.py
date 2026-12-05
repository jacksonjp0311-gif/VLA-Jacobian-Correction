"""Exact arithmetic checks for the Proposition 3 supplement."""
from fractions import Fraction as F
from math import sqrt

M = [[F(3,5), F(1,2)], [F(1,2), F(3,5)]]
A = [[F(60,11), F(-50,11)], [F(-50,11), F(60,11)]]
assert [[sum(M[i][k]*A[k][j] for k in range(2))
         for j in range(2)] for i in range(2)] == [[1,0],[0,1]]
# A0=10I; u u^T has every entry 1/2; denominator=11.
sm = [[F(10*(i==j))-F(50,11) for j in range(2)] for i in range(2)]
assert sm == A
coefficient_squared = A[0][0]**2 / (A[0][0]**2+A[1][0]**2)
assert coefficient_squared == F(36,61) < 1
print("PASS: exact inverse, Sherman-Morrison, non-unit retrieval coefficient")
print(f"Relative reconstruction error: {1-sqrt(float(coefficient_squared)):.10f}")
