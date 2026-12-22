# Quantum Half-Adder – Experimental Observations

## 1. Objective
To implement a half-adder using quantum gates and verify its output using a quantum simulator.

## 2. Test Results

| Input A | Input B | Expected Sum | Expected Carry | Status |
|---|---|---|---|---|
| 0 | 0 | 0 | 0 | PASSED |
| 0 | 1 | 1 | 0 | PASSED |
| 1 | 0 | 1 | 0 | PASSED |
| 1 | 1 | 0 | 1 | PASSED |

## 3. Observations
- The X gate was used to prepare input qubits in the required states.
- CNOT gates were used to calculate the XOR operation for Sum.
- The Toffoli gate was used to calculate the AND operation for Carry.
- All four input combinations produced the expected results.
- The Aer simulator successfully executed the quantum circuits.

## 4. Conclusion
The quantum half-adder was successfully implemented and tested using Qiskit and Qiskit Aer. All four test cases passed, confirming that the circuit produces the correct half-adder outputs for computational-basis inputs.