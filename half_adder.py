# Import QuantumCircuit from Qiskit
from qiskit import QuantumCircuit


def create_half_adder(A, B):

    # Validate the inputs
    if A not in (0, 1) or B not in (0, 1):
        raise ValueError("Inputs must be either 0 or 1")

    # Create a quantum circuit:
    # 4 qubits and 2 classical bits
    qc = QuantumCircuit(4, 2)

    # STEP 1: Prepare input A
    if A == 1:
        qc.x(0)

    # STEP 2: Prepare input B
    if B == 1:
        qc.x(1)

    # STEP 3: Calculate SUM using XOR
    qc.cx(0, 2)
    qc.cx(1, 2)

    # STEP 4: Calculate CARRY using AND
    qc.ccx(0, 1, 3)

    # STEP 5: Measure the outputs
    qc.measure(2, 0)
    qc.measure(3, 1)

    # Return the completed circuit
    return qc