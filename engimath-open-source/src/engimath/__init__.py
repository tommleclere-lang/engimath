"""EngiMath: small numerical tools for engineering and scientific computing."""
from .interpolation import linear_interpolate
from .ode import rk4
from .roots import bisection

__all__ = ["bisection", "rk4", "linear_interpolate"]
