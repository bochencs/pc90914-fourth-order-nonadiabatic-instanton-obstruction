"""Finite-mode checks for the PC-90914 independent review."""

import mpmath as mp

mp.mp.dps = 65
bias = mp.mpf("3.1")
force = mp.mpf("0.8")
thermal_time = mp.mpf("1.7")


def oscillator_action(segments, frequency):
    """Stationary cyclic action from the mixed position and velocity equations."""
    size = 2 * len(segments)
    hessian = mp.matrix(size)
    linear = mp.matrix(size, 1)
    constant = mp.mpf(0)
    for j, duration in enumerate(segments):
        sign = (-1) ** j
        q, qnext = 2 * j, (2 * j + 2) % size
        pnext = qnext + 1
        d = mp.sech(frequency * duration)
        t = mp.tanh(frequency * duration) / frequency
        hessian[q, q] += frequency**2 * t
        hessian[pnext, pnext] -= t
        hessian[qnext, pnext] += 1
        hessian[pnext, qnext] += 1
        hessian[q, pnext] -= d
        hessian[pnext, q] -= d
        linear[q] += sign * force * t
        linear[pnext] += sign * force * (1 - d) / frequency**2
        constant -= force**2 * (duration - t) / (2 * frequency**2)
        if sign == -1:
            constant -= duration * bias
    endpoints = mp.lu_solve(hessian, -linear)
    reference = -thermal_time * force**2 / (2 * frequency**2)
    return constant + (linear.T * endpoints)[0] / 2 - reference


def check():
    largest_error = mp.mpf(0)
    comparisons = 0
    b = thermal_time
    for frequency in map(mp.mpf, ("0.000002", "0.19", "0.89", "1.91", "5")):
        k = 2 * force**2 / (frequency**3 * mp.sinh(b * frequency / 2))

        def q(u):
            return k * (mp.cosh(b * frequency / 2) - mp.cosh((b / 2 - u) * frequency))

        for z in (-b / 4, b / 3, b / 5 + mp.j * b / 11):
            for u, v in ((0, 0), (-b / 7, b / 6), (mp.j * b / 9, mp.j * b / 7)):
                w = z / 2
                x = b / 2 - z
                l = b / 2
                c = (b - z) / 2
                a = [c + u, w + v, c - u, w - v]
                d = [b - z - u, v, u, z - v]
                phase_a = q(w + v) + q(w - v) - bias * z - 2 * k * (
                    mp.cosh(w * frequency) - mp.cosh(v * frequency)
                ) * mp.cosh(u * frequency)
                phase_b = q(v) + q(z - v) - bias * z - k * (
                    mp.cosh((x - u) * frequency) + mp.cosh((l - u) * frequency)
                    - mp.cosh((x + v - u) * frequency) - mp.cosh((l - v - u) * frequency)
                )
                for segments, expected in ((a, phase_a), (d, phase_b)):
                    error = abs(oscillator_action(segments, frequency) - expected) / (1 + abs(expected))
                    assert error < mp.mpf("1e-36"), (frequency, segments, error)
                    largest_error = max(largest_error, error)
                    comparisons += 1
    print(f"{comparisons} checks passed, largest scaled error {mp.nstr(largest_error, 6)}")


if __name__ == "__main__":
    check()
