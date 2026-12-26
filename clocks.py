"""Complex-step derivatives of the moving shape and numerical clocks.
These are independent numerical checks; the bound uses bounds.py instead.
"""

from math import pi, sqrt

import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import roots_legendre

nodes, weights = roots_legendre(96)
z = (1 + nodes) / 2
weights = weights / 2


def profile(r, s, B, change):
    value = np.sqrt((1 - 4 * r) * (1 - 4 * s * s / r)) / 4
    if change:
        value -= (1 - B * B * r / 4) * (r * r - s * s) ** 2 / (4 * r**3)
    return value


def rates(R, B, change):
    # Differentiate at fixed PHYSICAL position first, not at fixed z.
    r = R / B**2
    s = r * z
    step = 1.0e-22 * r
    flow = -profile(r + 1j * step, s, B, change).imag / step
    slope = profile(r, s + 1j * step, B, change).imag / step
    p = (1 + slope) / 2
    assert np.all((p > 0) & (p < 1))
    v1, v2 = flow / (2 * p), -flow / (2 * (1 - p))
    energy = 4 * R * (weights @ (p * v1 * v1 + (1 - p) * v2 * v2))
    peak = max(np.max(abs(v1)), np.max(abs(v2)))
    a = 1 - z * z
    alpha, g = sqrt(1 - 4 * r), (1 - R / 4 if change else 0)
    rad = np.sqrt(1 - 4 * r * z * z)
    expected_velocity = 0.5 / (alpha * rad)
    if change:
        expected_velocity += 0.25 * ((2 * g - 1) * a + 4 * g * z * z)
    np.testing.assert_allclose(flow, a * expected_velocity, atol=1e-13, rtol=1e-12)
    np.testing.assert_allclose(
        slope, -z * (alpha / rad - g * a), atol=1e-13, rtol=1e-12
    )
    if not change:
        assert abs(energy - (2 * R / 3) / (1 - 4 * r)) < 2.0e-11
    else:
        # The endpoint limit is one (exact also before B goes to infinity).
        assert peak <= 1 + 2.0e-10
    return sqrt(energy), peak


def limiting(R):
    # Use the phase speeds from the limiting deformed cap, not the
    # combined rational integrand in the certificate.
    g = 1 - R / 4
    dv = (1 - z * z) * (0.5 + ((2 * g - 1) * (1 - z * z) + 4 * g * z * z) / 4)
    p = (1 - z + g * z * (1 - z * z)) / 2
    return sqrt(R * (weights @ (dv**2 / p + dv**2 / (1 - p))))


def main():
    for B in (8, 32, 128, 1024, 65536):
        Rgrid = np.linspace(0.00001, 4, 181)
        raw = [rates(R, B, True) for R in Rgrid]
        for R in Rgrid:
            rates(R, B, False)
        last = max(v for _, v in raw)
        diff = max(abs(e - limiting(R)) for (e, _), R in zip(raw, Rgrid))
        print("cap, largest sampled speed ratio, L2 clock discrepancy", B, last, diff)
    assert diff < 2e-8
    x = np.linspace(0, 4, 801)
    gaps = np.array([limiting(R) - 1 for R in x])
    ix = np.flatnonzero(gaps[1:] * gaps[:-1] < 0)
    split = [brentq(lambda R: limiting(R) - 1, x[i], x[i + 1]) for i in ix]
    time = quad(
        lambda R: max(1, limiting(R)), 0, 4, points=split, epsabs=1e-12, epsrel=1e-12
    )[0]
    unchanged = quad(lambda R: rates(R, 65536, False)[0], 0, 4, epsabs=1e-11)[0]
    trial = time - sqrt(512 / 27)
    assert abs(unchanged - sqrt(512 / 27)) < 2e-8
    assert 0.26250 < trial < 0.26495
    print("sampled clock switches", split)
    print("trial delay", trial)
    exact0 = quad(lambda a: sqrt(1 - a * a) / sqrt(24), 0, 1, epsabs=1e-12)[0]
    assert abs(exact0 - pi / (8 * sqrt(6))) < 1e-12
    print("energy time, cone lower coefficient", exact0, 1 / (6 * sqrt(3)))


if __name__ == "__main__":
    main()
