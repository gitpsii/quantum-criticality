# Finite-Size Scaling and Quantum Entanglement at the Quantum Critical Point of the Transverse-Field Ising Chain

A computational investigation of quantum phase transitions, energy-gap scaling and quantum entanglement in a one-dimensional spin chain.

## 1. Overview

Quantum phase transitions describe qualitative changes in a system's ground state as an external parameter varies at zero temperature.

This project investigates quantum criticality in the transverse-field Ising chain using numerical diagonalisation, symmetry analysis and finite-size scaling.

The central objective is to examine how the low-energy spectrum and ground-state entanglement evolve near the quantum critical point, and compare numerical observations with theoretical predictions.

## 2. Physical Model

The system is described by the transverse-field Ising Hamiltonian:

$$
H=-J\sum_{i=1}^{N-1}\sigma_i^z\sigma_{i+1}^z
-gJ\sum_{i=1}^{N}\sigma_i^x
$$

where:

- $N$ is the number of spins.
- $J$ is the nearest-neighbour interaction strength.
- $g$ is the dimensionless transverse-field parameter.
- $\sigma_i^x$ and $\sigma_i^z$ are Pauli operators acting on spin $i$.

The calculations primarily use open boundary conditions.

The thermodynamic-limit critical point is:

$$
g_c=1
$$

The model exhibits an ordered phase for $g<1$ and a paramagnetic phase for $g>1$.

## 3. Computational Methods

The Hamiltonian is constructed in the computational spin basis, whose dimension grows exponentially:

$$
\dim(\mathcal H)=2^N
$$

The project uses:

- Sparse matrix representations.
- Numerical eigenvalue calculations using SciPy.
- Global spin-flip symmetry and parity-sector decomposition.
- Ground-state entanglement entropy calculations.
- Finite-size scaling and power-law fitting.
- Analytical and limiting-case validation.

The global spin-flip operator is:

$$
P=\prod_{i=1}^{N}\sigma_i^x,
\qquad [H,P]=0
$$

This symmetry allows the Hamiltonian to be separated into even- and odd-parity sectors.

## 4. Research Questions

The investigation examines:

1. How does the ground-state energy vary with system size and transverse-field strength?
2. How does the energy spectrum behave near the critical point?
3. How does the parity-sector splitting scale with system size?
4. How does ground-state entanglement change across the physical regimes?
5. How closely do numerical results agree with theoretical predictions?
6. What role do finite-size corrections play in estimating critical behaviour?

## 5. Numerical Findings

### Critical energy-gap scaling

A power-law fit to the critical parity-sector splitting produced:

$$
\Delta_P(N)\propto N^{-\alpha}
$$

with the fitted exponent:

$$
\alpha\approx0.9353
$$

A finite-size correction improved the fit over the investigated system sizes.

### Critical-gap amplitude

The scaled quantity

$$
Q(N)=\frac{N\Delta_P(N)}{J}
$$

was compared with the theoretical asymptotic amplitude $\pi$.

Its numerical value increased from approximately 2.7784 at $N=4$ to 3.0452 at $N=16$, approaching the theoretical value:

$$
\pi\approx3.14159
$$

### Ground-state entanglement

Entanglement entropy was investigated across the ordered, critical and paramagnetic regimes. The numerical results show distinct system-size dependencies in these regimes.

These findings describe finite systems and are not presented as exact thermodynamic-limit measurements.

## 6. Validation

The implementation was checked through:

- Analytical comparison of the two-spin spectrum.
- Hamiltonian Hermiticity.
- Parity-sector orthogonality and spectral reconstruction.
- Dense-versus-sparse eigenvalue comparisons.
- Eigenvector normalisation and residual checks.
- Zero-field and strong-field limiting cases.

The automated test suite currently contains 13 passing tests.

## 7. Repository Structure

```text
quantum-criticality/
├── src/
│   ├── hamiltonian.py
│   └── eigensolver.py
├── experiments/
│   ├── 01_two_spin_system.py
│   ├── 02_system_size_comparison.py
│   └── ...
├── tests/
│   ├── test_hamiltonian.py
│   └── test_eigensolver.py
├── research/
│   └── research_log.md
├── results/
│   ├── data/
│   └── figures/
├── requirements.txt
├── .gitignore
└── README.md
```

## 8. Installation and Reproduction

Clone the repository:

```bash
git clone <YOUR_REPOSITORY_URL>
cd quantum-criticality
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run an experiment:

```bash
python -m experiments.10_critical_gap_amplitude
```

Run the automated test suite:

```bash
python -m pytest -q
```

Numerical datasets and generated figures are stored in `results/data/` and `results/figures/`, respectively.

The research log documents the investigation's hypotheses, computational decisions, validation procedures and observations.

---

**Language:** Python  
**Domain:** Computational quantum many-body physics
