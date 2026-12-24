"""Damped mass-spring example: m*x'' + c*x' + k*x = 0."""
import numpy as np
import matplotlib.pyplot as plt
from engimath.ode import rk4

mass, damping, stiffness = 1.0, 0.4, 4.0

def derivative(time, state):
    position, velocity = state
    acceleration = -(damping*velocity + stiffness*position)/mass
    return np.array([velocity, acceleration])

time, state = rk4(derivative, (0.0, 15.0), np.array([0.1, 0.0]), 0.01)
plt.plot(time, state[:, 0], label="Position (m)")
plt.xlabel("Time (s)")
plt.ylabel("Position (m)")
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()
