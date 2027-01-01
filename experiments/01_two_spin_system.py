import numpy as np
import matplotlib.pyplot as plt

from src.hamiltonian import two_spin_hamiltonian


J = 1.0

# Transverse-field values
g_values = np.linspace(0, 3, 150)

energy_levels = []

for g in g_values:

    H = two_spin_hamiltonian(J=J, g=g)

    # Calculate eigenvalues
    energies = np.linalg.eigvalsh(H)

    energy_levels.append(energies)


energy_levels = np.array(energy_levels)

# Plot energy spectrum
plt.figure(figsize=(9, 6))

for i in range(4):
    plt.plot(
        g_values,
        energy_levels[:, i],
        label=f"Energy level {i}"
    )

plt.xlabel("Transverse field strength (g)")
plt.ylabel("Energy (E)")
plt.title("Energy spectrum of the two-spin Ising model")

plt.legend()
plt.grid()

plt.tight_layout()
plt.savefig("results/figures/two_spin_energy_spectrum.png", dpi=300)
plt.show()