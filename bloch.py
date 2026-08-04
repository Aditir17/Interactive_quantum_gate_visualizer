from qiskit.quantum_info import Statevector
from qiskit.visualization import plot_bloch_multivector


def bloch_figure(circuit):

    state = Statevector.from_instruction(circuit)

    fig = plot_bloch_multivector(state)

    return fig