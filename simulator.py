import numpy as np

zero = np.array([[1], [0]], dtype=complex)
one = np.array([[0], [1]], dtype=complex)


def apply_gate(state, gate):
    return gate @ state


def probabilities(state):
    return np.abs(state.flatten()) ** 2