# Import required libraries
from qiskit import transpile
from qiskit_aer import AerSimulator

# Import our half-adder circuit
from half_adder import create_half_adder


def run_tests():

    # Create quantum simulator
    simulator = AerSimulator()

    # All possible input combinations
    test_inputs = [
        (0, 0),
        (0, 1),
        (1, 0),
        (1, 1)
    ]

    print("\nQUANTUM HALF-ADDER TESTING")
    print("-" * 45)

    # Run every test case
    for A, B in test_inputs:

        # Create circuit for the current inputs
        qc = create_half_adder(A, B)

        # Compile circuit for the simulator
        compiled_circuit = transpile(qc, simulator)

        # Execute circuit
        job = simulator.run(
            compiled_circuit,
            shots=100
        )

        # Get measurement results
        result = job.result()
        counts = result.get_counts()

        # Expected output
        expected_sum = A ^ B
        expected_carry = A & B

        # Expected measurement string: Carry followed by Sum
        expected = f"{expected_carry}{expected_sum}"

        # Check whether the expected result was obtained
        passed = (
            len(counts) == 1
            and counts.get(expected, 0) == 100
        )

        print(f"\nInput A: {A}, Input B: {B}")
        print(f"Expected: {expected}")
        print(f"Actual:   {counts}")
        print("Status:", "PASSED" if passed else "FAILED")

    print("\n" + "-" * 45)
    print("TESTING COMPLETED")


# Execute tests when this file is run directly
if __name__ == "__main__":
    run_tests()