import pytest
from qiskit.quantum_info import Statevector, partial_trace, state_fidelity
from qteleport.teleport import build_teleportation_circuit


def test_teleportation_correctness():
    alpha, beta = 1.0, 1.0  # |+> state
    qc = build_teleportation_circuit(alpha, beta)
    qc_no_measure = qc.remove_final_measurements(inplace=False)
    sv = Statevector.from_instruction(qc_no_measure)

    # Trace out Ramu's qubits (0,1) to get Shamu's state
    reduced = partial_trace(sv, [0, 1])

    plus_state = Statevector.from_label('+')
    fidelity = state_fidelity(plus_state, reduced)
    
    assert fidelity > 0.99, f"Expected fidelity > 0.99, got {fidelity}"