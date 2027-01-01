import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


# Load previously calculated critical-point data
df = pd.read_csv(
    "results/data/critical_finite_size_data.csv"
)

N = df["N"].to_numpy(dtype=float)
gap = df["gap"].to_numpy(dtype=float)


# ---------------------------------------
# Model 1: Pure power-law fit
# ---------------------------------------

log_N = np.log(N)
log_gap = np.log(gap)

slope, intercept = np.polyfit(
    log_N,
    log_gap,
    1
)

alpha = -slope
A_power = np.exp(intercept)

gap_power = A_power * N**(-alpha)


# ---------------------------------------
# Model 2: Leading term + correction
# ---------------------------------------

# Delta = A/N + B/N^2

design_matrix = np.column_stack([
    1 / N,
    1 / N**2
])

coefficients, residuals, rank, singular_values = (
    np.linalg.lstsq(
        design_matrix,
        gap,
        rcond=None
    )
)

A, B = coefficients

gap_corrected = (
    A / N + B / N**2
)


# ---------------------------------------
# Calculate fitting errors
# ---------------------------------------

rmse_power = np.sqrt(
    np.mean((gap - gap_power)**2)
)

rmse_corrected = np.sqrt(
    np.mean((gap - gap_corrected)**2)
)


# ---------------------------------------
# Print results
# ---------------------------------------

print("\nPURE POWER-LAW FIT")

print(f"Exponent alpha = {alpha:.6f}")
print(f"Amplitude A = {A_power:.6f}")
print(f"RMSE = {rmse_power:.8e}")


print("\nFINITE-SIZE CORRECTION FIT")

print(f"Leading coefficient A = {A:.6f}")
print(f"Correction coefficient B = {B:.6f}")
print(f"RMSE = {rmse_corrected:.8e}")


# ---------------------------------------
# Investigate exponent stability
# ---------------------------------------

print("\nPOWER-LAW FITS USING DIFFERENT SIZE RANGES")

for minimum_N in [4, 6, 8, 10]:

    mask = N >= minimum_N

    slope_subset, intercept_subset = np.polyfit(
        np.log(N[mask]),
        np.log(gap[mask]),
        1
    )

    print(
        f"N >= {minimum_N}: "
        f"alpha = {-slope_subset:.6f}"
    )


# ---------------------------------------
# Plot comparison
# ---------------------------------------

plt.figure(figsize=(8, 5))

plt.plot(
    N,
    gap,
    "o",
    label="Numerical data"
)

plt.plot(
    N,
    gap_power,
    "--",
    label=f"Power law: alpha = {alpha:.3f}"
)

plt.plot(
    N,
    gap_corrected,
    "-.",
    label="Power law with finite-size correction"
)

plt.xlabel("System size N")
plt.ylabel("Critical-point parity splitting")

plt.title("Comparison of finite-size scaling models")

plt.grid(True)
plt.legend()

plt.savefig(
    "results/figures/scaling_correction_comparison.png",
    dpi=300
)

plt.show()