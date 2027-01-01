import numpy as np
from scipy.sparse import coo_matrix


def ising_hamiltonian(N, J=1.0, g=1.0, boundary="open"):
    """
    Construct the N-spin transverse-field Ising Hamiltonian.

    Parameters
    ----------
    N : int
        Number of spins.

    J : float
        Nearest-neighbour interaction strength.

    g : float
        Dimensionless transverse-field strength.

    boundary : str
        'open' or 'periodic'.

    Returns
    -------
    scipy.sparse.csr_matrix
        Hamiltonian matrix of dimension 2**N.
    """

    if N < 2:
        raise ValueError("N must be at least 2.")

    if boundary not in ("open", "periodic"):
        raise ValueError("Boundary must be 'open' or 'periodic'.")

    if boundary == "periodic" and N < 3:
        raise ValueError("Periodic boundary conditions require N >= 3.")

    dimension = 2**N

    rows = []
    cols = []
    values = []

    # Iterate through all computational basis states
    for state in range(dimension):

        diagonal_energy = 0.0

        # Calculate nearest-neighbour interactions
        for i in range(N - 1):

            spin_i = 1 if not (state & (1 << i)) else -1
            spin_j = 1 if not (state & (1 << (i + 1))) else -1

            diagonal_energy += -J * spin_i * spin_j

        # Periodic boundary: connect last spin to first
        if boundary == "periodic":

            spin_first = 1 if not (state & 1) else -1

            spin_last = (
                1 if not (state & (1 << (N - 1))) else -1
            )

            diagonal_energy += -J * spin_last * spin_first

        # Add diagonal interaction contribution
        rows.append(state)
        cols.append(state)
        values.append(diagonal_energy)

        # Add transverse-field contributions
        for i in range(N):

            flipped_state = state ^ (1 << i)

            rows.append(state)
            cols.append(flipped_state)
            values.append(-g * J)

    H = coo_matrix(
        (values, (rows, cols)),
        shape=(dimension, dimension),
        dtype=float
    )

    return H.tocsr()

def two_spin_hamiltonian(J=1.0, g=1.0):

    return ising_hamiltonian(
        N=2,
        J=J,
        g=g,
        boundary="open"
    ).toarray()