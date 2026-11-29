import numpy as np

from qsm_vascular.phantoms import (
    create_cylindrical_phantom,
    create_tilted_cylindrical_phantom,
)


def test_tilted_cylinder_zero_angle():
    chi_original = create_cylindrical_phantom()

    chi_tilted = create_tilted_cylindrical_phantom(
        angle_deg=0
    )

    np.testing.assert_array_equal(
        chi_original,
        chi_tilted
    )


def test_tilted_cylinder_ninety_degrees():
    chi_original = create_cylindrical_phantom()

    chi_expected = np.swapaxes(chi_original, 0, 2)

    chi_tilted = create_tilted_cylindrical_phantom(
        angle_deg=90
    )

    np.testing.assert_array_equal(
        chi_expected,
        chi_tilted
    )

def test_tilted_cylinder_y_axis():
    chi_original = create_cylindrical_phantom()

    chi_expected = np.swapaxes(chi_original, 1, 2)

    chi_tilted = create_tilted_cylindrical_phantom(
        angle_deg=90,
        azimuth_deg=90
    )

    np.testing.assert_array_equal(
        chi_expected,
        chi_tilted
    )

def test_tilted_cylinder_azimuth_invariance():
    chi_original = create_cylindrical_phantom()

    for azimuth in [0, 30, 45, 90, 180, 270]:
        chi_tilted = create_tilted_cylindrical_phantom(
            angle_deg=0,
            azimuth_deg=azimuth
        )

        np.testing.assert_array_equal(
            chi_original,
            chi_tilted
        )



def test_tilted_cylinder_oblique():
    N = 64
    radius = 5.0

    coords = np.arange(N) - N // 2

    X, Y, Z = np.meshgrid(
        coords, coords, coords,
        indexing="ij"
    )

    # Analytical reference for theta=90, phi=45
    d_squared = (X - Y)**2 / 2 + Z**2

    chi_expected = np.where(
        d_squared <= radius**2,
        0.4,
        0.0
    )

    chi_tilted = create_tilted_cylindrical_phantom(
        angle_deg=90,
        azimuth_deg=45
    )

    np.testing.assert_array_equal(
        chi_expected,
        chi_tilted
    )

def test_tilted_cylinder_3d_diagonal():
    N = 64
    radius = 5.0

    coords = np.arange(N) - N // 2

    X, Y, Z = np.meshgrid(
        coords, coords, coords,
        indexing="ij"
    )

    # Analytical reference for u = (1, 1, 1) / sqrt(3)
    d_squared = (
        (X - Y)**2
        + (Y - Z)**2
        + (Z - X)**2
    ) / 3

    chi_expected = np.where(
        d_squared <= radius**2,
        0.4,
        0.0
    )

    theta = np.rad2deg(np.arccos(1 / np.sqrt(3)))

    chi_tilted = create_tilted_cylindrical_phantom(
        angle_deg=theta,
        azimuth_deg=45
    )

    np.testing.assert_array_equal(
        chi_expected,
        chi_tilted
    )