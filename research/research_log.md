# Research Log

## Project
Finite-Size Scaling and Quantum Entanglement at the Quantum Critical Point of the Transverse-Field Ising Chain.

## Experiment 01: Two-spin Hamiltonian construction
### Observations

1. Four energy eigenvalues were obtained, consistent
   with the four-dimensional Hilbert space.

2. At zero transverse field, the spectrum exhibits
   two pairs of degenerate energy levels.

3. Increasing the transverse field lifts the ground-state
   degeneracy.

4. The ground-state energy decreases while the highest
   energy increases.

5. The two intermediate energy levels remain constant
   throughout the investigated field range.

### Analytical validation

The numerical eigenvalues agree with the analytical
spectrum:

E = {-sqrt(1+4g²), -1, 1, sqrt(1+4g²)}

for J = 1.

### Conclusion

The numerical implementation successfully reproduces
the analytically derived two-spin energy spectrum.

The results demonstrate how transverse-field coupling
changes the energy spectrum and removes the ground-state
degeneracy.

This experiment validates the two-spin Hamiltonian
implementation but does not establish quantum criticality.

# Experiment 02: System-size dependence

### Observations

1. The ground-state energy per spin depends on
   the number of spins in the chain.

2. At zero transverse field, the numerical results
   approach -J as N increases.

3. The zero-field numerical results agree with
   the analytical expression:

   E0/N = -J(1 - 1/N)

4. The differences between the energy curves
   become smaller for larger system sizes.

5. No discontinuity is visually apparent at g = 1
   for the investigated finite systems.

### Findings

The ground-state energy per spin exhibits
finite-size dependence.

Its behaviour at zero transverse field agrees
with the analytical prediction for an open chain.

### Interpretation

Increasing system size reduces the relative
contribution of boundary effects to the
ground-state energy per spin.

The smooth finite-size energy curves demonstrate
why additional observables are required to
investigate quantum criticality.

### Limitations

The investigated system sizes are relatively small.

Ground-state energy alone does not provide
a sufficiently sensitive identification of
the quantum critical point.

# Experiment 03: Symmetry-resolved energy-gap analysis
### Initial observations: Parity-sector splitting

The parity-sector splitting was calculated for open chains
with N = 4, 6, 8, and 10 spins over the transverse-field
range 0.05 <= g <= 2.5.

The following trends were observed:

1. In the weak-field regime (g < 1), the parity splitting
   decreases significantly with increasing system size.

2. Near the theoretical critical point g = 1, the splitting
   changes rapidly, but no discontinuity is observed in the
   finite-size results.

3. In the strong-field regime (g > 1), the splitting
   increases with transverse-field strength, while the
   curves for larger system sizes become progressively
   closer.

### Preliminary interpretation

The suppression of parity splitting in the weak-field
regime is consistent with the emergence of nearly
degenerate parity states associated with the two
ferromagnetically ordered configurations.

The finite-size curves do not independently establish
the thermodynamic phase transition. Further investigation
of excitation gaps and system-size dependence is required.

### Pending

Compare the parity-sector splitting with the even-sector
excitation gap and investigate their behaviour near g = 1.

# Experiment 04
### Numerical observations

At the theoretical critical point g = 1, the parity-sector
splitting was calculated for N = 4, 6, 8, 10, 12, 14, 16.

The gap decreases monotonically with increasing system size.

A power-law fit of the form

    Delta_P(N) = A * N^(-alpha)

gave the numerical exponent:

    alpha = 0.935

The product N * Delta_P(N) also approaches approximately
3 over the investigated system sizes.

### Interpretation

The numerical results are consistent with an inverse
system-size dependence of the parity-sector splitting.

The theoretical asymptotic prediction is:

    Delta_P(N) proportional to N^(-1)

The fitted exponent is close to the predicted value.
The remaining deviation may arise from finite-size
corrections and the limited range of system sizes.

### Limitations

Only seven system sizes were investigated.
The fitted exponent may depend on the range of system
sizes included in the fit.

A more detailed scaling analysis would be needed to
quantify finite-size corrections.

### Conclusion

The numerical investigation provides evidence consistent
with the expected critical-point gap closing as the
system approaches the thermodynamic limit.

## Experiment 05 — Entanglement entropy

### Objective

Investigate the scaling of ground-state entanglement entropy
at the theoretical critical point g = 1.

### Method

The spin chain was divided into two equal subsystems.
The ground-state wavefunction was reshaped into a
coefficient matrix, and singular value decomposition
was used to obtain the eigenvalues of the reduced
density matrix.

The von Neumann entropy was calculated as:

S_A = -sum(p_i * ln(p_i))

System sizes investigated:

N = 4, 6, 8, 10, 12, 14, 16.

### Observations

The entanglement entropy increases monotonically
with system size.

A linear fit against ln(N) gives:

a_numerical = 0.0997

The theoretical coefficient for the critical
Ising model with open boundaries is:

a_theoretical = 1/12 = 0.08333

### Interpretation

The entropy exhibits approximately logarithmic
growth with system size.

The fitted coefficient is higher than the
theoretical asymptotic prediction.

Finite-size corrections and the limited system-size
range may contribute to this discrepancy.

### Conclusion

The numerical results provide evidence of
logarithmic entanglement growth at the critical point.

However, the accuracy of the extracted coefficient
requires further investigation using larger systems
or a more detailed finite-size analysis.

## Experiment 06 — Entanglement across physical regimes

### Objective

Compare ground-state entanglement entropy in the
ferromagnetic, critical and paramagnetic regimes.

### Parameters

Open boundary conditions.

System sizes:
N = 4, 6, 8, 10, 12, 14, 16.

Transverse-field values:
g = 0.5, 1.0, 1.5.

### Observations

1. At g = 0.5, entropy increases initially and
   approaches approximately 0.693.

2. At g = 1.0, entropy continues increasing over
   the investigated system sizes.

3. At g = 1.5, entropy remains comparatively small
   and approaches approximately 0.154.

### Interpretation

The ferromagnetic-phase entropy approaches ln(2).
This is consistent with the symmetry-preserving
superposition of the two ordered configurations
in a finite chain.

At the critical point, entropy exhibits continued
growth with system size, consistent with the
expected logarithmic scaling.

In the paramagnetic phase, entropy approaches
a small bounded value, consistent with an
area-law regime.

### Conclusion

The three regimes exhibit distinctly different
entanglement behaviour.

The results are consistent with the distinction
between bounded entanglement away from criticality
and logarithmic entanglement growth at criticality.

### Limitations

The investigated system sizes are relatively small.
The apparent saturation values should not be
treated as exact thermodynamic-limit values.

Further finite-size analysis would be necessary
to establish the asymptotic behaviour quantitatively.

## Stage 7 — Numerical validation

### Task A: Eigensolver validation

Objective:

Assess the numerical reliability of the sparse
eigensolver used in the previous experiments.

Validation methods:

1. Compare sparse and dense ground-state energies
   for small system sizes.

2. Calculate the norm of the ground-state eigenvector.

3. Calculate the residual of the numerical
   eigenvalue equation:

   r = ||H|psi> - E|psi>||.

The investigation will establish whether the
numerical eigensolver provides sufficiently
accurate eigenvalues and eigenvectors for the
subsequent physical analysis.

Results and conclusions: Pending.

### Task A — Eigensolver validation

#### Dense versus sparse diagonalisation

Ground-state energies obtained using dense and sparse
diagonalisation were compared for N = 4, 6, 8 and
g = 0.5, 1.0, 1.5.

The maximum absolute difference was:

3.02 × 10^-14

The two methods therefore produced practically
identical ground-state energies.

#### Eigenvector normalization

The calculated ground-state eigenvectors had
norms approximately equal to 1 for all investigated
system sizes.

#### Eigenvalue equation residual

The residual was calculated using:

r = ||H|psi> - E|psi>||

The maximum observed residual was:

4.35 × 10^-14

#### Conclusion

The sparse eigensolver demonstrates excellent
numerical agreement with dense diagonalisation
for the tested systems.

The normalization and residual checks also
confirm that the calculated ground states satisfy
the expected numerical eigenvalue conditions.

These results support the reliability of the
eigensolver used in the subsequent investigations.

### Task B — Finite-size correction analysis

Two scaling models were compared.

Model 1:

Delta_P(N) = A*N^(-alpha)

Model 2:

Delta_P(N) = A/N + B/N^2

#### Pure power-law results

Using all system sizes:

alpha = 0.935271

The exponent was also estimated using progressively
larger minimum system sizes:

N >= 4:  alpha = 0.935271
N >= 6:  alpha = 0.948075
N >= 8:  alpha = 0.955464
N >= 10: alpha = 0.960416

The fitted exponent moves towards the theoretical
asymptotic prediction alpha = 1 as smaller systems
are excluded.

#### Finite-size correction results

Leading coefficient:

A = 3.129665

Correction coefficient:

B = -1.407563

The resulting fitting function is:

Delta_P(N) = 3.129665/N - 1.407563/N^2

RMSE comparison:

Pure power law: 2.82978e-3
Correction model: 1.99612e-4

The correction model produces a substantially
smaller fitting error.

#### Interpretation

The results indicate that finite-size corrections
influence the exponent extracted from the pure
power-law fit.

The systematic movement of the fitted exponent
towards 1 when smaller systems are excluded is
consistent with the expected asymptotic scaling.

The correction model describes the available
numerical data more accurately, although its
additional parameter and limited data range must
be considered.

#### Conclusion

The numerical results are consistent with
inverse-system-size scaling at criticality,
with observable finite-size corrections.

### Task C — Physical limiting-case validation

Two analytically understood limits were investigated.

#### 1. Zero transverse-field limit

At g = 0, the theoretical ground-state energy
for an open chain is:

E0 = -J(N-1)

Numerical results for N = 4, 6, 8 agreed
exactly with the theoretical values.

The ground-state degeneracy was two in every case.

This confirms that the Hamiltonian reproduces
the expected ferromagnetic zero-field limit.

#### 2. Strong transverse-field limit

For g >> 1, the leading-order ground-state
energy is:

E0 ≈ -gJN

The scaled energy E0/(gJN) was investigated.

As g increased from 5 to 20, the scaled energy
approached -1 for every investigated system size.

The small deviation from -1 is consistent with
the interaction contribution.

Second-order perturbation theory predicts:

E0 ≈ -gJN - (N-1)J/(4g)

The numerical behaviour is consistent with
this correction.

#### Conclusion

Both physical limiting cases were reproduced
successfully.

Together with the eigensolver validation,
these tests provide additional evidence that
the numerical implementation is physically
and computationally consistent.

## Experiment 10 — Critical gap amplitude convergence

### Objective

Investigate the amplitude of the critical-point
parity-sector splitting and compare it with
the theoretical finite-size prediction.

### Method

The scaled quantity was calculated:

Q(N) = N * Delta_P(N) / J

For the critical transverse field g = 1,
the expected asymptotic behaviour is:

Delta_P(N) ~ pi*J/N

Therefore:

Q(N) -> pi as N -> infinity.

### Numerical observations

N = 4:  Q = 2.7784
N = 6:  Q = 2.8929
N = 8:  Q = 2.9526
N = 10: Q = 2.9892
N = 12: Q = 3.0139
N = 14: Q = 3.0318
N = 16: Q = 3.0452

The scaled gap increases monotonically over
the investigated system sizes.

It approaches the theoretical amplitude
pi = 3.14159 from below.

### Interpretation

The observed behaviour is consistent with
the predicted inverse-system-size scaling
of the critical parity-sector splitting.

The remaining difference from pi is consistent
with finite-size corrections.

### Conclusion

The numerical amplitude analysis provides
additional evidence supporting the expected
critical finite-size scaling.

The investigated system sizes are insufficient
to establish the thermodynamic-limit amplitude
with high precision.

### Additional quantitative analysis

The difference between the numerical scaled gap
and the theoretical amplitude was examined.

The difference decreases monotonically from
0.36322 at N = 4 to 0.09635 at N = 16.

The trend is approximately consistent with
a correction proportional to 1/N.

This suggests the finite-size form:

Delta_P(N) ≈ pi*J/N - C*J/N^2

The observation is consistent with the correction
structure investigated in Experiment 08.

The limited system-size range prevents a precise
determination of the thermodynamic-limit amplitude.


### Objective
Construct the Hamiltonian for a two-spin transverse-field Ising system and verify its mathematical properties.

### Physical model
H = -J σz(1)σz(2) - gJ[σx(1) + σx(2)]

### Initial hypotheses
1. The Hamiltonian should be Hermitian.
2. At zero transverse field, the Hamiltonian should be diagonal in the computational basis.
3. Increasing the transverse field should mix computational-basis spin configurations.

### Computational method
- Constructed individual spin operators using Kronecker products.
- Combined the operators to construct the Hamiltonian.
- Calculated eigenvalues using NumPy.
- Tested Hermiticity and limiting behaviour.

### Observations
To be completed after running the experiment.

### Unexpected results / failures
To be documented if encountered.

### Conclusions
To be completed after examining the numerical results.