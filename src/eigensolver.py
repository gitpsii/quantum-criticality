import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import eigsh


def parity_basis(N, parity):
    """
    Construct a basis for a fixed global spin-flip parity.

    parity = +1 : even sector
    parity = -1 : odd sector
    """

    if parity not in (-1, 1):
        raise ValueError("Parity must be +1 or -1.")

    dimension = 2**N
    mask = dimension - 1

    rows = []
    cols = []
    values = []

    column = 0

    for state in range(dimension):

        complement = state ^ mask

        if state < complement:

            rows.extend([state, complement])
            cols.extend([column, column])

            values.extend([
                1 / np.sqrt(2),
                parity / np.sqrt(2)
            ])

            column += 1

    Q = coo_matrix(
        (values, (rows, cols)),
        shape=(dimension, column)
    ).tocsr()

    return Q


def parity_sector_hamiltonian(H, N, parity):
    """
    Project the full Hamiltonian into a parity sector.
    """

    Q = parity_basis(N, parity)

    return (Q.T @ H @ Q).tocsr()


def lowest_energy_states(H, k=4):
    """
    Calculate the lowest k energy eigenvalues
    and corresponding eigenvectors.
    """

    dimension = H.shape[0]

    if k >= dimension:
        raise ValueError("k must be smaller than matrix dimension.")

    energies, states = eigsh(
        H,
        k=k,
        which="SA"
    )

    order = np.argsort(energies)

    return energies[order], states[:, order]


def symmetry_resolved_spectrum(H, N, k=2):
    """
    Calculate low-energy states independently
    in the even and odd parity sectors.
    """

    spectra = {}

    for parity in (+1, -1):

        H_sector = parity_sector_hamiltonian(
            H, N, parity
        )

        energies, states = lowest_energy_states(
            H_sector,
            k=k
        )

        spectra[parity] = energies

    return spectra