import numpy as np

from src.hamiltonian import ising_hamiltonian


def test_two_spin_dimensions():

    H = ising_hamiltonian(N=2)

    assert H.shape == (4, 4)


def test_four_spin_dimensions():

    H = ising_hamiltonian(N=4)

    assert H.shape == (16, 16)


def test_hermiticity():

    H = ising_hamiltonian(N=6)

    assert np.allclose(
        H.toarray(),
        H.toarray().conj().T
    )


def test_zero_field_limit():

    H = ising_hamiltonian(N=2, J=1, g=0)

    expected = np.diag([-1, 1, 1, -1])

    assert np.allclose(H.toarray(), expected)


def test_two_spin_matches_previous_model():

    from src.hamiltonian import two_spin_hamiltonian

    H_general = ising_hamiltonian(N=2, J=1, g=0.7)

    H_previous = two_spin_hamiltonian(J=1, g=0.7)

    assert np.allclose(
        H_general.toarray(),
        H_previous
    )


def test_periodic_boundary():

    H = ising_hamiltonian(
        N=3,
        J=1,
        g=0,
        boundary="periodic"
    )

    # All spins aligned: three satisfied bonds
    assert np.isclose(H[0, 0], -3)