# QSM reconstruction of cerebral veins

Why can the same reconstruction method give different susceptibility estimates for otherwise identical veins at different angles to the main magnetic field ($B_0$)?

This repository contains the simulations for my master's thesis at imec-Vision Lab, University of Antwerp. I use cylindrical vessel phantoms with known susceptibility to study how vessel geometry, the dipole forward model and regularisation affect quantitative susceptibility mapping (QSM).

## How much contrast does regularisation remove?

For a noise-free cylinder parallel to $B_0$, **Tikhonov regularisation reduces the vessel contrast by 47.37%** when $\lambda = 0.1$. The vessel remains clearly visible even though the reconstruction recovers only about half its true contrast.

![Central cross-section of a parallel cylinder showing ground truth, relative field, reconstructed susceptibility and negative reconstruction error](outputs/figures/tikhonov_parallel.png)

The panels show the central 32 × 32 voxels of a 64³ grid with 1 mm isotropic voxels and a vessel radius of 5 mm. Each map is referenced to its background mean. The labels give the mean inside the vessel in ppm. Signed error is reconstructed susceptibility minus ground truth.

| Quantity | Value |
| --- | ---: |
| True susceptibility contrast | 0.4000 ppm |
| Reconstructed contrast | 0.2105 ppm |
| Contrast bias | −0.1895 ppm |
| Relative bias | −47.37% |

## Why orientation matters

With $B_0$ along the $z$-axis, the forward model relates susceptibility $\chi$ to the relative local field $b = \Delta B_z/B_0$ in Fourier space.

$$
\widehat b(\mathbf{k}) = D(\mathbf{k})\,\widehat\chi(\mathbf{k}), \qquad
D(\mathbf{k}) = \frac{1}{3} - \frac{k_z^2}{\lVert\mathbf{k}\rVert^2}
\quad (\mathbf{k}\ne 0).
$$

The implementation sets $D(\mathbf{0})=0$, so the mean susceptibility cannot be recovered. The example above compares vessel and background means to remove this reference offset.

![Double cone in Fourier space where the dipole kernel vanishes](outputs/figures/magic_angle_cone_3d.png)

The kernel vanishes on a cone with a half-angle of about 54.74° to $B_0$. This angle describes **spatial frequency directions**. Rotating a vessel changes how its Fourier spectrum overlaps the cone. Frequencies near the cone contribute little to the measured field, making direct inversion unstable.

Zero-order Tikhonov regularisation stabilises the inversion by attenuating these frequencies.

$$
\widehat\chi_\lambda(\mathbf{k}) =
\frac{D(\mathbf{k})}{D(\mathbf{k})^2 + \lambda}\,\widehat b(\mathbf{k}).
$$

For an infinite cylinder parallel to $B_0$, all nonzero signal frequencies lie in the $k_z=0$ plane, where $D=1/3$. Substituting this value into the forward and inverse models gives the contrast in the example above.

$$
\Delta\chi_\lambda = \frac{\Delta\chi}{1+9\lambda}
= \frac{0.4}{1+9(0.1)}\,\mathrm{ppm}
\approx 0.2105\,\mathrm{ppm}.
$$

## Implementation

| Component | Description | Source |
| --- | --- | --- |
| Vessel phantoms | Finite and infinite cylinders with arbitrary 3D orientation | [phantoms.py](src/qsm_vascular/phantoms.py) |
| Forward model | Fourier-domain dipole field simulation | [dipole.py](src/qsm_vascular/dipole.py) |
| Inversion | Closed-form zero-order Tikhonov reconstruction | [inversion.py](src/qsm_vascular/inversion.py) |

## Validation and limitations

The [18 tests](tests) cover two distinct checks.

- **Parallel cylinder.** The simulated field and reconstructed susceptibility agree with their mean-centred analytical expressions to an absolute tolerance of $10^{-12}$ ppm.
- **Tilted and finite cylinders.** The tests compare vessel geometry against reference masks. Analytical field validation for oblique vessels is still pending.

The current simulations use noise-free data and binary vessel masks. They do not model fractional voxel occupancy.

## Installation

Requires Python 3.12 or later.

```bash
git clone https://github.com/nilufersevde/qsm-vascular-reconstruction.git
cd qsm-vascular-reconstruction
python -m pip install -e ".[dev]"
```

## Usage

```bash
python -m pytest                                   # run the tests
python scripts/simulations/03_tikhonov_inversion.py  # regenerate the four-panel figure
python scripts/simulations/05_finite_cylinder.py     # finite and tilted vessels
```

The derivations and results for each simulation are in [`docs/simulation_notes`](docs/simulation_notes).

## Planned work

- Compare simulated fields for oblique cylinders with the analytical infinite-cylinder solution.
- Add fractional voxel occupancy to model small vessels.
- Measure reconstruction bias across vessel orientations and compare Tikhonov with total variation regularisation.
- Investigate whether including vessel geometry in the forward model improves susceptibility estimates.

## Author

**Nilüfer Sevde Özdemir, MD**<br>
MSc student in Computer Science and Engineering, Akdeniz University<br>
Master’s thesis researcher at imec-Vision Lab, University of Antwerp<br>
Supervised by Prof. Jan Sijbers
