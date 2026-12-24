"""Scalar root-finding algorithms."""
from collections.abc import Callable

def bisection(function: Callable[[float], float], lower: float, upper: float,
              *, tolerance: float = 1e-10, max_iterations: int = 200) -> float:
    """Find a root by bisection on a continuous sign-changing interval."""
    if tolerance <= 0:
        raise ValueError("tolerance must be positive")
    if max_iterations < 1:
        raise ValueError("max_iterations must be at least 1")
    if lower >= upper:
        raise ValueError("lower must be strictly smaller than upper")

    f_lower, f_upper = float(function(lower)), float(function(upper))
    if f_lower == 0:
        return float(lower)
    if f_upper == 0:
        return float(upper)
    if f_lower * f_upper > 0:
        raise ValueError("endpoint values must have opposite signs")

    for _ in range(max_iterations):
        midpoint = (lower + upper) / 2.0
        f_mid = float(function(midpoint))
        if f_mid == 0 or (upper - lower) / 2.0 <= tolerance:
            return midpoint
        if f_lower * f_mid < 0:
            upper, f_upper = midpoint, f_mid
        else:
            lower, f_lower = midpoint, f_mid
    raise RuntimeError("bisection did not converge within max_iterations")
