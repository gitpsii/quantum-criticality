import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from scipy.sparse.linalg import eigsh
from src.hamiltonian import ising_hamiltonian


def calculate_entanglement_entropy(ground_state, N):

    # Divide the chain into two equal subsystems
    N_A = N // 2
    N_B = N - N_A

    dim_A = 2**N_A
    dim_B = 2**N_B

    # Our Hamiltonian uses bit i for spin i.
    # Therefore, the lower N_A bits represent subsystem A.
    wavefunction = ground_state.reshape(dim_B, dim_A).T

    # Singular value decomposition
    U, singular_values, Vh = np.linalg.svd(
        wavefunction,
        full_matrices=False
    )

    # Eigenvalues of the reduced density matrix
    probabilities = singular_values**2

    # Numerical normalization check
    probabilities = probabilities / np.sum(probabilities)

    # Remove negligible values before taking logarithms
    probabilities = probabilities[probabilities > 1e-14]

    # Von Neumann entanglement entropy
    entropy = -np.sum(
        probabilities * np.log(probabilities)
    )

    return entropy


# Parameters
system_sizes = [4, 6, 8, 10, 12, 14, 16]

J = 1.0
g = 1.0

results = []

for N in system_sizes:

    print(f"Calculating entanglement for N = {N}")

    H = ising_hamiltonian(
        N=N,
        J=J,
        g=g,
        boundary="open"
    )

    # Calculate ground-state energy and eigenvector
    energies, states = eigsh(
        H,
        k=1,
        which="SA",
        tol=1e-10
    )

    ground_state = states[:, 0]

    # Calculate entropy
    entropy = calculate_entanglement_entropy(
        ground_state,
        N
    )

    results.append({
        "N": N,
        "entropy": entropy
    })


# Save results
df = pd.DataFrame(results)

df.to_csv(
    "results/data/entanglement_entropy_data.csv",
    index=False
)

print("\nNumerical results:")
print(df)


# Fit S = a*ln(N) + b
log_N = np.log(df["N"].to_numpy())
entropy = df["entropy"].to_numpy()

a, b = np.polyfit(log_N, entropy, 1)

print("\nLogarithmic scaling fit:")
print(f"Coefficient a = {a:.6f}")
print(f"Constant b = {b:.6f}")

print(f"Theoretical coefficient = {1/12:.6f}")


# Plot entropy against system size
plt.figure(figsize=(8, 5))

plt.plot(
    df["N"],
    df["entropy"],
    "o-",
    label="Numerical data"
)

plt.xlabel("System size N")
plt.ylabel("Entanglement entropy")
plt.title("Ground-state entanglement entropy at g = 1")
plt.grid(True)
plt.legend()

plt.savefig(
    "results/figures/entanglement_entropy.png",
    dpi=300
)

plt.show()


# Plot logarithmic scaling
plt.figure(figsize=(8, 5))

plt.plot(
    log_N,
    entropy,
    "o",
    label="Numerical data"
)

plt.plot(
    log_N,
    a * log_N + b,
    "--",
    label=f"Linear fit: a = {a:.4f}"
)

plt.xlabel("ln(N)")
plt.ylabel("Entanglement entropy")
plt.title("Logarithmic entanglement scaling")
plt.grid(True)
plt.legend()

plt.savefig(
    "results/figures/entanglement_scaling.png",
    dpi=300
)

plt.show()