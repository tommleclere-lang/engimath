# EngiMath

**Small, transparent numerical tools for engineering and scientific computing.**

EngiMath is a lightweight Python project with reusable numerical methods, readable implementations, input validation, and reproducible examples.

> Status: early-stage starter project. No user base, downloads, institutional affiliation, or production validation are claimed.

## Features
- Bisection root finding for continuous scalar functions.
- Fixed-step fourth-order Runge–Kutta (RK4) integration for ODE systems.
- Piecewise-linear interpolation with bounds checking.
- Engineering-oriented examples.

## Installation
Requires Python 3.10 or newer.

```bash
python -m pip install -e .
python -m pip install -e ".[dev]"
pytest
```

## Quick start

```python
from engimath.roots import bisection
root = bisection(lambda x: x**2 - 2, 0.0, 2.0)
print(root)
```

```python
import numpy as np
from engimath.ode import rk4

t, y = rk4(lambda time, state: -2.0 * state,
           (0.0, 2.0), np.array([1.0]), 0.01)
print(y[-1, 0])  # approximately exp(-4)
```

```python
from engimath.interpolation import linear_interpolate
print(linear_interpolate(1.5, [0, 1, 2], [0, 10, 20]))
```

## Numerical notes
- RK4 uses a constant time step. The interval must be an integer multiple of the step.
- Bisection assumes continuity and requires opposite endpoint signs, unless an endpoint is already a root.
- Interpolation requires strictly increasing coordinates and does not extrapolate.

These methods are educational building blocks, not substitutes for validated engineering software. Check assumptions, units, convergence, and physical validity before using results in real systems.

## Development
Run `pytest` after installing the development dependencies. Contributions are welcome; see [CONTRIBUTING.md](CONTRIBUTING.md).

## License
MIT. See [LICENSE](LICENSE).
