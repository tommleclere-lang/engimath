"""Fixed-step ordinary differential equation solvers."""
from collections.abc import Callable
import numpy as np
from numpy.typing import NDArray

def rk4(derivative: Callable, t_span: tuple[float, float],
        y0: NDArray[np.float64], step: float):
    """Integrate y' = derivative(t, y) with classical fixed-step RK4."""
    start, stop = map(float, t_span)
    if stop <= start:
        raise ValueError("t_span must have stop > start")
    if step <= 0:
        raise ValueError("step must be positive")
    initial = np.asarray(y0, dtype=float)
    if initial.size == 0:
        raise ValueError("y0 must not be empty")

    intervals = (stop - start) / step
    n_steps = int(round(intervals))
    if n_steps < 1 or not np.isclose(n_steps * step, stop - start,
                                      rtol=1e-9, atol=1e-12):
        raise ValueError("step must divide the integration interval")

    times = start + step * np.arange(n_steps + 1, dtype=float)
    states = np.empty((n_steps + 1,) + initial.shape, dtype=float)
    states[0] = initial

    def evaluate(time, state):
        result = np.asarray(derivative(time, state), dtype=float)
        if result.shape != initial.shape:
            raise ValueError("derivative must return the same shape as y0")
        return result

    for i in range(n_steps):
        t, y = times[i], states[i]
        k1 = evaluate(t, y)
        k2 = evaluate(t + step/2, y + step*k1/2)
        k3 = evaluate(t + step/2, y + step*k2/2)
        k4 = evaluate(t + step, y + step*k3)
        states[i+1] = y + step*(k1 + 2*k2 + 2*k3 + k4)/6
    return times, states
