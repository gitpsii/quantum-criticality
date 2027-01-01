import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from src.hamiltonian import ising_hamiltonian
from src.eigensolver import symmetry_resolved_spectrum


# Parameters
system_sizes = [4, 6, 8, 10, 12, 14, 16]

J = 1.0
g = 1.0

results = []

# Calculate the critical-point gap
for N in system_sizes:

    print(f"Calculating N = {N}")

    H = ising_hamiltonian(
        N=N,
        J=J,
        g=g,
        boundary="open"
    )

    spectra = symmetry_resolved_spectrum(H, N, k=2)

    even_ground = spectra[+1][0]
    odd_ground = spectra[-1][0]

    gap = odd_ground - even_ground

    results.append({
        "N": N,
        "E0_even": even_ground,
        "E0_odd": odd_ground,
        "gap": gap
    })


# Store numerical results
df = pd.DataFrame(results)

df.to_csv(
    "results/data/critical_finite_size_data.csv",
    index=False
)

print("\nCalculated results:")
print(df)


# Fit gap = A * N^(-alpha)
log_N = np.log(df["N"].to_numpy())
log_gap = np.log(df["gap"].to_numpy())

slope, intercept = np.polyfit(log_N, log_gap, 1)

alpha = -slope
A = np.exp(intercept)

print(f"\nFitted scaling exponent alpha = {alpha:.6f}")
print(f"Fitted amplitude A = {A:.6f}")


# Plot 1: Gap against system size
plt.figure(figsize=(8, 5))

plt.plot(
    df["N"],
    df["gap"],
    "o-",
    label="Numerical data"
)

plt.xlabel("System size N")
plt.ylabel("Parity-sector splitting")
plt.title("Critical-point gap versus system size")
plt.grid(True)
plt.legend()

plt.savefig(
    "results/figures/critical_gap_vs_size.png",
    dpi=300
)

plt.show()


# Plot 2: Log-log scaling
plt.figure(figsize=(8, 5))

plt.plot(
    log_N,
    log_gap,
    "o",
    label="Numerical data"
)

plt.plot(
    log_N,
    slope * log_N + intercept,
    "--",
    label=f"Power-law fit: alpha = {alpha:.3f}"
)

plt.xlabel("ln(N)")
plt.ylabel("ln(Gap)")
plt.title("Finite-size scaling at the critical point")
plt.grid(True)
plt.legend()

plt.savefig(
    "results/figures/critical_gap_loglog.png",
    dpi=300
)

plt.show()