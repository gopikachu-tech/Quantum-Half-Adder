# Quantum Half-Adder & Logic Gates

## Project Overview

This project demonstrates the implementation of a Quantum Half-Adder using Python, Qiskit, and Qiskit Aer. It explores how quantum logic gates can be used to perform basic binary arithmetic operations through a quantum circuit.

The circuit takes two binary inputs (A and B) and generates two outputs: Sum and Carry.

## Problem Statement

Traditional digital circuits use classical logic gates to perform binary arithmetic. This project explores how the same half-adder functionality can be represented using quantum gates. It aims to demonstrate the application of quantum computing concepts in basic arithmetic circuit design and verify the correctness of the resulting outputs through quantum circuit simulation.

## Objectives

- Implement a half-adder using quantum gates.
- Understand the functionality of quantum logic gates.
- Calculate Sum and Carry using quantum circuit operations.
- Simulate the circuit using Qiskit Aer.
- Verify the circuit using all four possible binary input combinations.

## Technologies Used

- **Python:** Programming language.
- **Qiskit:** Quantum circuit creation and implementation.
- **Qiskit Aer:** Quantum circuit simulation.
- **Matplotlib:** Circuit and simulation result visualization.

## Quantum Gates Used

| Gate | Purpose |
|---|---|
| X Gate | Flips the qubit to prepare an input value of 1. |
| CNOT (CX) | Performs the XOR operation for Sum. |
| Toffoli (CCX) | Performs the AND operation for Carry. |
| Measurement | Records quantum outputs as classical bits. |

## Half-Adder Truth Table

| Input A | Input B | Sum | Carry |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 0 | 1 | 1 | 0 |
| 1 | 0 | 1 | 0 |
| 1 | 1 | 0 | 1 |

**Logic equations:**
- Sum = A XOR B
- Carry = A AND B

## Project Structure

```text
Quantum-Half-Adder/
│
├── main.py
├── half_adder.py
├── test_cases.py
├── requirements.txt
├── README.md
│
├── docs/
│   ├── observations.md
│   └── project_notes.md
│
└── results/
    ├── circuit_diagram.png
    ├── histogram.png
    └── test_results.txt
```

## Installation and Execution

**1. Clone the repository**

```bash
git clone https://github.com/gopikachu-tech/Quantum-Half-Adder.git
cd Quantum-Half-Adder
```

**2. Install the required libraries**

```bash
pip install -r requirements.txt
pip install pylatexenc
```

**3. Run the project**

```bash
python main.py
```

Enter the two binary inputs when prompted.

**4. Run the test cases**

```bash
python test_cases.py
```

## Results and Verification

The quantum half-adder circuit was simulated using Qiskit Aer.

All four possible binary input combinations were tested, and the outputs matched the expected half-adder truth table.

The simulation results, circuit diagram, and histogram are available in the `results/` directory.

## Limitations

- The project uses a quantum simulator rather than actual quantum hardware.
- It demonstrates basic quantum circuit implementation and does not establish a computational speed advantage over classical circuits.
- The implementation focuses on computational-basis inputs and half-adder functionality.

## Future Scope

- Extend the implementation to a quantum full-adder.
- Explore additional quantum arithmetic circuits.
- Investigate execution on real quantum hardware.
- Explore more advanced quantum circuit optimization techniques.

## Author

**gopika D**  
