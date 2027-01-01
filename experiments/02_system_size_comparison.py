import numpy as np
import matplotlib.pyplot as plt

from scipy.sparse.linalg import eigsh

from src.hamiltonian import ising_hamiltonian


# System sizes to investigate
system_sizes = [2, 4, 6, 8, 10]

# Transverse-field range
g_values = np.linspace(0, 3, 100)


plt.figure(figsize=(10, 6))

for N in system_sizes:

    ground_energies = []

    for g in g_values:

        H = ising_hamiltonian(
            N=N,
            J=1.0,
            g=g,
            boundary="open"
        )

        # Calculate the lowest eigenvalue
        energy = eigsh(
            H,
            k=1,
            which="SA",
            return_eigenvectors=False
        )[0]

        ground_energies.append(energy / N)

    plt.plot(
        g_values,
        ground_energies,
        label=f"N = {N}"
    )


plt.axvline(
    x=1,
    linestyle="--",
    label="Theoretical critical point"
)

plt.xlabel("Transverse field strength (g)")
plt.ylabel("Ground-state energy per spin (E₀/N)")

plt.title("Ground-state energy and system-size dependence")

plt.legend()
plt.grid()

plt.tight_layout()

plt.savefig(
    "results/figures/system_size_comparison.png",
    dpi=300
)

plt.show()