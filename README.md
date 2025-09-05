# Quantum Teleportation Demo (Qiskit)

This project implements the quantum teleportation protocol:
- Ramu has an unknown qubit state.
- Ramu and Shamu share an entangled pair.
- Ramu performs Bell-state measurement and sends classical bits to Shamu.
- Shamu applies conditional gates to reconstruct D's state.

## 🔧 Install
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
