import numpy as np
import pandas as pd

from scipy.linalg import eigh
from scipy.sparse.linalg import eigsh

from src.hamiltonian import ising_hamiltonian


# ------------------------------------------------
# Part 1: Compare sparse and dense diagonalisation
# ------------------------------------------------

small_system_sizes = [4, 6, 8]

J = 1.0
field_values = [0.5, 1.0, 1.5]

comparison_results = []

print("\nDENSE VS SPARSE EIGENVALUE COMPARISON")

for N in small_system_sizes:

    for g in field_values:

        H = ising_hamiltonian(
            N=N,
            J=J,
            g=g,
            boundary="open"
        )

        # Dense diagonalisation
        dense_energies = eigh(
            H.toarray(),
            eigvals_only=True
        )

        # Sparse diagonalisation
        sparse_energies, sparse_states = eigsh(
            H,
            k=2,
            which="SA",
            tol=1e-12
        )

        sparse_energies = np.sort(sparse_energies)

        difference = abs(
            dense_energies[0] - sparse_energies[0]
        )

        comparison_results.append({
            "N": N,
            "g": g,
            "dense_ground_energy": dense_energies[0],
            "sparse_ground_energy": sparse_energies[0],
            "absolute_difference": difference
        })


comparison_df = pd.DataFrame(comparison_results)

print(comparison_df.to_string(index=False))

comparison_df.to_csv(
    "results/data/dense_sparse_comparison.csv",
    index=False
)


# ------------------------------------------------
# Part 2: Eigenvector residual and normalization
# ------------------------------------------------

system_sizes = [4, 6, 8, 10, 12, 14, 16]

validation_results = []

print("\nEIGENVECTOR VALIDATION")

for N in system_sizes:

    H = ising_hamiltonian(
        N=N,
        J=J,
        g=1.0,
        boundary="open"
    )

    energies, states = eigsh(
        H,
        k=2,
        which="SA",
        tol=1e-12
    )

    order = np.argsort(energies)

    energies = energies[order]
    states = states[:, order]

    ground_energy = energies[0]
    ground_state = states[:, 0]

    # Check normalization
    norm = np.linalg.norm(ground_state)

    # Calculate eigenvalue equation residual
    residual = (
        H @ ground_state
        - ground_energy * ground_state
    )

    residual_norm = np.linalg.norm(residual)

    validation_results.append({
        "N": N,
        "ground_energy": ground_energy,
        "state_norm": norm,
        "residual_norm": residual_norm
    })


validation_df = pd.DataFrame(validation_results)

print(validation_df.to_string(index=False))

validation_df.to_csv(
    "results/data/eigenvector_validation.csv",
    index=False
)


print("\nValidation calculations completed.")