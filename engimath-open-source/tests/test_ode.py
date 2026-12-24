import numpy as np
import pytest
from engimath.ode import rk4

def test_rk4_exponential_decay():
    times, states = rk4(lambda t, y: -2*y, (0, 2), np.array([1.0]), 0.01)
    assert times[-1] == pytest.approx(2)
    assert states[-1, 0] == pytest.approx(np.exp(-4), abs=1e-8)

def test_rk4_requires_dividing_step():
    with pytest.raises(ValueError):
        rk4(lambda t, y: y, (0, 1), np.array([1.0]), 0.3)
