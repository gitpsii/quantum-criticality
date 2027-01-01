import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from scipy.sparse.linalg import eigsh

from src.hamiltonian import ising_hamiltonian


def calculate_entanglement_entropy(ground_state, N):

    N_A = N // 2

    dim_A = 2**N_A
    dim_B = 2**(N - N_A)

    wavefunction = ground_state.reshape(
        dim_B, dim_A
    ).T

    singular_values = np.linalg.svd(
        wavefunction,
        compute_uv=False
    )

    probabilities = singular_values**2
    probabilities /= probabilities.sum()

    probabilities = probabilities[
        probabilities > 1e-14
    ]

    return -np.sum(
        probabilities * np.log(probabilities)
    )


# System parameters
system_sizes = [4, 6, 8, 10, 12, 14, 16]

field_values = [0.5, 1.0, 1.5]

J = 1.0

results = []

for g in field_values:

    print(f"\nInvestigating g = {g}")

    for N in system_sizes:

        print(f"  N = {N}")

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
            tol=1e-10
        )

        ground_state = states[:, 0]

        entropy = calculate_entanglement_entropy(
            ground_state,
            N
        )

        results.append({
            "N": N,
            "g": g,
            "entropy": entropy
        })


# Save numerical data
df = pd.DataFrame(results)

df.to_csv(
    "results/data/entanglement_phase_comparison.csv",
    index=False
)

print("\nResults:")
print(df)


# Plot entropy versus system size
plt.figure(figsize=(9, 6))

for g in field_values:

    subset = df[df["g"] == g]

    plt.plot(
        subset["N"],
        subset["entropy"],
        "o-",
        label=f"g = {g}"
    )

plt.xlabel("System size N")
plt.ylabel("Entanglement entropy")
plt.title("Entanglement across the three physical regimes")
plt.grid(True)
plt.legend()

plt.savefig(
    "results/figures/entanglement_phase_comparison.png",
    dpi=300
)

plt.show()


# Log-log-style horizontal coordinate:
# Entropy against ln(N)
plt.figure(figsize=(9, 6))

for g in field_values:

    subset = df[df["g"] == g]

    plt.plot(
        np.log(subset["N"]),
        subset["entropy"],
        "o-",
        label=f"g = {g}"
    )

plt.xlabel("ln(N)")
plt.ylabel("Entanglement entropy")
plt.title("Entanglement scaling across physical regimes")
plt.grid(True)
plt.legend()

plt.savefig(
    "results/figures/entanglement_phase_comparison_log.png",
    dpi=300
)

plt.show()