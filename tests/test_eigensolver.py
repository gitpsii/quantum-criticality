import numpy as np

from src.hamiltonian import ising_hamiltonian

from src.eigensolver import (
    parity_basis,
    parity_sector_hamiltonian,
    lowest_energy_states
)


def test_parity_basis_orthonormality():

    N = 4

    for parity in (+1, -1):

        Q = parity_basis(N, parity)

        identity = Q.T @ Q

        assert np.allclose(
            identity.toarray(),
            np.eye(2**(N-1))
        )


def test_parity_sectors_reconstruct_spectrum():

    N = 4

    H = ising_hamiltonian(N=N, g=0.7)

    even = parity_sector_hamiltonian(H, N, +1)
    odd = parity_sector_hamiltonian(H, N, -1)

    e_even = np.linalg.eigvalsh(even.toarray())
    e_odd = np.linalg.eigvalsh(odd.toarray())

    full = np.linalg.eigvalsh(H.toarray())

    combined = np.sort(np.concatenate([e_even, e_odd]))

    assert np.allclose(full, combined)


def test_parity_sectors_are_hermitian():

    H = ising_hamiltonian(N=4, g=0.7)

    for parity in (+1, -1):

        sector = parity_sector_hamiltonian(
            H, 4, parity
        )

        assert np.allclose(
            sector.toarray(),
            sector.toarray().T
        )


def test_ground_state_parity():

    N = 4

    H = ising_hamiltonian(N=N, g=0.7)

    even = parity_sector_hamiltonian(H, N, +1)

    odd = parity_sector_hamiltonian(H, N, -1)

    e_even, _ = lowest_energy_states(even, k=2)
    e_odd, _ = lowest_energy_states(odd, k=2)

    assert e_even[0] < e_odd[0]

def test_eigenvalue_ordering():

    H = ising_hamiltonian(N=4, g=0.5)

    energies, states = lowest_energy_states(H, k=3)

    assert np.all(np.diff(energies) >= -1e-10)


def test_eigenvector_normalisation():

    H = ising_hamiltonian(N=4, g=0.5)

    energies, states = lowest_energy_states(H, k=3)

    for i in range(3):

        norm = np.linalg.norm(states[:, i])

        assert np.isclose(norm, 1.0)


def test_eigenvalue_equation():

    H = ising_hamiltonian(N=4, g=0.5)

    energies, states = lowest_energy_states(H, k=3)

    for i in range(3):

        residual = (
            H @ states[:, i]
            - energies[i] * states[:, i]
        )

        assert np.linalg.norm(residual) < 1e-8