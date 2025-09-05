from qiskit import QuantumCircuit, ClassicalRegister

def build_teleportation_circuit(alpha: float, beta: float) -> QuantumCircuit:
    """
    Build a teleportation circuit for an arbitrary state |Ïˆ> = Î±|0> + Î²|1>.

    Args:
        alpha, beta: amplitudes (normalized inside function).
    Returns:
        QuantumCircuit with 3 qubits and 2 classical bits.
    """
    norm = (alpha**2 + beta**2) ** 0.5
    alpha /= norm
    beta /= norm

    qc = QuantumCircuit(3, 2)

    # Step 1: Prepare state on qubit 0
    qc.initialize([alpha, beta], 0)

    # Step 2: Create entanglement between qubit 1 and 2 (Ramu-Shamu pair)
    qc.h(1)
    qc.cx(1, 2)

    # Step 3: Bell measurement between qubit 0 and 1
    qc.cx(0, 1)
    qc.h(0)
    qc.measure(0, 0)
    qc.measure(1, 1)

    # Step 4: Conditional corrections on Shamu's qubit (qubit 2)
    # Apply X gate if qubit 1 measurement result is 1 (stored in classical bit 1)
    qc.x(2).c_if(qc.cregs[0][1], 1)
    # Apply Z gate if qubit 0 measurement result is 1 (stored in classical bit 0)
    qc.z(2).c_if(qc.cregs[0][0], 1)

    return qc