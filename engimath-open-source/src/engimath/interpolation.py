"""Interpolation utilities."""

def linear_interpolate(x: float, x_data, y_data) -> float:
    """Piecewise-linear interpolation; extrapolation is not supported."""
    if len(x_data) != len(y_data):
        raise ValueError("x_data and y_data must have the same length")
    if len(x_data) < 2:
        raise ValueError("at least two data points are required")
    xs, ys = [float(v) for v in x_data], [float(v) for v in y_data]
    if any(xs[i] >= xs[i+1] for i in range(len(xs)-1)):
        raise ValueError("x_data must be strictly increasing")
    if x < xs[0] or x > xs[-1]:
        raise ValueError("x is outside the interpolation range")
    for i in range(len(xs)-1):
        if xs[i] <= x <= xs[i+1]:
            fraction = (x-xs[i])/(xs[i+1]-xs[i])
            return ys[i] + fraction*(ys[i+1]-ys[i])
    raise RuntimeError("could not locate interpolation interval")
