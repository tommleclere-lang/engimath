import pytest
from engimath.interpolation import linear_interpolate

def test_linear_interpolation():
    assert linear_interpolate(1.5, [0, 1, 2], [0, 10, 20]) == pytest.approx(15)

def test_interpolation_rejects_extrapolation():
    with pytest.raises(ValueError):
        linear_interpolate(3, [0, 1, 2], [0, 10, 20])
