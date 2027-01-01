# Finite-Size Scaling and Quantum Entanglement at the Quantum Critical Point of the Transverse-Field Ising Chain

**Computational physics project --- final scientific report**\
**Model:** one-dimensional transverse-field Ising chain with open
boundaries\
**Units:** (J=1) in numerical examples unless stated otherwise;
(`\hbar=1`{=tex}); lattice spacing (a=1)

------------------------------------------------------------------------

## Abstract

We investigate the finite-size signatures of the quantum phase
transition in the one-dimensional ferromagnetic transverse-field Ising
chain. The Hamiltonian is \[
H=-J`\sum`{=tex}\_{i=1}\^{N-1}`\sigma`{=tex}\_i^z`\sigma`{=tex}*{i+1}\^z-gJ`\sum`{=tex}*{i=1}^{N}`\sigma`{=tex}\_i\^x,
\] with open boundary conditions and thermodynamic critical field
(g_c=1). The numerical study combines sparse Hamiltonian construction,
symmetry resolution under global spin flip, low-energy eigensolvers,
ground-state entanglement calculations, and finite-size scaling.

The low-energy parity-sector splitting
(`\Delta`{=tex}\_P=E_0^{(-)}-E_0^{(+)}) distinguishes the three regimes.
In the ordered phase it becomes exponentially small with system size; at
criticality it scales as (N\^{-1}); in the paramagnetic phase it
approaches a nonzero bulk gap. At (g=1), the measured scaled quantity
(N`\Delta`{=tex}\_P/J) increases from 2.77837 at (N=4) to 3.04524 at
(N=16), approaching the predicted leading amplitude (`\pi`{=tex}). A
power-law fit gives an effective exponent that moves from 0.9353 to
0.9604 as the smallest sizes are excluded. Including a leading
finite-size correction substantially improves the fit residual.
Dense-versus-sparse comparisons, limiting-field checks, eigenvector
normalisation, residual norms, and automated tests provide numerical
validation.

A reported entanglement fit gives a coefficient 0.0997 in a logarithmic
system-size fit. This is above the open-chain Ising
conformal-field-theory expectation (c/6=1/12`\approx0.08333`{=tex}) for
a half-chain interval and therefore is not treated as a successful
central-charge measurement. It is retained as a discrepancy requiring a
controlled reanalysis of subsystem convention, fit range, finite-size
corrections, and entropy data. The calculations support the expected
finite-size spectral signatures of the Ising quantum critical point,
while the entanglement coefficient and the limited accessible sizes
constrain the strength of the conclusions.

------------------------------------------------------------------------

## 1. Scientific question and motivation

The central question is:

**How do the low-energy spectrum and ground-state entanglement of a
finite transverse-field Ising chain encode the transition between
ferromagnetic order and a quantum paramagnet?**

A quantum phase transition occurs at zero temperature when a control
parameter changes the character of the many-body ground state. Unlike a
classical thermal transition, the relevant fluctuations are quantum
mechanical. In a finite chain, there is no sharp thermodynamic
singularity; instead, the transition is inferred from systematic size
dependence of observables.

The transverse-field Ising chain is a useful testbed because it is an
interacting spin Hamiltonian that can be mapped exactly to free
fermionic quasiparticles. Its critical point, excitation dispersion, and
conformal description are known. This gives independent theoretical
benchmarks against which numerical methods can be tested.

The study focuses on three connected signatures:

1.  The finite-size behaviour of the lowest even- and odd-parity
    energies.
2.  The scaling of the critical gap with chain length.
3.  The entanglement entropy of a subsystem in the ground state.

The objective is not to claim a new result for this exactly solved
model. It is to implement and validate a reproducible numerical
investigation and determine how well finite systems recover established
critical behaviour.

------------------------------------------------------------------------

## 2. Model and conventions

The Hamiltonian is \[
H=-J`\sum`{=tex}\_{i=1}\^{N-1}`\sigma`{=tex}\_i^z`\sigma`{=tex}*{i+1}\^z\ -gJ`\sum`{=tex}*{i=1}^{N}`\sigma`{=tex}\_i\^x,
\] where (J\>0), (g`\geq0`{=tex}), and
(`\sigma`{=tex}\_i\^`\alpha`{=tex}) are Pauli operators acting on site
(i). Open boundaries mean that the interaction sum contains (N-1) bonds.

The first term favours neighbouring spins aligned along the (z)-axis.
The transverse field favours alignment along the (x)-axis. Their
competition produces a ferromagnetic phase for (g\<1), a critical point
at (g_c=1), and a paramagnetic phase for (g\>1) in the thermodynamic
limit.

The global spin-flip operator is \[
P=`\prod`{=tex}\_{i=1}\^{N}`\sigma`{=tex}\_i\^x. \] It commutes with the
Hamiltonian: \[ \[H,P\]=0. \] The Hilbert space therefore separates into
even and odd parity sectors, with parity eigenvalues (+1) and (-1). We
define the parity-sector splitting as \[
`\Delta`{=tex}\_P(N,g)=E_0^{(-)}(N,g)-E_0^{(+)}(N,g), \] where
(E_0\^{(`\pm`{=tex})}) is the lowest energy in the corresponding sector.
This quantity must not be confused with every possible excitation gap:
in the ordered phase it measures the near-degeneracy of the two
symmetry-related ground-state combinations.

Unless otherwise stated, energies are measured in units of (J), and the
chain length (N) is the number of spin sites.

------------------------------------------------------------------------

## 3. Numerical methods

### 3.1 Hamiltonian construction

The Hamiltonian is represented in the computational (z)-basis. Each
basis state is encoded by a bit string, allowing the diagonal Ising
interaction and off-diagonal single-spin flips to be assembled
efficiently. The sparse representation is converted to a compressed
sparse row (CSR) matrix for repeated matrix-vector operations.

Sparse storage is appropriate because each basis state is connected
directly only to itself and to states obtained by flipping one spin. The
full Hilbert-space dimension is (2\^N), but the Hamiltonian has far
fewer nonzero entries than a dense (2^N`\times2`{=tex}^N) matrix.

### 3.2 Symmetry resolution

Because (P) commutes with (H), basis states are combined into
parity-adapted combinations. The Hamiltonian is projected into the two
symmetry sectors and diagonalised separately. This reduces the matrix
dimension and allows the two lowest parity energies to be compared
directly.

### 3.3 Low-energy eigensolver

The low-energy eigenvalues and eigenvectors are obtained using sparse
iterative diagonalisation. The implementation is checked through
eigenvalue ordering, state normalisation, residual norms, parity
consistency, and comparison against dense diagonalisation for small
chains.

For a computed eigenpair
((E,`\lvert`{=tex}`\psi`{=tex}`\rangle`{=tex})), the residual norm \[
r=\|H`\lvert`{=tex}`\psi`{=tex}`\rangle`{=tex}-E`\lvert`{=tex}`\psi`{=tex}`\rangle`{=tex}\|
\] measures how closely the numerical vector satisfies the eigenvalue
equation. A small residual is necessary evidence of numerical accuracy,
although it does not by itself validate the physical model or every
observable derived from the state.

### 3.4 Entanglement entropy

For a pure ground state divided into subsystem (A) and its complement
(B), the reduced density matrix is \[
`\rho`{=tex}\_A=`\operatorname{Tr}`{=tex}\_B`\left`{=tex}(`\lvert`{=tex}`\psi`{=tex}\_0`\rangle`{=tex}`\langle`{=tex}`\psi`{=tex}\_0`\rvert`{=tex}`\right`{=tex}).
\] The von Neumann entropy is \[
S_A=-`\operatorname{Tr}`{=tex}(`\rho`{=tex}\_A`\ln`{=tex}`\rho`{=tex}\_A).
\] It quantifies the entanglement between (A) and (B). The logarithm
here is natural, so entropy is measured in nats.

For a critical one-dimensional system with open boundaries, conformal
field theory predicts, for an interval of length (`\ell`{=tex}) in a
chain of length (N), \[ S_A(`\ell`{=tex},N)=`\frac{c}{6}`{=tex}
`\ln`{=tex}`\left[\frac{2N}{\pi a}\sin\left(\frac{\pi\ell}{N}\right)\right]`{=tex}+s_0+`\cdots`{=tex},
\] where (c) is the central charge, (a) is the lattice spacing, and
(s_0) is a non-universal constant. For a half-chain, the leading
coefficient of (`\ln `{=tex}N) is (c/6). The critical Ising universality
class has (c=1/2), giving \[
`\frac{c}{6}`{=tex}=`\frac{1}{12}`{=tex}`\approx0.083333`{=tex}. \] The
precise formula used for fitting must match the actual subsystem
geometry and boundary conditions.

------------------------------------------------------------------------

## 4. Numerical validation

Validation was performed at several levels.

### 4.1 Two-spin analytic benchmark

For (N=2), the Hamiltonian is \[
H=-J`\sigma`{=tex}\_1\^z`\sigma`{=tex}\_2\^z-gJ(`\sigma`{=tex}\_1\^x+`\sigma`{=tex}\_2\^x).
\] Its four eigenvalues are \[
E=`\left`{=tex}{-J`\sqrt{1+4g^2}`{=tex},-J,J,J`\sqrt{1+4g^2}`{=tex}`\right`{=tex}}.
\] The numerical two-spin spectrum agrees with this analytic result. At
(g=0), the ground state is two-fold degenerate, as expected.

### 4.2 Zero-field limit

At (g=0), all neighbouring spins align in either of the two
ferromagnetic configurations. For an open chain, \[ E_0=-J(N-1), \] with
two degenerate ground states. The reported numerical energies for
(N=4,6,8) are (-3,-5,-7) for (J=1), exactly matching the analytic
result.

### 4.3 Strong-field limit

For (g`\gg1`{=tex}), the transverse-field term dominates and the
ground-state energy approaches \[ E_0`\approx`{=tex}-gJN. \] Reported
numerical examples approach this leading-order limit. For example, at
(N=4), (g=5), the numerical energy is (-20.150124), compared with the
leading term (-20). At (N=16), (g=20), the numerical energy is
(-320.187525), compared with (-320). The residual difference is expected
because the Ising interaction has not literally vanished.

### 4.4 Dense-versus-sparse comparison

The sparse implementation was compared with dense diagonalisation for
small systems. Reported ground-state energies include:

    \(N\)   \(g\)   Ground-state energy
  ------- ------- ---------------------
        4     0.5             -3.427034
        4     1.0             -4.758770
        4     1.5             -6.503892
        6     0.5             -5.522030
        6     1.0             -7.296230
        6     1.5             -9.847571
        8     0.5             -7.640593
        8     1.0             -9.837951
        8     1.5            -13.191405

The reported differences between dense and sparse ground-state energies
are of order (10\^{-15}) to (10\^{-14}), consistent with floating-point
precision for these tests.

### 4.5 Eigenvector checks

For (N=4,6,8,10,12,14,16) at (g=1), reported ground-state norms are 1.0
and residual norms are approximately (5`\times10`{=tex}\^{-15}) to
(4`\times10`{=tex}\^{-14}). These results support the correctness of the
computed eigenpairs over the tested sizes.

### 4.6 Automated tests

The project test suite was reported to complete with **13 tests
passing**. The tests cover Hamiltonian properties and eigensolver
behaviour, including symmetry-basis orthonormality, Hermiticity,
spectral consistency, parity, eigenvalue ordering, normalisation, and
eigenpair residuals.

These checks establish consistency of the tested implementation. They do
not replace independent reproduction of every experiment from a clean
environment.

------------------------------------------------------------------------

## 5. Results

### 5.1 Ground-state energy and finite-size effects

At zero transverse field, the open-chain ground-state energy per site is
\[
`\frac{E_0}{N}`{=tex}=-J`\left`{=tex}(1-`\frac{1}{N}`{=tex}`\right`{=tex}).
\] For (N=2,4,6,8,10), the corresponding values for (J=1) are \[
-0.5,;-0.75,;-0.8333,;-0.875,;-0.9. \] They approach the thermodynamic
value (-1) as (N) increases. This illustrates a boundary contribution
that becomes less important per site in longer chains.

The ground-state energy curves for finite sizes vary smoothly with (g).
This is expected: a finite system does not exhibit a true non-analytic
phase transition. The transition is inferred from size-dependent
observables rather than a singularity in a single finite-size energy
curve.

### 5.2 Three regimes in the parity-sector splitting

The thermodynamic quasiparticle dispersion of the transverse-field Ising
chain is \[ `\epsilon`{=tex}(k)=2J`\sqrt{1+g^2-2g\cos k}`{=tex}. \] Its
bulk minimum is \[ `\Delta`{=tex}\_{`\mathrm{bulk}`{=tex}}=2J\|1-g\|. \]
This closes at (g=1). The finite-size parity splitting has a different
interpretation in the ordered phase, where it measures
tunnelling-induced splitting between symmetry-related low-energy states.

The observed and theoretically expected behaviours are:

  -----------------------------------------------------------------------
  Regime                  Behaviour of            Interpretation
                          (`\Delta`{=tex}\_P)     
                          with (N)                
  ----------------------- ----------------------- -----------------------
  (g\<1)                  Exponentially small in  Tunnelling splitting
                          (N)                     between ordered,
                                                  symmetry-related
                                                  configurations

  (g=1)                   Proportional to         Critical low-energy
                          (N\^{-1})               finite-size scale

  (g\>1)                  Approaches (2J(g-1))    Finite paramagnetic
                                                  bulk excitation gap
  -----------------------------------------------------------------------

In the ordered phase, the two classical configurations with all spins up
or all spins down are exchanged by global spin flip. For finite (N), the
parity eigenstates are symmetric and antisymmetric combinations of these
configurations. A transverse field couples the configurations through a
process involving a collective reversal of the chain, producing an
exponentially small splitting. In the thermodynamic limit this splitting
vanishes, allowing spontaneous symmetry breaking.

At (g\>1), the ground state is dominated by spins aligned with the
transverse field. A local excitation costs a finite energy. In the
strong-field limit its cost approaches (2gJ); including the interaction
gives the exact thermodynamic bulk gap (2J(g-1)).

### 5.3 Critical gap scaling

At (g=1), the dispersion simplifies to \[
`\epsilon`{=tex}(k)=4J\|`\sin`{=tex}(k/2)\|`\simeq`{=tex}2J\|k\|
`\quad `{=tex}(\|k\|`\ll1`{=tex}). \] The low-energy dispersion is
linear, so the dynamical critical exponent is (z=1). In a finite chain,
the smallest relevant momentum is proportional to (1/N), giving a
characteristic gap proportional to (N^{-z}=N^{-1}).

For the open-chain parity-sector splitting studied here, the leading
asymptotic form is \[
`\boxed{\Delta_P(N,g=1)=\frac{\pi J}{N}+O(N^{-2}).}`{=tex} \] The
coefficient is specific to the boundary conditions and to the pair of
levels defining (`\Delta`{=tex}\_P); it should not be inferred from a
generic momentum-spacing estimate alone.

The reported scaled amplitudes are:

    \(N\)   (N`\Delta`{=tex}\_P/J)   Difference from (`\pi`{=tex})
  ------- ------------------------ -------------------------------
        4               2.77837084                      0.36322181
        6               2.89288033                      0.24871233
        8               2.95258750                      0.18900515
       10               2.98920374                      0.15238891
       12               3.01394494                      0.12764772
       14               3.03177888                      0.10981377
       16               3.04524261                      0.09635004

The scaled amplitude approaches (`\pi`{=tex}) monotonically over the
reported range. At (N=16), it is approximately 3.06% below
(`\pi`{=tex}). The remaining difference is consistent with finite-size
corrections; the available sizes do not establish the asymptotic
correction law by themselves.

### 5.4 Effective exponent and correction-to-scaling fit

A direct power-law fit of the form \[ `\Delta`{=tex}\_P(N)=A
N\^{-`\alpha`{=tex}} \] gave the reported exponent
(`\alpha=0.935271`{=tex}) when the full fitting range was used.
Repeating the fit after excluding smaller systems produced:

  Fit range             Effective exponent (`\alpha`{=tex})
  ------------------- -------------------------------------
  (N`\geq4`{=tex})                                 0.935271
  (N`\geq6`{=tex})                                 0.948075
  (N`\geq8`{=tex})                                 0.955464
  (N`\geq10`{=tex})                                0.960416

The drift toward 1 as smaller sizes are excluded is consistent with
finite-size corrections. It is not, on its own, proof that the
asymptotic exponent has been reached.

A correction form \[
`\Delta`{=tex}\_P(N)=`\frac{A}{N}`{=tex}+`\frac{B}{N^2}`{=tex} \] was
also fitted. The reported coefficients are \[
A=3.129665,`\qquad `{=tex}B=-1.407563. \] The reported root-mean-square
residual decreased from (2.8298`\times10`{=tex}\^{-3}) for the pure
power-law fit to (1.9961`\times10`{=tex}\^{-4}) for the correction fit.
The leading coefficient (A) is close to (`\pi`{=tex}), but the fitted
parameters remain dependent on the available size range and model
choice.

### 5.5 Ground-state entanglement

The project includes ground-state entanglement calculations and
comparisons across field regimes. The reported critical logarithmic fit
is \[
S(N)=a`\ln `{=tex}N+b,`\qquad `{=tex}a\_{`\mathrm{num}`{=tex}}=0.0997.
\] For an open critical Ising chain and a half-chain bipartition, the
conformal prediction is \[
a\_{`\mathrm{CFT}`{=tex}}=`\frac{c}{6}`{=tex}=`\frac{1}{12}`{=tex}`\approx0.08333`{=tex},
\] because the Ising conformal field theory has (c=1/2).

The reported numerical coefficient is approximately 19.6% higher than
this prediction. If interpreted naively as
(c\_{`\mathrm{eff}`{=tex}}=6a), it would give
(c\_{`\mathrm{eff}`{=tex}}`\approx0.598`{=tex}), not (0.5). That
discrepancy must not be hidden or described as agreement.

Before using this fit to estimate the central charge, the following need
to be checked against the actual experiment script and raw data:

-   that the subsystem is exactly the intended half-chain and the chain
    has open boundaries;
-   that the fitted variable and entropy logarithm use the stated
    conventions;
-   that the fit uses the appropriate finite-chain conformal distance,
    not merely an uncorrected (`\ln `{=tex}N) over a broad range;
-   that the smallest sizes are not dominating the fit;
-   that the ground state is the correct parity-sector state and the
    reduced density matrix is constructed with the intended site
    ordering;
-   that entropy values are converged with respect to eigensolver
    tolerances.

Accordingly, the entanglement calculation is a meaningful component of
the investigation, but the current reported coefficient is **not a
validated central-charge measurement**. A re-fit using the full
open-boundary conformal form and documented subsystem conventions is
required before making a stronger claim.

------------------------------------------------------------------------

## 6. Physical interpretation

The numerical results connect three distinct finite-size behaviours to
the underlying phases.

### Ordered phase

The interaction favours (z)-ferromagnetic order. The two
symmetry-related ordered configurations form nearly degenerate even- and
odd-parity combinations. Tunnelling between them becomes exponentially
suppressed as the chain grows, so (`\Delta`{=tex}\_P) tends to zero
exponentially. This is the finite-size precursor of spontaneous symmetry
breaking.

### Critical point

At (g=1), the bulk excitation gap closes and the low-momentum dispersion
becomes linear. Finite size imposes a minimum momentum of order (1/N),
leading to a characteristic energy scale proportional to (1/N). The
results are consistent with (z=1) and with the leading parity-splitting
amplitude (`\pi `{=tex}J) for the chosen open-chain convention.

### Paramagnetic phase

For (g\>1), the transverse field dominates and the ground state is
paramagnetic. The lowest odd-parity excitation remains separated from
the ground state by a finite energy. In the thermodynamic limit, the
parity-sector splitting approaches (2J(g-1)).

These are not three unrelated fitting patterns. They arise from distinct
physical mechanisms: collective tunnelling in the ordered phase,
scale-invariant critical excitations at the transition, and a finite
local excitation cost in the paramagnet.

------------------------------------------------------------------------

## 7. Limitations and uncertainty

1.  **Finite sizes:** The largest reported chain for the critical-gap
    amplitude is (N=16). This is sufficient to observe a trend but
    limits precision in asymptotic exponents and correction
    coefficients.
2.  **Finite-size fitting:** Effective exponents depend on the fitting
    window. A fit that looks linear on a log-log plot does not establish
    asymptotic scaling.
3.  **Observable distinction:** The parity-sector splitting is not
    interchangeable with the same-parity excitation gap or with every
    definition of the bulk gap.
4.  **Entanglement discrepancy:** The reported logarithmic coefficient
    0.0997 differs materially from the open-chain CFT expectation. The
    raw data, subsystem definition, and fit model require reinspection
    before a central-charge claim.
5.  **Reproducibility audit:** The project was reorganised to place
    numerical tables in `results/data/` and figures in
    `results/figures/`. A path correction was required in Experiment 10
    after an automated replacement introduced `results/data/data/`.
    Experiment 10 was subsequently rerun successfully. All experiment
    scripts should still be checked for stale or duplicated paths before
    claiming that a clean checkout reproduces every figure.
6.  **Experiment-level provenance:** The reported validation and fit
    numbers are taken from the project run summaries available for this
    report. The complete current working directory and all raw CSV files
    were not available for a fresh end-to-end rerun during report
    assembly. Therefore, exact regeneration of every table and figure
    from the current repository state has not been independently
    re-established here.
7.  **No novelty claim:** The critical point, exact dispersion, and
    Ising universality-class predictions are established results. The
    contribution of this project is the implementation, numerical
    verification, finite-size analysis, and interpretation---not
    discovery of a new phase or exponent.

------------------------------------------------------------------------

## 8. Conclusions

The finite-size spectrum of the open transverse-field Ising chain
provides a clear numerical signature of its quantum phase transition.

The parity-sector splitting behaves differently in the three regimes: it
is exponentially suppressed in the ordered phase, scales approximately
as (1/N) at criticality, and approaches a finite value in the
paramagnetic phase. At the critical point, the scaled amplitude
(N`\Delta`{=tex}\_P/J) approaches (`\pi`{=tex}) over the simulated
sizes. The fitted power-law exponent moves toward the theoretical value
(z=1) as smaller sizes are excluded, and a correction-to-scaling fit
describes the reported data more accurately than a pure power law.

The numerical implementation is supported by analytic two-spin and
limiting-field checks, dense-versus-sparse comparisons, eigenvector
residuals, and a reported test suite of 13 passing tests. These
validations make the spectral conclusions credible within the tested
numerical range.

The entanglement analysis is less conclusive. Its reported logarithmic
coefficient exceeds the open-chain Ising CFT expectation and must be
reanalysed before it can be used as a quantitative central-charge
estimate.

Overall, the project demonstrates how symmetry, low-energy spectra,
finite-size scaling, and entanglement provide complementary probes of
quantum criticality. It also illustrates an important methodological
lesson: numerical agreement must be assessed against the correct
observable, boundary conditions, finite-size form, and uncertainty---not
merely by whether a graph resembles an expected trend.

------------------------------------------------------------------------

## 9. Reproducibility and repository checklist

The intended repository layout is:

``` text
quantum-criticality/
├── README.md
├── requirements.txt
├── src/
│   ├── hamiltonian.py
│   └── eigensolver.py
├── experiments/
│   ├── 01_two_spin_system.py
│   ├── 02_system_size_comparison.py
│   ├── 03_energy_gap.py
│   └── ... through 10_critical_gap_amplitude.py
├── tests/
│   ├── test_hamiltonian.py
│   └── test_eigensolver.py
├── research/
│   └── research_log.md
└── results/
    ├── data/
    └── figures/
```

Dependencies:

``` text
numpy
scipy
matplotlib
pandas
pytest
```

Recommended clean-checkout verification commands:

``` bash
python -m pip install -r requirements.txt
pytest -q
python -m experiments.01_two_spin_system
python -m experiments.02_system_size_comparison
python -m experiments.03_energy_gap
# Continue through each experiment script.
python -m experiments.10_critical_gap_amplitude
```

Before treating the repository as fully reproducible, verify that:

-   every experiment writes CSV files only under `results/data/`;
-   every figure is written only under `results/figures/`;
-   no script contains `results/data/data/` or
    `results/figures/figures/`;
-   each figure can be regenerated from its corresponding script;
-   CSV columns, parameter values, and units are documented;
-   the README's numerical claims match the regenerated data;
-   the entanglement fit is rerun and its full fitting convention is
    recorded.

------------------------------------------------------------------------

## 10. Research log: consolidated record

### Research question

Determine how the finite-size low-energy spectrum and ground-state
entanglement of the transverse-field Ising chain encode the ordered,
critical, and paramagnetic regimes.

### Main computational decisions

-   Use open boundary conditions and state them explicitly.
-   Construct the Hamiltonian in the computational basis using sparse
    matrices.
-   Exploit global spin-flip parity to resolve even and odd sectors.
-   Use an iterative sparse eigensolver for low-energy states.
-   Validate against analytic small-system and limiting-field results.
-   Compare dense and sparse diagonalisation where feasible.
-   Analyse the critical gap using both a pure power law and a
    correction-to-scaling form.
-   Store numerical tables and figures separately under `results/data/`
    and `results/figures/`.

### Observations

-   The two-spin spectrum agrees with the analytic eigenvalues.
-   At zero field, the open-chain ground-state energy is (-J(N-1)), with
    two-fold degeneracy.
-   At strong field, the ground-state energy approaches (-gJN).
-   Dense and sparse ground-state energies agree to approximately
    floating-point precision in the tested cases.
-   Ground-state eigenvectors have unit norm and very small residuals in
    the reported tests.
-   The parity splitting is exponentially small in the ordered regime,
    scales approximately as (1/N) at criticality, and approaches a
    finite gap in the paramagnetic regime.
-   The scaled critical gap approaches (`\pi`{=tex}) over
    (N=4,`\ldots`{=tex},16).
-   The pure power-law exponent depends on the fitting window and moves
    toward 1 as smaller sizes are excluded.
-   The correction-to-scaling form gives a smaller reported residual.
-   The reported entanglement coefficient 0.0997 is higher than the
    open-chain CFT prediction (1/12), so this result remains unresolved.

### Debugging and corrections

-   The results directory was reorganised into separate `data/` and
    `figures/` subdirectories.
-   An automated path replacement introduced a duplicated `data/data`
    component in Experiment 10.
-   The Experiment 10 path was corrected and the experiment was rerun
    successfully.
-   A final repository-wide path audit remains necessary.

### Conclusions and open work

The spectral calculations support the expected finite-size signatures of
the Ising quantum phase transition. The entanglement result requires a
targeted audit and refit. A final clean-environment run of all ten
experiments and regeneration of all figures should be performed before
claiming complete end-to-end reproducibility.

------------------------------------------------------------------------

## References

1.  P. Pfeuty, "The one-dimensional Ising model with a transverse
    field," *Annals of Physics* **57**, 79--90 (1970). DOI:
    [10.1016/0003-4916(70)90270-8](https://doi.org/10.1016/0003-4916(70)90270-8).
    Exact solution, excitation spectrum, and ordered phase.
2.  P. Calabrese and J. Cardy, "Entanglement entropy and quantum field
    theory," *Journal of Statistical Mechanics: Theory and Experiment*
    (2004), P06002. DOI:
    [10.1088/1742-5468/2004/06/P06002](https://doi.org/10.1088/1742-5468/2004/06/P06002).
    Entanglement entropy in critical one-dimensional systems.
3.  P. Calabrese and J. Cardy, "Entanglement entropy and conformal field
    theory," *Journal of Physics A: Mathematical and Theoretical*
    **42**, 504005 (2009). DOI:
    [10.1088/1751-8113/42/50/504005](https://doi.org/10.1088/1751-8113/42/50/504005).
    Review of finite-size and boundary conformal-field-theory results.
4.  ALPS Collaboration, "Transverse Field Quantum Ising Model," ALPS
    documentation/tutorial. A computational tutorial connecting the
    critical Ising chain to conformal field theory and its finite-size
    spectrum.
