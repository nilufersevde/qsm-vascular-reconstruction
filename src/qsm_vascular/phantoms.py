import numpy as np


def create_cylindrical_phantom(
    N=64,
    voxel_size=1.0,
    radius=5.0,
    chi_vessel=0.4,
):
    """Create a cylindrical susceptibility phantom along the z-axis."""

    chi = np.zeros((N, N, N))

    center = N // 2

    x = (np.arange(N) - center) * voxel_size
    y = (np.arange(N) - center) * voxel_size

    X, Y = np.meshgrid(x, y, indexing="ij")

    circle_mask = X**2 + Y**2 <= radius**2

    chi[:, :, :] = np.where(
        circle_mask[:, :, None],
        chi_vessel,
        0.0
    )

    return chi



def create_tilted_cylindrical_phantom(
    N=64,
    voxel_size=1.0,
    radius=5.0,
    chi_vessel=0.4,
    angle_deg=30.0,
    azimuth_deg=0.0,
    length=None
):
    # Convert angles to radians
    theta = np.deg2rad(angle_deg)
    phi = np.deg2rad(azimuth_deg)

    # Unit vector describing the cylinder axis
    ux = np.sin(theta) * np.cos(phi)
    uy = np.sin(theta) * np.sin(phi)
    uz = np.cos(theta)

    # Create spatial coordinates
    coords = (np.arange(N) - N // 2) * voxel_size

    X, Y, Z = np.meshgrid(
        coords, coords, coords,
        indexing="ij"
    )

    # Calculate cross-product components
    cross_x = Y * uz - Z * uy
    cross_y = Z * ux - X * uz
    cross_z = X * uy - Y * ux

    # Squared perpendicular distance from the cylinder axis
    d_perp_squared = (
        cross_x**2
        + cross_y**2
        + cross_z**2
    )

    # Allow for floating-point errors at the cylinder boundary
    tolerance = 1e-12 * radius**2

    vessel_mask = d_perp_squared <= radius**2 + tolerance
    if length is not None:
        if length <= 0:
            raise ValueError("Cylinder length must be positive.")

        d_parallel = X * ux + Y * uy + Z * uz

        axial_mask = np.abs(d_parallel) <= length / 2

        vessel_mask = vessel_mask & axial_mask

    # Assign susceptibility values
    chi = np.where(vessel_mask, chi_vessel, 0.0)

    return chi
