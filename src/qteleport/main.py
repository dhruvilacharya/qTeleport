import argparse
from qiskit_aer import AerSimulator
from qiskit.visualization import plot_histogram
from qiskit.quantum_info import Statevector, partial_trace
from qiskit import transpile
from .teleport import build_teleportation_circuit


def parse_args():
    p = argparse.ArgumentParser(description="Quantum Teleportation Demo")
    p.add_argument("--alpha", type=float, required=True, help="Amplitude for |0>")
    p.add_argument("--beta", type=float, required=True, help="Amplitude for |1>")
    p.add_argument("--shots", type=int, default=4000, help="Number of shots")
    p.add_argument("--draw", action="store_true", help="Render plots")
    return p.parse_args()


def main():
    args = parse_args()
    qc = build_teleportation_circuit(alpha=args.alpha, beta=args.beta)

    print("\n=== Teleportation Circuit ===")
    print(qc.draw(fold=120))

    
    sim = AerSimulator()
    transpiled_qc = transpile(qc, sim)
    result = sim.run(transpiled_qc, shots=args.shots).result()
    counts = result.get_counts()

    print("\nCounts (measurement outcomes):")
    print(counts)

    if args.draw:
        try:
            import matplotlib.pyplot as plt
            fig = plot_histogram(counts)
            fig.savefig("teleportation_counts.png", dpi=160)
            print("Saved plot -> teleportation_counts.png")
        except Exception as e:
            print(f"Plotting failed: {e}")

    # Statevector check: Shamu's qubit (index 2)
    qc_no_measure = qc.remove_final_measurements(inplace=False)
    sv = Statevector.from_instruction(qc_no_measure)
    reduced = partial_trace(sv, [0, 1])  # trace out Ramu's qubits
    print("\nShamu's reduced density matrix:")
    print(reduced)


if __name__ == "__main__":
    main()