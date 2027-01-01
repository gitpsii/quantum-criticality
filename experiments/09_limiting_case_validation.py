import numpy as np
import pandas as pd

from scipy.linalg import eigvalsh
from scipy.sparse.linalg import eigsh

from src.hamiltonian import ising_hamiltonian


J = 1.0

# -----------------------------------------
# Test 1: Zero transverse field
# -----------------------------------------

system_sizes = [4, 6, 8]

zero_field_results = []

print("\nZERO-FIELD LIMIT")

for N in system_sizes:

    H = ising_hamiltonian(
        N=N,
        J=J,
        g=0.0,
        boundary="open"
    )

    # Dense diagonalisation for small systems
    energies = eigvalsh(H.toarray())

    numerical_ground_energy = energies[0]

    theoretical_ground_energy = -J * (N - 1)

    # Count degenerate ground states
    degeneracy = np.sum(
        np.isclose(
            energies,
            theoretical_ground_energy,
            atol=1e-10
        )
    )

    error = abs(
        numerical_ground_energy
        - theoretical_ground_energy
    )

    zero_field_results.append({
        "N": N,
        "numerical_energy": numerical_ground_energy,
        "theoretical_energy": theoretical_ground_energy,
        "error": error,
        "ground_state_degeneracy": degeneracy
    })


zero_df = pd.DataFrame(zero_field_results)

print(zero_df.to_string(index=False))


# -----------------------------------------
# Test 2: Strong transverse field
# -----------------------------------------

system_sizes = [4, 8, 12, 16]

field_values = [5.0, 10.0, 20.0]

strong_field_results = []

print("\nSTRONG-FIELD LIMIT")

for N in system_sizes:

    for g in field_values:

        H = ising_hamiltonian(
            N=N,
            J=J,
            g=g,
            boundary="open"
        )

        energies, states = eigsh(
            H,
            k=1,
            which="SA",
            tol=1e-11
        )

        numerical_energy = energies[0]

        theoretical_leading_energy = -g * J * N

        scaled_energy = (
            numerical_energy
            / (g * J * N)
        )

        strong_field_results.append({
            "N": N,
            "g": g,
            "numerical_energy": numerical_energy,
            "leading_order_energy": theoretical_leading_energy,
            "scaled_energy": scaled_energy
        })


strong_df = pd.DataFrame(strong_field_results)

print(strong_df.to_string(index=False))


# Save results

zero_df.to_csv(
    "results/data/zero_field_validation.csv",
    index=False
)

strong_df.to_csv(
    "results/data/strong_field_validation.csv",
    index=False
)

print("\nLimiting-case validation completed.")