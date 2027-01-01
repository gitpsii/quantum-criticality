import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from src.hamiltonian import ising_hamiltonian

from src.eigensolver import symmetry_resolved_spectrum


# Experiment parameters
system_sizes = [4, 6, 8, 10]

g_values = np.linspace(0.05, 2.5, 100)

J = 1.0

results = []


# Calculate symmetry-resolved energy spectra
for N in system_sizes:

    print(f"Investigating N = {N}")

    for g in g_values:

        H = ising_hamiltonian(
            N=N,
            J=J,
            g=g,
            boundary="open"
        )

        spectra = symmetry_resolved_spectrum(
            H,
            N,
            k=2
        )

        even_energies = spectra[+1]
        odd_energies = spectra[-1]

        # Energy gaps
        parity_gap = odd_energies[0] - even_energies[0]

        even_gap = even_energies[1] - even_energies[0]

        results.append({
            "N": N,
            "g": g,
            "E0_even": even_energies[0],
            "E1_even": even_energies[1],
            "E0_odd": odd_energies[0],
            "parity_gap": parity_gap,
            "even_gap": even_gap
        })


# Convert results into a DataFrame
df = pd.DataFrame(results)

# Save numerical results
df.to_csv(
    "results/data/energy_gap_data.csv",
    index=False
)


# Plot 1: Parity-sector splitting
plt.figure(figsize=(9, 6))

for N in system_sizes:

    subset = df[df["N"] == N]

    plt.plot(
        subset["g"],
        subset["parity_gap"],
        label=f"N = {N}"
    )


plt.axvline(
    1.0,
    linestyle="--",
    label="Theoretical critical point"
)

plt.xlabel("Transverse field strength (g)")
plt.ylabel("Parity-sector energy splitting")

plt.title("Parity-sector splitting versus transverse field")

plt.legend()
plt.grid()

plt.tight_layout()

plt.savefig(
    "results/figures/parity_gap.png",
    dpi=300
)

plt.show()


# Plot 2: Even-sector excitation gap
plt.figure(figsize=(9, 6))

for N in system_sizes:

    subset = df[df["N"] == N]

    plt.plot(
        subset["g"],
        subset["even_gap"],
        label=f"N = {N}"
    )


plt.axvline(
    1.0,
    linestyle="--",
    label="Theoretical critical point"
)

plt.xlabel("Transverse field strength (g)")
plt.ylabel("Even-sector excitation gap")

plt.title("Even-sector excitation gap versus transverse field")

plt.legend()
plt.grid()

plt.tight_layout()

plt.savefig(
    "results/figures/even_sector_gap.png",
    dpi=300
)

plt.show()


print("\nExperiment completed.")
print("Numerical results saved to results/energy_gap_data.csv")