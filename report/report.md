# Finite-Size Scaling and Quantum Entanglement at the Quantum Critical Point of the Transverse-Field Ising Chain

## 1. Abstract

The transverse-field Ising model is a fundamental example of a quantum many-body system that exhibits a quantum phase transition between an ordered ferromagnetic phase and a disordered paramagnetic phase. This project investigates the finite-size signatures of this transition using numerical diagonalisation of finite one-dimensional Ising chains.

The Hamiltonian was constructed using sparse matrix representations, and low-energy eigenvalues and eigenvectors were calculated using numerical eigensolvers. Global spin-flip symmetry was used to decompose the Hamiltonian into parity sectors, allowing the parity-resolved energy spectrum to be investigated. Ground-state energies, energy gaps and entanglement entropy were examined as functions of transverse-field strength and system size.

The numerical implementation was validated through analytical results for a two-spin system, limiting-field behaviour, comparisons between dense and sparse diagonalisation, and eigenvector residual checks. At the critical point, the scaled parity gap, $N\Delta_P/J$, approaches the theoretical value $\pi$ as the system size increases. Finite-size corrections were also investigated.

The results demonstrate how finite quantum systems retain measurable signatures of a thermodynamic quantum critical point. They also illustrate the importance of symmetry resolution, numerical validation and finite-size corrections when studying quantum many-body systems computationally.

---

## 2. Introduction and Physical Motivation

A quantum phase transition occurs when the ground state of a quantum system changes qualitatively as an external parameter is varied. Unlike a conventional thermal phase transition, which is driven by temperature, a quantum phase transition can occur even at absolute zero temperature.

The one-dimensional transverse-field Ising model provides a relatively simple but physically important setting in which to study this phenomenon.

Consider a chain of interacting spin-$1/2$ particles. Each spin interacts with its nearest neighbours, favouring alignment along the $z$-direction. At the same time, an external transverse magnetic field acts along the $x$-direction and tends to align the spins with itself.

These two competing effects produce two distinct phases:

- **Ferromagnetic phase:** At weak transverse field, neighbouring spins tend to align along the $z$-direction.
- **Paramagnetic phase:** At strong transverse field, individual spins tend to align along the $x$-direction.

At a particular field strength, the system undergoes a quantum phase transition between these phases.

For the convention used in this project, the thermodynamic critical point occurs at

$$
g_c=1.
$$

The central scientific question investigated in this project is:

**How does the quantum critical behaviour of the transverse-field Ising chain appear in finite systems, particularly through the energy gap and ground-state entanglement?**

An infinite system cannot be directly diagonalised numerically. Instead, finite chains of increasing length are studied. Their behaviour is compared with theoretical predictions to determine whether the characteristic signatures of the thermodynamic critical point emerge as the system size increases.

This approach is known as finite-size scaling.

---

## 3. Theoretical Background

### 3.1 Competition between interaction and transverse field

The Ising interaction favours neighbouring spins pointing in the same $z$-direction.

For a pair of neighbouring spins, the interaction contribution is

$$
H_{\mathrm{int}}=-J\sigma_i^z\sigma_{i+1}^z,
$$

where $J>0$ represents the ferromagnetic interaction strength.

The transverse field introduces a competing contribution,

$$
H_{\mathrm{field}}=-gJ\sigma_i^x.
$$

Here, $g$ is a dimensionless parameter controlling the relative strength of the transverse field.

When $g$ is small, the interaction dominates. When $g$ is large, the transverse field dominates.

The competition between these terms determines the ground-state properties of the chain.

### 3.2 The two quantum phases

**Ferromagnetic phase: $g<1$**

When the transverse field is weak, the system favours configurations in which neighbouring spins align along the $z$-direction.

In the thermodynamic limit, the system can develop spontaneous symmetry breaking and acquire a non-zero magnetisation along the $z$-direction.

For a finite chain, however, the exact ground state can remain a parity eigenstate rather than selecting one particular magnetisation direction.

**Critical point: $g=1$**

At the critical point, the system becomes gapless in the thermodynamic limit.

The correlation length diverges, and the system exhibits scale-invariant behaviour.

Finite systems cannot become exactly gapless in the same way as an infinite system. Instead, their lowest relevant energy gaps decrease as the system size increases.

**Paramagnetic phase: $g>1$**

When the transverse field dominates, the spins tend to align along the $x$-direction.

The ground state approaches a product state of spins polarised along the transverse field in the strong-field limit.

Excitations above this ground state require a finite amount of energy.

### 3.3 Energy spectrum and critical scaling

For the infinite transverse-field Ising chain, the quasiparticle dispersion relation is

$$
\epsilon(k)=2J\sqrt{1+g^2-2g\cos k}.
$$

At the critical point, $g=1$,

$$
\epsilon(k)=2J\sqrt{2-2\cos k}.
$$

Using the trigonometric identity

$$
1-\cos k=2\sin^2\left(\frac{k}{2}\right),
$$

we obtain

$$
\epsilon(k)=4J\left|\sin\left(\frac{k}{2}\right)\right|.
$$

For small momentum, $\sin(k/2)\approx k/2$. Therefore,

$$
\epsilon(k)\approx 2J|k|.
$$

The energy varies linearly with momentum near the critical point.

In a finite chain, the allowed momenta are discrete. The smallest relevant momentum scales approximately as

$$
k_{\min}\sim\frac{1}{N}.
$$

Consequently, the critical energy gap scales as

$$
\Delta(N)\propto\frac{1}{N}.
$$

This is the characteristic finite-size scaling associated with a critical system having dynamical critical exponent $z=1$.

For the open-chain parity splitting studied in this project, the leading critical behaviour is

$$
\Delta_P(N)\sim\frac{\pi J}{N}.
$$

Therefore,

$$
\boxed{\lim_{N\rightarrow\infty}\frac{N\Delta_P(N)}{J}=\pi.}
$$

The coefficient depends on the boundary conditions and on which energy levels are being compared. It should not be treated as a universal coefficient for every possible definition of the excitation gap.

### 3.4 Behaviour of the parity gap

The parity gap is defined as

$$
\Delta_P=E_0^{(-)}-E_0^{(+)},
$$

where $E_0^{(+)}$ and $E_0^{(-)}$ are the lowest energies in the even and odd parity sectors, respectively.

Its behaviour distinguishes the three regimes:

$$
\Delta_P(N)\sim
\begin{cases}
e^{-N/\xi}, & g<1,\\[6pt]
N^{-1}, & g=1,\\[6pt]
\text{constant}, & g>1.
\end{cases}
$$

Here, $\xi$ is a characteristic length scale associated with the exponentially small splitting in the ordered phase.

In the ferromagnetic phase, the two symmetry-related ordered configurations become nearly degenerate as the system grows. The parity splitting consequently becomes exponentially small.

At the critical point, the splitting follows an inverse-system-size law.

In the paramagnetic phase, the two lowest parity-sector energies become separated by a finite amount in the thermodynamic limit.

**Important distinction:** The parity gap is not always the same as the lowest excitation gap within a single parity sector. These quantities describe different parts of the spectrum and should not be interchanged.

### 3.5 Entanglement entropy

Entanglement measures how strongly two parts of a quantum system are correlated in a way that cannot be described by independent quantum states.

To investigate entanglement, the chain is divided into two subsystems, conventionally called $A$ and $B$.

For a pure ground state $|\psi\rangle$, the density matrix of the complete system is

$$
\rho=|\psi\rangle\langle\psi|.
$$

The reduced density matrix of subsystem $A$ is obtained by tracing out subsystem $B$:

$$
\rho_A=\operatorname{Tr}_B(\rho).
$$

The von Neumann entanglement entropy is

$$
S_A=-\operatorname{Tr}(\rho_A\ln\rho_A).
$$

If the eigenvalues of the reduced density matrix are $\lambda_i$, the entropy can equivalently be written as

$$
S_A=-\sum_i\lambda_i\ln\lambda_i.
$$

For a one-dimensional critical system described by conformal field theory, the entanglement entropy of an interval has a logarithmic dependence on its size.

For a half-chain bipartition of an open critical chain, the leading dependence on total system size is

$$
S(N)=\frac{c}{6}\ln N+b+\text{finite-size corrections},
$$

where $c$ is the central charge and $b$ is a non-universal constant.

For the critical Ising universality class,

$$
c=\frac{1}{2}.
$$

The predicted leading coefficient is therefore

$$
\boxed{\frac{c}{6}=\frac{1}{12}\approx0.08333.}
$$

This provides a theoretical reference for analysing the numerical entanglement results.

---

## 4. Hamiltonian and Symmetry

### 4.1 Hamiltonian

The system studied in this project is a one-dimensional chain of $N$ spin-$1/2$ particles with open boundary conditions.

Its Hamiltonian is

$$
\boxed{
H=-J\sum_{i=1}^{N-1}\sigma_i^z\sigma_{i+1}^z
-gJ\sum_{i=1}^{N}\sigma_i^x
}
$$

where:

- $N$ is the number of spins.
- $J$ is the nearest-neighbour interaction strength.
- $g$ is the dimensionless transverse-field strength.
- $\sigma_i^x$ and $\sigma_i^z$ are Pauli operators acting on site $i$.

The first term describes interactions between neighbouring spins.

The second term describes the transverse field acting independently on each spin.

Throughout the numerical investigation, the energy scale is set by choosing

$$
J=1.
$$

The Hamiltonian is therefore measured in units of $J$.

### 4.2 Computational basis

Each spin has two possible basis states:

$$
|0\rangle=
\begin{pmatrix}
1\\
0
\end{pmatrix},
\qquad
|1\rangle=
\begin{pmatrix}
0\\
1
\end{pmatrix}.
$$

For a chain of $N$ spins, the full Hilbert space has dimension

$$
\dim(\mathcal{H})=2^N.
$$

A computational basis state can be represented as

$$
|s_1s_2\cdots s_N\rangle.
$$

The Hamiltonian acts on this basis to produce a $2^N\times2^N$ matrix.

### 4.3 Global spin-flip symmetry

The Hamiltonian possesses a global spin-flip symmetry.

The corresponding parity operator is

$$
P=\prod_{i=1}^{N}\sigma_i^x.
$$

Applying this operator flips every spin along the $z$-direction.

Because the Hamiltonian is invariant under this transformation,

$$
[H,P]=0.
$$

The parity operator also satisfies

$$
P^2=I.
$$

Its possible eigenvalues are therefore

$$
p=\pm1.
$$

Since the Hamiltonian commutes with parity, its eigenstates can be chosen to have definite parity.

The Hilbert space can consequently be decomposed into two independent sectors:

$$
\mathcal{H}=\mathcal{H}_{+}\oplus\mathcal{H}_{-}.
$$

This symmetry decomposition reduces the computational problem and allows the lowest energies in the two parity sectors to be calculated separately.

The parity-resolved spectrum is particularly important for investigating the near-degeneracy of the ordered phase and the critical behaviour of the parity gap.

---

## 5. Numerical Methodology

### 5.1 Hamiltonian construction

The Hamiltonian was implemented in Python using NumPy and SciPy.

The computational basis was represented using binary configurations. Each configuration corresponds to a particular arrangement of the $N$ spins.

The Hamiltonian contains two types of operations:

1. The Ising interaction changes the energy of a basis state according to the alignment of neighbouring spins.
2. The transverse-field operator flips individual spins, connecting different basis configurations.

The Hamiltonian was constructed using sparse matrix representations.

Sparse matrices are useful because the Hilbert-space dimension increases exponentially with system size, while each basis state is connected to relatively few other states by the Hamiltonian.

The resulting matrix was stored in compressed sparse row format for efficient numerical operations.

### 5.2 Numerical diagonalisation

The main objective was to obtain the lowest eigenvalues and corresponding eigenvectors of the Hamiltonian.

The eigenvalue equation is

$$
H|\psi_n\rangle=E_n|\psi_n\rangle.
$$

Here, $E_n$ represents an energy eigenvalue and $|\psi_n\rangle$ its corresponding eigenstate.

Instead of calculating the complete spectrum, the numerical investigation primarily focused on the low-energy eigenstates.

SciPy's sparse eigensolver, `eigsh`, was used for this purpose.

The low-energy eigenvalues were obtained by solving the sparse eigenvalue problem, avoiding the need to perform a full dense diagonalisation for larger systems.

### 5.3 Symmetry-resolved diagonalisation

The parity operator was used to construct separate even and odd parity subspaces.

If $Q_p$ is a matrix whose columns form an orthonormal basis for parity sector $p$, the Hamiltonian in that sector is

$$
H_p=Q_p^T H Q_p.
$$

The reduced Hamiltonian was diagonalised independently in each sector.

This procedure provides the lowest even- and odd-parity energies:

$$
E_0^{(+)},\qquad E_0^{(-)}.
$$

The parity gap was then calculated using

$$
\Delta_P=E_0^{(-)}-E_0^{(+)}.
$$

### 5.4 Ground-state entanglement calculation

The ground-state eigenvector was used to construct the full density matrix:

$$
\rho=|\psi_0\rangle\langle\psi_0|.
$$

The system was divided into two subsystems, and the degrees of freedom belonging to subsystem $B$ were traced out.

The resulting reduced density matrix was used to calculate

$$
S_A=-\operatorname{Tr}(\rho_A\ln\rho_A).
$$

The entropy was evaluated from the eigenvalues of the reduced density matrix.

### 5.5 Finite-size investigation

The numerical calculations were repeated for different chain lengths.

This allowed the dependence of the ground-state energy, parity gap and entanglement entropy on system size to be investigated.

The critical gap was also analysed through the scaled quantity

$$
Q(N)=\frac{N\Delta_P(N)}{J}.
$$

If the leading critical scaling is correct, this quantity should approach a constant as $N$ increases.

For the open-chain parity splitting considered here, the expected limiting value is

$$
Q(N)\rightarrow\pi.
$$

### 5.6 Software and computational tools

The project was implemented using:

- Python for the numerical implementation.
- NumPy for numerical arrays and linear algebra.
- SciPy for sparse matrices and eigenvalue calculations.
- Matplotlib for plotting numerical results.
- Pandas for organising numerical data.
- Pytest for automated tests.

The implementation was divided into reusable source modules, independent experiment scripts and automated tests.

---

## 6. Validation and Convergence

Numerical results are meaningful only when the implementation has been checked against known results and independent numerical procedures.

Several validation procedures were performed.

### 6.1 Analytical validation: two-spin system

For $N=2$, the Hamiltonian becomes

$$
H=-J\sigma_1^z\sigma_2^z
-gJ(\sigma_1^x+\sigma_2^x).
$$

Its four eigenvalues are

$$
\boxed{
E=
\left\{
-J\sqrt{1+4g^2},
-J,
J,
J\sqrt{1+4g^2}
\right\}.
}
$$

The numerical two-spin spectrum agrees with this analytical result.

At $g=0$, the ground state is two-fold degenerate, as expected.

This provides a direct check of the Hamiltonian construction and numerical eigenvalue calculation.

### 6.2 Zero-field limit

At zero transverse field, the Hamiltonian reduces to

$$
H=-J\sum_{i=1}^{N-1}\sigma_i^z\sigma_{i+1}^z.
$$

For open boundary conditions, the lowest energy is

$$
E_0=-J(N-1).
$$

The two fully aligned configurations,

$$
|00\cdots0\rangle
\quad\text{and}\quad
|11\cdots1\rangle,
$$

have the same energy.

The numerical calculations reproduce the expected ground-state energy and two-fold degeneracy.

For $J=1$, the calculated ground-state energies include:

| System size $N$ | Expected ground-state energy | Numerical result |
|---:|---:|---:|
| 4 | -3 | -3 |
| 6 | -5 | -5 |
| 8 | -7 | -7 |

### 6.3 Strong-field limit

For large $g$, the transverse-field contribution dominates:

$$
H\approx-gJ\sum_{i=1}^{N}\sigma_i^x.
$$

The ground-state energy approaches

$$
E_0\approx-gJN.
$$

The numerical results approach this leading-order prediction as the transverse field increases.

For example, for $N=4$ and $g=5$, the numerical ground-state energy is approximately

$$
E_0=-20.150124,
$$

compared with the leading-order estimate

$$
-gJN=-20.
$$

The difference is consistent with the fact that the leading-order expression neglects corrections from the Ising interaction.

### 6.4 Dense and sparse diagonalisation comparison

The sparse numerical eigensolver was compared with dense diagonalisation for smaller systems.

The calculated ground-state energies agreed to numerical precision.

Across the tested cases, the absolute differences were approximately in the range

$$
10^{-15}\text{ to }10^{-14}.
$$

This provides an independent check of the sparse eigensolver results for the tested system sizes and field strengths.

### 6.5 Eigenvector validation

The calculated eigenvectors were checked using two conditions.

First, the eigenvectors must be normalised:

$$
\langle\psi|\psi\rangle=1.
$$

Second, they must satisfy the eigenvalue equation.

The residual was calculated as

$$
r=\|H|\psi\rangle-E|\psi\rangle\|.
$$

A small residual indicates that the calculated eigenpair satisfies the numerical eigenvalue equation accurately.

For the tested systems, the eigenvector norms were equal to unity within numerical precision, and residual norms were approximately

$$
5\times10^{-15}\text{ to }4\times10^{-14}.
$$

### 6.6 Automated testing

The implementation was tested using Pytest.

The tests cover the Hamiltonian construction, symmetry properties, eigensolver behaviour and eigenvector validation.

The completed test suite produced:

$$
\boxed{13\text{ tests passed}.}
$$

These checks establish consistency of the tested implementation components. They do not, by themselves, prove that every physical interpretation or finite-size extrapolation is correct.

---

## 7. Results

### 7.1 Ground-state energy and system size

The ground-state energy was calculated as a function of transverse-field strength for several chain lengths.

For open boundary conditions, the zero-field ground-state energy is

$$
E_0=-J(N-1).
$$

The energy per spin is therefore

$$
\frac{E_0}{NJ}
=-\frac{N-1}{N}.
$$

As the system size increases, this quantity approaches

$$
\lim_{N\rightarrow\infty}\frac{E_0}{NJ}=-1.
$$

The numerical results exhibit this behaviour.

The ground-state energy curves also become progressively closer as the system size increases.

This is consistent with the diminishing relative contribution of the boundaries in larger chains.

However, the finite-size ground-state energy does not display a sharp phase transition. This illustrates why the ground-state energy alone is not necessarily the most sensitive quantity for identifying critical behaviour in a finite system.

### 7.2 Parity gap across the three regimes

The parity-resolved energy spectrum was investigated for different values of the transverse-field parameter.

Three distinct behaviours were observed.

**For $g<1$:** The parity splitting becomes very small as the system size increases. This is consistent with the near-degeneracy of the two symmetry-related ordered configurations in the ferromagnetic phase.

**For $g=1$:** The parity gap decreases with increasing system size. This is consistent with the inverse-system-size scaling expected at the critical point.

**For $g>1$:** The parity gap approaches a finite value rather than continuing to vanish with increasing system size.

The results therefore display the expected qualitative distinction between the ordered, critical and paramagnetic regimes.

### 7.3 Critical gap scaling

At the critical point,

$$
g=g_c=1,
$$

the expected leading behaviour is

$$
\Delta_P(N)\sim\frac{\pi J}{N}.
$$

The numerical results were analysed using the scaled quantity

$$
Q(N)=\frac{N\Delta_P(N)}{J}.
$$

The results are:

| $N$ | $N\Delta_P/J$ | Difference from $\pi$ |
|---:|---:|---:|
| 4 | 2.77837084 | 0.36322181 |
| 6 | 2.89288033 | 0.24871233 |
| 8 | 2.95258750 | 0.18900515 |
| 10 | 2.98920374 | 0.15238891 |
| 12 | 3.01394494 | 0.12764772 |
| 14 | 3.03177888 | 0.10981377 |
| 16 | 3.04524261 | 0.09635004 |

The theoretical limiting value is

$$
\pi\approx3.14159265.
$$

The scaled numerical quantity approaches this value monotonically over the investigated system sizes.

For $N=16$, the difference from the theoretical value is approximately

$$
0.09635.
$$

This provides numerical evidence consistent with the predicted leading critical scaling.

The remaining difference indicates that finite-size corrections are still present.

### 7.4 Finite-size corrections

To investigate the approach to the asymptotic scaling behaviour, the critical gap data were analysed using two fitting approaches.

A pure power-law fit was considered:

$$
\Delta_P(N)=AN^{-\alpha}.
$$

The fitted parameters were

$$
\alpha=0.935271,
$$

and

$$
A=2.562652.
$$

The fitted exponent is below the theoretical leading exponent $z=1$.

However, the fitted value depends on the range of system sizes included in the analysis.

The fitted exponents were:

| Fitting range | Fitted exponent |
|---|---:|
| $N\geq4$ | 0.935271 |
| $N\geq6$ | 0.948075 |
| $N\geq8$ | 0.955464 |
| $N\geq10$ | 0.960416 |

The fitted exponent moves towards unity as smaller systems are excluded.

This behaviour indicates that finite-size corrections influence the apparent power-law exponent.

A second fitting approach included a leading correction:

$$
\Delta_P(N)=\frac{A}{N}+\frac{B}{N^2}.
$$

The fitted coefficients were

$$
A=3.129665,
$$

$$
B=-1.407563.
$$

The root-mean-square error for the correction fit was

$$
\mathrm{RMSE}=1.9961\times10^{-4},
$$

compared with

$$
\mathrm{RMSE}=2.8298\times10^{-3}
$$

for the pure power-law fit.

The correction fit provides a substantially better description of the investigated data.

The fitted leading coefficient is also close to the theoretical value $\pi$.

However, the fit should be interpreted as a finite-size description of the available data, not as an independent proof of the exact asymptotic coefficient.

### 7.5 Ground-state entanglement

The ground-state entanglement entropy was calculated using the reduced density matrix of a subsystem.

The entropy was investigated as a function of system size and transverse-field strength.

For a one-dimensional critical system with open boundaries, the expected half-chain scaling is

$$
S(N)=\frac{c}{6}\ln N+b+\cdots.
$$

For the critical Ising model, the predicted coefficient is

$$
\frac{c}{6}=\frac{1}{12}\approx0.08333.
$$

The numerical analysis produced a fitted logarithmic coefficient of approximately

$$
a_{\mathrm{numerical}}=0.0997.
$$

This value is higher than the theoretical asymptotic prediction.

The discrepancy means that the numerical coefficient should not be presented as a validated measurement of the Ising central charge.

Possible contributions include finite-size corrections, the fitting range, subsystem conventions and details of the numerical entropy calculation.

A more careful analysis is required before drawing a quantitative conclusion about the central charge.

The entanglement results are therefore treated as an investigation of the finite-size behaviour of the ground state rather than as a successful quantitative extraction of the conformal-field-theory coefficient.

---

## 8. Discussion

The numerical investigation demonstrates several important features of the transverse-field Ising chain.

First, the competition between nearest-neighbour interactions and the transverse field produces distinct ordered and disordered ground-state regimes.

Second, the parity-resolved spectrum provides a useful way of distinguishing these regimes.

In the ordered phase, the two lowest parity-sector states become nearly degenerate as the system size increases. This is connected to the two symmetry-related ordered configurations.

At the critical point, the parity gap decreases with system size according to an inverse-size law.

In the paramagnetic phase, the parity gap approaches a finite value.

The critical-gap analysis provides the strongest quantitative agreement with the theoretical prediction.

The scaled quantity

$$
Q(N)=\frac{N\Delta_P(N)}{J}
$$

approaches $\pi$ over the investigated range of system sizes.

The finite-size correction analysis further shows why a direct power-law fit can produce an apparent exponent below the expected value. Small systems do not necessarily lie in the asymptotic scaling regime.

This is an important consideration in numerical studies of quantum criticality: a finite-size dataset can display the correct qualitative behaviour while still producing biased estimates of asymptotic parameters.

The entanglement calculation provides another perspective on criticality. Entanglement entropy is sensitive to correlations in the ground state and is expected to exhibit logarithmic scaling at a one-dimensional quantum critical point.

However, the numerical coefficient obtained in this investigation differs from the theoretical value. This discrepancy must remain visible in the interpretation rather than being adjusted to match the expected result.

Overall, the project demonstrates the usefulness of combining symmetry analysis, sparse numerical diagonalisation, analytical limits and finite-size scaling to investigate a quantum many-body system.

---

## 9. Limitations

Several limitations should be considered when interpreting the results.

### 9.1 Finite system sizes

The numerical investigation is restricted to finite chains.

Although increasing the system size allows the asymptotic behaviour to be approached, the available sizes do not reproduce the thermodynamic limit exactly.

Finite-size corrections can therefore influence fitted scaling exponents and coefficients.

### 9.2 Computational complexity

The Hilbert-space dimension grows exponentially:

$$
\dim(\mathcal{H})=2^N.
$$

Even with sparse matrix representations and symmetry reduction, the computational cost increases rapidly with system size.

This restricts the range of chain lengths that can be investigated using exact numerical diagonalisation.

### 9.3 Critical exponent fitting

The pure power-law exponent depends on the fitting window.

The observed movement towards unity as smaller systems are excluded is consistent with finite-size corrections, but the available data do not establish the asymptotic exponent with arbitrary precision.

### 9.4 Entanglement scaling

The fitted logarithmic entanglement coefficient differs from the theoretical value $1/12$.

The discrepancy has not been fully resolved.

Before using this result to estimate the central charge, the subsystem construction, entropy calculation, fitting range and finite-size corrections should be examined more carefully.

### 9.5 Model scope

The investigation focuses on the one-dimensional transverse-field Ising model with open boundary conditions.

The conclusions should not automatically be extended to systems with different interactions, boundary conditions or dimensionality.

### 9.6 Numerical reproducibility

The implementation includes automated tests and separate experiment scripts.

However, reproducibility of the complete investigation requires the experiment scripts, parameter choices, raw numerical outputs and plotting procedures to be retained together.

A final clean run of all experiments should be performed in the intended repository environment before treating the repository as a fully reproduced computational release.

---

## 10. Conclusion

This project investigated the finite-size signatures of quantum criticality in the one-dimensional transverse-field Ising chain using numerical diagonalisation.

The Hamiltonian was implemented using sparse matrix representations, and its global spin-flip symmetry was used to calculate low-energy states in separate parity sectors.

The numerical implementation was checked against analytical results for a two-spin system, zero-field and strong-field limits, dense diagonalisation and eigenvector residuals. The automated test suite also passed all 13 tests.

The parity-resolved spectrum displayed the expected qualitative behaviour across the ferromagnetic, critical and paramagnetic regimes.

The most significant quantitative result was obtained at the critical point. The scaled parity gap,

$$
\frac{N\Delta_P(N)}{J},
$$

approached the theoretical value $\pi$ as the system size increased.

The finite-size correction analysis also demonstrated that fitting a simple power law over small systems can produce an apparent exponent below the expected asymptotic value.

The entanglement investigation showed logarithmic finite-size behaviour, but the fitted coefficient did not agree quantitatively with the theoretical prediction. This remains an unresolved limitation and requires further investigation.

The project therefore establishes a numerically validated investigation of several finite-size signatures of the transverse-field Ising quantum phase transition. It also demonstrates the importance of analytical checks, symmetry resolution and careful interpretation of finite-size numerical data.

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