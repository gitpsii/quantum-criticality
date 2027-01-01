# Finite-Size Scaling and Quantum Entanglement at the Quantum Critical Point of the Transverse-Field Ising Chain

## 1. Abstract

The transverse-field Ising chain is a useful model for studying quantum phase transitions in interacting many-body systems. It exhibits a transition between a ferromagnetically ordered phase and a paramagnetic phase as the strength of an external transverse field is varied.

In this project, finite chains were studied using numerical diagonalisation. The Hamiltonian was constructed using sparse matrices, and its global spin-flip symmetry was used to separate the spectrum into even and odd parity sectors. Ground-state energies, parity gaps and entanglement entropy were calculated for different field strengths and system sizes.

The numerical implementation was checked against analytical results for a two-spin system, limiting-field behaviour, dense diagonalisation and eigenvector residuals. At the critical point, the scaled parity gap approaches the predicted value of $\pi$ as the system size increases. A finite-size correction was also included to examine the deviation from the leading scaling law.

The entanglement calculation produced logarithmic finite-size behaviour, although its fitted coefficient did not agree with the expected asymptotic value. This discrepancy is retained as an unresolved limitation rather than treated as a successful extraction of the central charge.

The results show how numerical calculations on finite chains can reveal the characteristic behaviour of a quantum critical system, while also illustrating the importance of finite-size corrections and independent numerical checks.

---

## 2. Introduction and Physical Motivation

A quantum phase transition occurs when the ground state of a system changes qualitatively as a parameter in its Hamiltonian is varied. Unlike an ordinary thermal phase transition, it does not require a change in temperature. It can occur at zero temperature as a consequence of quantum fluctuations.

The transverse-field Ising model provides a relatively simple setting in which to investigate this phenomenon.

Consider a chain of interacting spin-$1/2$ particles. The interaction between neighbouring spins favours alignment along the $z$-direction. An external magnetic field, applied along the perpendicular $x$-direction, competes with this tendency.

The resulting behaviour depends on the relative strength of the two contributions.

When the transverse field is weak, the interaction dominates and the system favours ferromagnetic ordering. When the field is strong, the spins tend to align with the field, producing a paramagnetic ground state.

For the Hamiltonian considered here, the transition occurs at

$$
g_c=1.
$$

The main question of this investigation is:

**How does the quantum critical behaviour of the transverse-field Ising chain appear in finite systems, particularly through its energy spectrum and ground-state entanglement?**

An infinite chain cannot be treated directly using exact numerical diagonalisation. Instead, finite chains of increasing length are studied. Their numerical behaviour can then be compared with the theoretical predictions for the thermodynamic system.

This is the basis of finite-size scaling.

---

## 3. Theoretical Background

### 3.1 The competing terms

The Ising interaction favours neighbouring spins pointing in the same direction along the $z$-axis:

$$
H_{\mathrm{int}}=-J\sum_{i=1}^{N-1}\sigma_i^z\sigma_{i+1}^z.
$$

Here, $J>0$ is the interaction strength.

The transverse field acts independently on each spin:

$$
H_{\mathrm{field}}=-gJ\sum_{i=1}^{N}\sigma_i^x.
$$

The parameter $g$ determines the strength of the field relative to the interaction.

At small $g$, the interaction dominates. At large $g$, the transverse field dominates. The competition between these contributions determines the ground state.

### 3.2 The three regimes

**Ferromagnetic phase ($g<1$)**

In this regime, neighbouring spins tend to align along the $z$-direction. In the thermodynamic limit, the system can spontaneously select one of two magnetisation directions.

For a finite chain, the exact ground state can instead remain a parity eigenstate, representing a symmetric combination of the two ordered configurations.

**Critical point ($g=1$)**

At the critical point, the energy gap closes in the thermodynamic limit and the correlation length diverges.

A finite chain does not become exactly gapless. Its low-energy levels remain separated, but the relevant gap decreases as the chain becomes longer.

**Paramagnetic phase ($g>1$)**

The transverse field dominates and the spins tend to align along the $x$-direction. In the strong-field limit, the ground state approaches a product state of spins polarised along the field.

Unlike the critical system, the paramagnetic phase has a finite bulk excitation gap.

### 3.3 Energy spectrum and critical scaling

For the infinite transverse-field Ising chain, the quasiparticle dispersion is

$$
\epsilon(k)=2J\sqrt{1+g^2-2g\cos k}.
$$

At $g=1$, this becomes

$$
\epsilon(k)=4J\left|\sin\left(\frac{k}{2}\right)\right|.
$$

For small momentum, $\sin(k/2)\approx k/2$, giving

$$
\epsilon(k)\approx 2J|k|.
$$

Thus, the dispersion is linear near the critical point.

In a finite chain, the allowed momenta are discrete, and the smallest relevant momentum scales approximately as $1/N$. This leads to the critical finite-size scaling

$$
\Delta(N)\propto N^{-1}.
$$

The dynamical critical exponent is therefore $z=1$.

For the open-chain parity splitting examined in this project, the leading prediction is

$$
\Delta_P(N)\sim\frac{\pi J}{N}.
$$

Equivalently,

$$
\boxed{\lim_{N\rightarrow\infty}\frac{N\Delta_P(N)}{J}=\pi.}
$$

The coefficient depends on the boundary conditions and on the particular energy levels used to define the gap. It should not be assumed to apply to every definition of an excitation gap.

### 3.4 Parity gap in the three regimes

The parity gap is defined as the difference between the lowest energies in the odd and even parity sectors:

$$
\Delta_P=E_0^{(-)}-E_0^{(+)}.
$$

Its expected size dependence is qualitatively different in the three regimes:

$$
\Delta_P(N)\sim
\begin{cases}
e^{-N/\xi}, & g<1,\\
N^{-1}, & g=1,\\
\text{constant}, & g>1.
\end{cases}
$$

Here, $\xi$ is a characteristic length scale associated with the exponentially small splitting in the ordered phase.

For $g<1$, the two symmetry-related ordered configurations become nearly degenerate as the chain grows. Their splitting decreases exponentially with system size.

At criticality, the splitting follows an inverse-size law.

For $g>1$, the parity gap approaches a non-zero value in the thermodynamic limit.

It is important to distinguish this quantity from the lowest excitation gap within a single parity sector. They are not necessarily the same energy difference.

### 3.5 Entanglement entropy

The energy spectrum provides information about the excitations of the system. Entanglement entropy offers a different way of examining its ground state.

The chain is divided into two parts, labelled $A$ and $B$. Starting from the ground-state density matrix,

$$
\rho=|\psi_0\rangle\langle\psi_0|,
$$

the degrees of freedom in subsystem $B$ are traced out to obtain the reduced density matrix of subsystem $A$:

$$
\rho_A=\mathrm{Tr}_B(\rho).
$$

The von Neumann entanglement entropy is

$$
S_A=-\mathrm{Tr}(\rho_A\ln\rho_A).
$$

If $\lambda_i$ are the eigenvalues of $\rho_A$, the same quantity can be calculated as

$$
S_A=-\sum_i\lambda_i\ln\lambda_i.
$$

For a one-dimensional critical system described by conformal field theory, the half-chain entanglement entropy of an open chain has the leading form

$$
S(N)=\frac{c}{6}\ln N+b+\text{corrections},
$$

where $c$ is the central charge and $b$ is a non-universal constant.

For the critical Ising model, $c=1/2$. The expected coefficient of $\ln N$ is therefore

$$
\boxed{\frac{c}{6}=\frac{1}{12}\approx0.08333.}
$$

This prediction provides a reference for interpreting the numerical entropy results.

---

## 4. Hamiltonian and Symmetry

### 4.1 Hamiltonian

The model consists of $N$ spin-$1/2$ particles arranged in a one-dimensional chain with open boundary conditions.

Its Hamiltonian is

$$
\boxed{
H=-J\sum_{i=1}^{N-1}\sigma_i^z\sigma_{i+1}^z
-gJ\sum_{i=1}^{N}\sigma_i^x
}
$$

The first term describes the nearest-neighbour Ising interaction, while the second describes the transverse magnetic field.

The calculations use $J=1$, so energies are expressed in units of the interaction strength.

### 4.2 Computational basis

Each spin has two basis states, and a chain of $N$ spins therefore has a Hilbert-space dimension of

$$
\dim(\mathcal{H})=2^N.
$$

The basis states can be written as

$$
|s_1s_2\cdots s_N\rangle,
$$

where each $s_i$ is either $0$ or $1$.

The Hamiltonian acts on these configurations, connecting them through individual spin flips generated by the transverse-field term.

### 4.3 Global spin-flip symmetry

The Hamiltonian is invariant under a simultaneous flip of every spin along the $z$-direction.

The corresponding parity operator is

$$
P=\prod_{i=1}^{N}\sigma_i^x.
$$

It satisfies

$$
[H,P]=0,
\qquad
P^2=I.
$$

Its eigenvalues are $+1$ and $-1$. Since it commutes with the Hamiltonian, the energy eigenstates can be chosen to have definite parity.

The Hilbert space consequently separates into even and odd sectors:

$$
\mathcal{H}=\mathcal{H}_+\oplus\mathcal{H}_-.
$$

Working in these sectors makes it possible to calculate the lowest energies of each parity independently and examine their splitting.

---

## 5. Numerical Methodology

### 5.1 Construction of the Hamiltonian

The Hamiltonian was implemented in Python using NumPy and SciPy.

The computational basis was represented through binary configurations. The Ising interaction contributes diagonal matrix elements, while the transverse-field term connects configurations that differ by a single spin flip.

Sparse matrices were used because the Hilbert-space dimension grows exponentially with $N$, but each basis configuration is connected to relatively few others.

The Hamiltonian was constructed using a sparse coordinate representation and converted to compressed sparse row format for numerical calculations.

### 5.2 Numerical diagonalisation

The eigenvalue problem is

$$
H|\psi_n\rangle=E_n|\psi_n\rangle.
$$

The investigation focuses on the low-energy part of the spectrum rather than calculating every eigenvalue.

SciPy's `eigsh` routine was used to obtain the lowest eigenvalues and their corresponding eigenvectors from the sparse Hamiltonian.

### 5.3 Parity-sector diagonalisation

Separate bases were constructed for the two parity sectors.

If $Q_p$ contains the orthonormal basis vectors of parity sector $p$, the Hamiltonian in that sector is

$$
H_p=Q_p^T H Q_p.
$$

The lowest eigenvalues were calculated independently in the two sectors. Their difference gives

$$
\Delta_P=E_0^{(-)}-E_0^{(+)}.
$$

This makes it possible to follow the parity splitting as the field strength and chain length are varied.

### 5.4 Entanglement calculation

The ground-state eigenvector was used to construct the density matrix

$$
\rho=|\psi_0\rangle\langle\psi_0|.
$$

The system was divided into two subsystems. The degrees of freedom belonging to subsystem $B$ were traced out, producing

$$
\rho_A=\mathrm{Tr}_B(\rho).
$$

The eigenvalues of this reduced density matrix were then used to calculate the entropy:

$$
S_A=-\sum_i\lambda_i\ln\lambda_i.
$$

### 5.5 Finite-size analysis

The calculations were repeated for different chain lengths and transverse-field strengths.

At the critical point, the quantity

$$
Q(N)=\frac{N\Delta_P(N)}{J}
$$

was examined. The leading scaling prediction is that it approaches $\pi$ as $N$ increases.

The gap data were also fitted using a power law,

$$
\Delta_P(N)=AN^{-\alpha},
$$

and a form including a leading finite-size correction,

$$
\Delta_P(N)=\frac{A}{N}+\frac{B}{N^2}.
$$

Comparing the fits helps assess how strongly finite-size effects influence the apparent scaling exponent.

### 5.6 Software and data organisation

The numerical work used Python, NumPy, SciPy, Matplotlib and Pandas. Pytest was used for automated testing.

The implementation was organised into reusable source modules, separate experiment scripts and test files. Numerical outputs were stored separately from the figures generated from them.

The numerical outputs are retained in the repository under `results/data/`, while the corresponding plots are stored under `results/figures/`. The CSV files preserve the numerical values used in the analysis, allowing the reported tables and plots to be checked independently. The figures included in this report are reproduced from these stored numerical results.

---

## 6. Validation and Convergence

The numerical calculations were checked against analytical results and independent numerical procedures before interpreting the physical results.

### 6.1 Two-spin analytical check

For a system of two spins ($N=2$), the Hamiltonian is

$$
H=-J\sigma_1^z\sigma_2^z-gJ(\sigma_1^x+\sigma_2^x).
$$

The four analytical eigenvalues are

$$
E_1=-J\sqrt{1+4g^2},
$$

$$
E_2=-J,
$$

$$
E_3=J,
$$

$$
E_4=J\sqrt{1+4g^2}.
$$

The numerical eigenvalues agree with these analytical expressions. At $g=0$, the ground-state energy is $-J$ and is two-fold degenerate, as expected.

This comparison provides a direct check of the Hamiltonian construction and eigensolver for the smallest non-trivial chain.

![Two-spin energy spectrum](figures/two_spin_energy_spectrum.png)

*Figure 1. Energy spectrum of the two-spin system as a function of transverse-field strength. The numerical eigenvalues can be compared with the analytical expressions.*

### 6.2 Zero-field limit

At $g=0$, only the Ising interaction remains:

$$
H=-J\sum_{i=1}^{N-1}\sigma_i^z\sigma_{i+1}^z.
$$

For open boundary conditions, the ground-state energy is

$$
E_0=-J(N-1).
$$

The two fully aligned configurations have the same energy, giving a two-fold ground-state degeneracy.

For $J=1$, the numerical results reproduce the expected energies:

| $N$ | Expected energy | Numerical energy |
|---:|---:|---:|
| 4 | -3 | -3 |
| 6 | -5 | -5 |
| 8 | -7 | -7 |

The numerical values are available in [`zero_field_validation.csv`](../results/data/zero_field_validation.csv).

### 6.3 Strong-field limit

When $g$ is large, the transverse-field term dominates:

$$
H\approx-gJ\sum_{i=1}^{N}\sigma_i^x.
$$

The leading ground-state energy is therefore

$$
E_0\approx-gJN.
$$

For $N=4$ and $g=5$, the numerical energy is approximately $-20.150124$, compared with the leading-order estimate of $-20$.

The remaining difference is expected because the estimate neglects the contribution of the Ising interaction.

The numerical results approach the leading-order expression as the field strength increases.

The corresponding numerical values are available in [`strong_field_validation.csv`](../results/data/strong_field_validation.csv).

### 6.4 Dense and sparse diagonalisation

For smaller systems, the sparse eigensolver was compared with dense diagonalisation.

The ground-state energies agreed to numerical precision. Across the tested cases, the absolute differences were approximately between $10^{-15}$ and $10^{-14}$.

This comparison provides an independent check of the sparse calculations for the system sizes and parameters tested.

The comparison data are available in [`dense_sparse_comparison.csv`](../results/data/dense_sparse_comparison.csv).

### 6.5 Eigenvector checks

The calculated eigenvectors were checked for normalisation and consistency with the eigenvalue equation.

For a normalised state,

$$
\langle\psi|\psi\rangle=1.
$$

The eigenvalue residual was calculated as

$$
r=\|H|\psi\rangle-E|\psi\rangle\|.
$$

The tested eigenvectors had norms equal to unity within numerical precision. Their residual norms were approximately between $5\times10^{-15}$ and $4\times10^{-14}$.

These small residuals indicate that the computed eigenpairs satisfy the numerical eigenvalue equation accurately.

The recorded checks are available in [`eigenvector_validation.csv`](../results/data/eigenvector_validation.csv).

### 6.6 Automated tests

The implementation was tested using Pytest. The tests cover Hamiltonian construction, symmetry properties and eigensolver behaviour.

The completed test suite reported:

**13 tests passed.**

This establishes that the tested implementation components behave as expected. It does not, by itself, establish the accuracy of every physical interpretation or finite-size extrapolation.

---

## 7. Results

### 7.1 Ground-state energy

The ground-state energy was calculated over a range of transverse-field strengths for several chain lengths.

At zero field, the energy per spin is

$$
\frac{E_0}{NJ}=-\frac{N-1}{N}.
$$

It approaches $-1$ as the system size increases.

The numerical curves become progressively closer for larger chains. This is consistent with the diminishing relative contribution of the boundaries.

The ground-state energy curves do not show a sharp transition for the finite sizes investigated. The energy alone is therefore not the most useful quantity for identifying the critical point in these finite systems.

![Ground-state energy for different system sizes](figures/system_size_comparison.png)

*Figure 2. Ground-state energy as a function of transverse-field strength for different chain lengths.*

The numerical data used for this comparison are available in [`critical_finite_size_data.csv`](../results/data/critical_finite_size_data.csv).

### 7.2 Parity gap across the phase transition

The parity gap was examined below, at and above the critical field.

In the ordered phase, $g<1$, the splitting between the lowest even- and odd-parity states becomes very small as the system grows. This is consistent with the near-degeneracy of the two symmetry-related ordered configurations.

At $g=1$, the gap decreases with system size, as expected for a critical system.

Above the transition, $g>1$, the gap approaches a finite value rather than continuing to vanish.

The numerical results therefore show the expected qualitative distinction between the three regimes.

![Parity gap across the phase transition](figures/parity_gap.png)

*Figure 3. Parity gap as a function of transverse-field strength for different system sizes.*

![Lowest excitation gap within the even sector](figures/even_sector_gap.png)

*Figure 4. Lowest excitation gap within the even-parity sector. This is distinct from the parity gap between the lowest states of opposite parity.*

The numerical values underlying the gap comparisons are available in [`energy_gap_data.csv`](../results/data/energy_gap_data.csv).

### 7.3 Critical gap scaling

At the critical point, the expected leading behaviour is

$$
\Delta_P(N)\sim\frac{\pi J}{N}.
$$

To examine this prediction, the scaled quantity

$$
Q(N)=\frac{N\Delta_P(N)}{J}
$$

was calculated.

| $N$ | $N\Delta_P/J$ | Difference from $\pi$ |
|---:|---:|---:|
| 4 | 2.77837084 | 0.36322181 |
| 6 | 2.89288033 | 0.24871233 |
| 8 | 2.95258750 | 0.18900515 |
| 10 | 2.98920374 | 0.15238891 |
| 12 | 3.01394494 | 0.12764772 |
| 14 | 3.03177888 | 0.10981377 |
| 16 | 3.04524261 | 0.09635004 |

![Critical parity gap versus system size](figures/critical_gap_vs_size.png)

*Figure 5. Critical parity gap as a function of system size. The gap decreases as the chain becomes longer.*

![Log-log scaling of the critical parity gap](figures/critical_gap_loglog.png)

*Figure 6. Log-log representation of the critical parity gap, used to examine its power-law dependence on system size.*

The numerical data used to generate these figures are available in [`critical_gap_amplitude.csv`](../results/data/critical_gap_amplitude.csv).

The predicted limiting value is

$$
\pi\approx3.14159265.
$$

The scaled gap increases towards this value over the investigated range. At $N=16$, the difference is approximately $0.09635$.

This is consistent with the predicted leading critical scaling, although the remaining difference shows that finite-size corrections are still significant.

### 7.4 Finite-size corrections

A pure power-law fit,

$$
\Delta_P(N)=AN^{-\alpha},
$$

gave

$$
\alpha=0.935271,
\qquad
A=2.562652.
$$

The fitted exponent is below the expected asymptotic value of $1$. However, it changes when the fitting range is restricted to larger systems.

| Fitting range | Fitted exponent |
|---|---:|
| $N\geq4$ | 0.935271 |
| $N\geq6$ | 0.948075 |
| $N\geq8$ | 0.955464 |
| $N\geq10$ | 0.960416 |

The movement towards unity suggests that the smaller chains are affected by finite-size corrections.

A second fit included a correction term:

$$
\Delta_P(N)=\frac{A}{N}+\frac{B}{N^2}.
$$

The fitted coefficients were

$$
A=3.129665,
\qquad
B=-1.407563.
$$

The root-mean-square error was

$$
\mathrm{RMSE}=1.9961\times10^{-4},
$$

compared with

$$
\mathrm{RMSE}=2.8298\times10^{-3}
$$

for the pure power-law fit.

![Comparison of finite-size scaling fits](figures/scaling_correction_comparison.png)

*Figure 7. Comparison of the pure power-law fit and the fit including a finite-size correction.*

![Critical gap amplitude](figures/critical_gap_amplitude.png)

*Figure 8. Scaled critical parity gap, illustrating its approach towards the predicted asymptotic amplitude.*

The correction fit describes the available data more closely. Its leading coefficient is also close to $\pi$.

This supports the interpretation that the deviation from the leading scaling law is partly due to finite-size corrections. The fit should not, however, be treated as an independent proof of the exact asymptotic coefficient.

The numerical values and fitting results are available in [`critical_gap_amplitude.csv`](../results/data/critical_gap_amplitude.csv).

### 7.5 Ground-state entanglement

The entanglement entropy was calculated from the reduced density matrix of a subsystem.

For a half-chain bipartition at criticality, conformal field theory predicts

$$
S(N)=\frac{c}{6}\ln N+b+\cdots.
$$

For the Ising critical point, the expected coefficient is

$$
\frac{1}{12}\approx0.08333.
$$

The numerical logarithmic fit gave a coefficient of approximately

$$
a_{\mathrm{numerical}}=0.0997.
$$

This is higher than the theoretical prediction.

![Entanglement entropy](figures/entanglement_entropy.png)

*Figure 9. Ground-state entanglement entropy as a function of system size.*

![Entanglement entropy scaling](figures/entanglement_scaling.png)

*Figure 10. Finite-size scaling of the entanglement entropy at the critical point.*

The discrepancy has not been resolved, so the fitted coefficient should not be used as a reliable estimate of the central charge. Possible sources of the difference include finite-size effects, the fitting range and details of the subsystem and entropy calculations.

The entropy results are therefore useful for examining the finite-size behaviour of the ground state, but they do not yet provide a quantitatively satisfactory extraction of the conformal-field-theory coefficient.

The phase dependence of the entropy was also examined:

![Entanglement entropy across the phases](figures/entanglement_phase_comparison.png)

*Figure 11. Entanglement entropy across the ordered, critical and paramagnetic regimes.*

![Logarithmic comparison of entanglement entropy across the phases](figures/entanglement_phase_comparison_log.png)

*Figure 12. Logarithmic representation of the entanglement entropy across the different field regimes.*

The numerical entropy data are available in [`entanglement_entropy_data.csv`](../results/data/entanglement_entropy_data.csv), while the phase-comparison data are available in [`entanglement_phase_comparison.csv`](../results/data/entanglement_phase_comparison.csv).

---

## 8. Discussion

The calculations show that the energy spectrum provides a clear way of following the change in behaviour across the quantum phase transition.

The parity gap is particularly useful. Below the critical field, the two lowest parity-sector states become nearly degenerate as the system grows. At the critical point, their splitting decreases approximately as the inverse system size. Above the transition, it approaches a finite value.

The critical-gap data provide the strongest quantitative result of this investigation. The scaled gap approaches $\pi$, as predicted for the open-chain parity splitting considered here.

The fitting analysis also shows why it is important not to rely on a single power-law fit. The apparent exponent depends on the range of system sizes included. As smaller systems are excluded, the fitted exponent moves towards the expected value of one. Including a finite-size correction gives a substantially better fit to the available data.

The entanglement calculation provides a complementary view of the ground state. Its logarithmic behaviour is consistent with the type of scaling expected at a one-dimensional critical point. However, the fitted coefficient differs from the theoretical value. This remains an issue to investigate rather than a result that can currently be claimed as quantitatively confirmed.

Taken together, the results demonstrate the usefulness of combining symmetry-resolved diagonalisation, analytical checks and finite-size analysis. They also show that agreement with a theoretical scaling law should be assessed through both the trend of the data and the size of the remaining corrections.

---

## 9. Limitations

The main limitation is the finite range of system sizes. Exact diagonalisation becomes increasingly expensive because the Hilbert-space dimension grows as $2^N$. The investigated chains therefore cannot reproduce the thermodynamic limit exactly.

The critical exponent obtained from a simple power-law fit also depends on the fitting window. Although the fitted value moves towards one as smaller systems are excluded, the available data do not establish the asymptotic exponent with arbitrary precision.

The entanglement result requires further attention. The fitted logarithmic coefficient differs from the conformal-field-theory prediction. The subsystem construction, reduced density matrix calculation and fitting procedure should be checked more thoroughly before attempting to extract the central charge.

The results also apply specifically to the one-dimensional model with open boundary conditions. They should not automatically be generalised to other boundary conditions, interaction ranges or higher-dimensional systems.

Finally, the numerical tests establish the consistency of the tested code components, but a complete reproducibility check requires all experiment scripts to be run from a clean environment and their generated data and figures to be compared with the reported results.

---

## 10. Conclusion

This project investigated finite-size signatures of the quantum phase transition in the one-dimensional transverse-field Ising chain.

A sparse Hamiltonian representation and parity-resolved numerical diagonalisation were used to calculate low-energy properties for finite chains. The implementation was checked against the analytical two-spin spectrum, zero-field and strong-field limits, dense diagonalisation and eigenvector residuals. All 13 automated tests passed.

The parity gap showed the expected qualitative behaviour in the ordered, critical and paramagnetic regimes. At criticality, the scaled quantity $N\Delta_P/J$ approached $\pi$ as the system size increased. Including a finite-size correction also improved the description of the numerical gap data.

The entanglement entropy exhibited logarithmic finite-size behaviour, but its fitted coefficient did not agree with the theoretical value. This remains an unresolved part of the investigation.

The main outcome is a numerical study of the transverse-field Ising quantum critical point that combines symmetry analysis, independent validation and finite-size scaling. The results reproduce the expected critical-gap trend while identifying the limitations that remain in the entanglement analysis.

---

## 11. References

1. Pfeuty, P. (1970). The one-dimensional Ising model with a transverse field. *Annals of Physics*, 57(1), 79–90.  
   https://doi.org/10.1016/0003-4916(70)90270-8

2. Calabrese, P., & Cardy, J. (2004). Entanglement entropy and quantum field theory. *Journal of Statistical Mechanics: Theory and Experiment*, 2004(06), P06002.  
   https://doi.org/10.1088/1742-5468/2004/06/P06002

3. Calabrese, P., & Cardy, J. (2009). Entanglement entropy and conformal field theory. *Journal of Physics A: Mathematical and Theoretical*, 42(50), 504005.  
   https://doi.org/10.1088/1751-8113/42/50/504005

4. Albuquerque, A. F., et al. (2007). The ALPS project release 1.3: Open-source software for strongly correlated systems. *Journal of Magnetism and Magnetic Materials*, 310(2), 1187–1193.  
   https://doi.org/10.1016/j.jmmm.2006.10.304