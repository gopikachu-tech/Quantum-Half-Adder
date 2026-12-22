import os
import matplotlib.pyplot as plt

from qiskit import transpile
from qiskit_aer import AerSimulator
from qiskit.visualization import plot_histogram

from half_adder import create_half_adder


# STEP 1: Get inputs from the user

print("\n===================================")
print("       QUANTUM HALF-ADDER")
print("===================================")

A = int(input("Enter first bit (A): "))
B = int(input("Enter second bit (B): "))

# Validate inputs
if A not in (0, 1) or B not in (0, 1):
    raise ValueError("Please enter only 0 or 1.")


# STEP 2: Create the quantum circuit

qc = create_half_adder(A, B)


# STEP 3: Display the circuit

print("\nQuantum Circuit:")
print(qc.draw())


# STEP 4: Save the circuit diagram

os.makedirs("results", exist_ok=True)

qc.draw(
    output="mpl",
    filename="results/circuit_diagram.png"
)


# STEP 5: Create the quantum simulator

simulator = AerSimulator()


# STEP 6: Compile the circuit

compiled_circuit = transpile(qc, simulator)


# STEP 7: Execute the circuit

job = simulator.run(
    compiled_circuit,
    shots=1024
)

result = job.result()

counts = result.get_counts()


# STEP 8: Calculate expected outputs

expected_sum = A ^ B
expected_carry = A & B


# STEP 9: Display results

print("\n===================================")
print("           RESULTS")
print("===================================")

print("Input A:", A)
print("Input B:", B)

print("Expected Sum:", expected_sum)
print("Expected Carry:", expected_carry)

print("Measurement Counts:", counts)

print("===================================")


# STEP 10: Generate histogram

histogram = plot_histogram(counts)

histogram.savefig("results/histogram.png")

plt.show()


# STEP 11: Save test results

with open("results/test_results.txt", "w") as file:

    file.write("QUANTUM HALF-ADDER RESULTS\n")
    file.write("==========================\n")

    file.write(f"Input A: {A}\n")
    file.write(f"Input B: {B}\n")

    file.write(f"Expected Sum: {expected_sum}\n")
    file.write(f"Expected Carry: {expected_carry}\n")

    file.write(f"Measurement Counts: {counts}\n")


print("\nResults saved successfully!")