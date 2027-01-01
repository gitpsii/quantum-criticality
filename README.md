# quantum-criticality

# Finite-Size Scaling and Quantum Entanglement at the Quantum Critical Point of the Transverse-Field Ising Chain

A computational investigation of quantum phase transitions, energy-gap scaling and ground-state entanglement in the one-dimensional transverse-field Ising model.

## 1. Overview

Quantum phase transitions occur when a system undergoes a qualitative change in its ground state as a parameter in its Hamiltonian is varied, even at zero temperature.

This project investigates quantum criticality in the one-dimensional transverse-field Ising chain using numerical diagonalisation and finite-size scaling.

The central objective is to understand how the energy spectrum and quantum entanglement evolve with system size, particularly near the quantum critical point.

The investigation combines analytical predictions with numerical calculations to examine finite-size effects and the approach towards thermodynamic-limit behaviour.

## 2. Physical Model

The system is described by the transverse-field Ising Hamiltonian:

\[
H=-J\sum_{i=1}^{N-1}\sigma_i^z\sigma_{i+1}^z
-gJ\sum_{i=1}^{N}\sigma_i^x
\]

where:

- \(N\) is the number of spins.
- \(J\) is the nearest-neighbour Ising interaction strength.
- \(g\) is the dimensionless transverse-field parameter.
- \(\sigma_i^x\) and \(\sigma_i^z\) are Pauli operators acting on spin \(i\).

The calculations primarily use open boundary conditions.

For this convention, the thermodynamic-limit critical point occurs at:

\[
g_c=1.
\]

The model exhibits two distinct phases:

- **Ordered phase (\(g<1\)):** The Ising interaction favours alignment along the \(z\)-direction.
- **Paramagnetic phase (\(g>1\)):** The transverse field favours alignment along the \(x\)-direction.

At \(g=1\), the system undergoes a quantum phase transition in the thermodynamic limit.

## 3. Computational Methodology

The Hamiltonian is constructed in the computational spin basis, whose dimension grows exponentially:

\[
\dim(\mathcal H)=2^N.
\]

Sparse matrix representations are used to reduce memory requirements.

The lowest-energy eigenstates are calculated using sparse eigensolvers rather than complete dense diagonalisation for the main calculations.

The implementation also exploits the global spin-flip symmetry:

\[
P=\prod_{i=1}^{N}\sigma_i^x,
\]

which commutes with the Hamiltonian:

\[
[H,P]=0.
\]

This allows the Hamiltonian to be decomposed into even- and odd-parity sectors.

The resulting eigenvalues are used to investigate energy-gap behaviour and ground-state properties.

## 4. Research Questions

The investigation addresses the following questions:

1. How does the ground-state energy change with transverse-field strength and system size?
2. How does the low-energy spectrum evolve near the critical point?
3. How does the parity-sector splitting scale with system size?
4. How does ground-state entanglement differ between the ordered, critical and paramagnetic regimes?
5. To what extent do numerical results agree with analytical predictions?
6. How significant are finite-size corrections in estimating critical behaviour?

## 5. Numerical Investigations

The project contains ten computational experiments covering:

- Construction and validation of the two-spin Hamiltonian.
- Ground-state energy calculations for different system sizes.
- Low-energy
