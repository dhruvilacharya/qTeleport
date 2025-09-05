# Quantum Teleportation Demo (Qiskit)

This project implements the quantum teleportation protocol:
- Ramu has an unknown qubit state.
- Ramu and Shamu share an entangled pair.
- Ramu performs Bell-state measurement and sends classical bits to Shamu.
- Shamu applies conditional gates to reconstruct D's state.

## ✨ Features
- Custom input state preparation (arbitrary single-qubit states).
- Simulation with Aer (shots or statevector).
- Circuit visualization and result histograms.
- Interactive Jupyter notebook with step-by-step explanations.

## 🔧 Install
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt