import numpy as np
import matplotlib.pyplot as plt

from qsm_vascular.phantoms import (
    create_tilted_cylindrical_phantom
)
N = 64
radius = 5.0
length = 20.0

chi_infinite = create_tilted_cylindrical_phantom(
    N=N,
    radius=radius,
    angle_deg=0,
    length=None
)

chi_finite = create_tilted_cylindrical_phantom(
    N=N,
    radius=radius,
    angle_deg=0,
    length=length
)

chi_tilted = create_tilted_cylindrical_phantom(
    N=N,
    radius=radius,
    angle_deg=45,
    azimuth_deg=0,
    length=length
)


mid = N // 2

fig, axes = plt.subplots(1, 3, figsize=(12, 4))

phantoms = [
    chi_infinite,
    chi_finite,
    chi_tilted
]

titles = [
    "Infinite cylinder (0°)",
    "Finite cylinder (0°)",
    "Finite cylinder (45°)"
]

for ax, chi, title in zip(axes, phantoms, titles):

    ax.imshow(
        chi[:, mid, :].T,
        origin="lower",
        cmap="gray",
        vmin=0,
        vmax=0.4
    )

    ax.set_title(title)
    ax.set_xlabel("x (voxel)")
    ax.set_ylabel("z (voxel)")

plt.tight_layout()
plt.show()