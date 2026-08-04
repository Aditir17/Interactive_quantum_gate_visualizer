from qiskit import QuantumCircuit
from numpy import pi


def create_circuit(gate):

    qc = QuantumCircuit(1)

    if gate == "Hadamard":
        qc.h(0)

    elif gate == "Pauli-X":
        qc.x(0)

    elif gate == "Pauli-Y":
        qc.y(0)

    elif gate == "Pauli-Z":
        qc.z(0)

    elif gate == "S":
        qc.s(0)

    elif gate == "T":
        qc.t(0)

    elif gate == "RX":
        qc.rx(pi/4, 0)

    elif gate == "RY":
        qc.ry(pi/4, 0)

    elif gate == "RZ":
        qc.rz(pi/4, 0)

    return qc