import math
import pytest
from engimath.roots import bisection

def test_bisection_finds_sqrt_two():
    assert bisection(lambda x: x*x-2, 0, 2) == pytest.approx(math.sqrt(2), abs=1e-9)

def test_bisection_returns_endpoint_root():
    assert bisection(lambda x: x, 0, 2) == 0

def test_bisection_requires_sign_change():
    with pytest.raises(ValueError):
        bisection(lambda x: x*x+1, -1, 1)
