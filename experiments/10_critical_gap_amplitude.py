import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


# Load existing critical-point data
df = pd.read_csv(
    "results/data/critical_finite_size_data.csv"
)

N = df["N"].to_numpy(dtype=float)
gap = df["gap"].to_numpy(dtype=float)

J = 1.0

# Calculate the scaled gap
scaled_gap = N * gap / J

# Theoretical asymptotic amplitude
theoretical_amplitude = np.pi

print("\nCRITICAL GAP AMPLITUDE ANALYSIS")

print(f"Theoretical amplitude pi = {theoretical_amplitude:.8f}")

for n, value in zip(N, scaled_gap):

    print(
        f"N = {int(n):2d} | "
        f"N*Delta/J = {value:.8f} | "
        f"Difference from pi = "
        f"{abs(value - theoretical_amplitude):.8f}"
    )


# Save results
df["scaled_gap"] = scaled_gap

df.to_csv(
    "results/data/critical_gap_amplitude.csv",
    index=False
)


# Plot
plt.figure(figsize=(8, 5))

plt.plot(
    N,
    scaled_gap,
    "o-",
    label="Numerical data"
)

plt.axhline(
    theoretical_amplitude,
    linestyle="--",
    label="Theoretical amplitude: pi"
)

plt.xlabel("System size N")
plt.ylabel("N × Gap / J")

plt.title("Critical gap amplitude convergence")

plt.grid(True)
plt.legend()

plt.tight_layout()

plt.savefig(
    "results/figures/critical_gap_amplitude.png",
    dpi=300
)

plt.show()