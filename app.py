import streamlit as st
import pandas as pd

from gates import gate_dict
from simulator import zero, one, apply_gate, probabilities
from circuit import create_circuit
from bloch import bloch_figure
from explanations import gate_info

from qiskit.quantum_info import Statevector

st.set_page_config(page_title="Quantum Gate Visualizer")

st.title("⚛ Interactive Quantum Gate Visualizer")

initial = st.radio(
    "Choose Initial State",
    ["|0⟩", "|1⟩"]
)

gate = st.selectbox(
    "Choose Gate",
    [
        "Hadamard",
        "Pauli-X",
        "Pauli-Y",
        "Pauli-Z",
        "S",
        "T",
        "RX",
        "RY",
        "RZ"
    ]
)

state = zero if initial == "|0⟩" else one

if st.button("Apply Gate"):

    st.header("Matrix Representation")

    if gate in gate_dict:

        st.dataframe(pd.DataFrame(gate_dict[gate]))

        new_state = apply_gate(state, gate_dict[gate])

    else:

        qc = create_circuit(gate)

        new_state = Statevector.from_instruction(qc).data.reshape((2,1))

    st.header("Initial State")

    st.write(state)

    st.header("Final State")

    st.write(new_state)

    st.header("Measurement Probabilities")

    st.write(probabilities(new_state))

    qc = create_circuit(gate)

    st.header("Quantum Circuit")

    st.code(qc.draw(output="text"))

    st.header("Bloch Sphere")

    fig = bloch_figure(qc)

    st.pyplot(fig)

    st.header("Explanation")

    st.success(gate_info[gate])