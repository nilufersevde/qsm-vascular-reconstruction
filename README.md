# QSM reconstruction of cerebral veins

Why can the same reconstruction method give different susceptibility estimates for otherwise identical veins at different angles to the main magnetic field ($B_0$)?

This repository contains the simulations for my master's thesis at imec-Vision Lab, University of Antwerp. I use cylindrical vessel phantoms with known susceptibility to study how vessel geometry, the dipole forward model and regularisation affect quantitative susceptibility mapping (QSM).

## How much contrast does regularisation remove?

For a noise-free, infinitely long cylinder parallel to $B_0$, **Tikhonov regularisation reduces the vessel contrast by 47.37%** when $\lambda = 0.1$. This demonstrates how regularisation alone can introduce substantial quantitative bias, even in the absence of measurement noise.

| Quantity | Value |
| --- | ---: |
| True susceptibility contrast | 0.4000 ppm |
| Reconstructed contrast | 0.2105 ppm |
| Contrast bias | −0.1895 ppm |
| Relative bias | −47.37% |

## Why orientation matters

With $B_0$ along the $z$-axis, the forward model relates susceptibility $\chi$ to the relative local field $b = \Delta B_z/B_0$ in Fourier space.

$$
\widehat{b}(\mathbf{k}) = D(\mathbf{k})\,\widehat{\chi}(\mathbf{k})
$$

where

$$
D(\mathbf{k}) = \frac{1}{3} - \frac{k_z^2}{\lVert\mathbf{k}\rVert^2}
\qquad (\mathbf{k} \neq 0).
$$

The implementation sets $D(\mathbf{0})=0$, so the mean susceptibility cannot be recovered. The example above compares vessel and background means to remove this reference offset.

![Double cone in Fourier space where the dipole kernel vanishes](outputs/figures/magic_angle_cone_3d.png)

The dipole kernel vanishes on a cone with a half-angle of approximately 54.74° to $B_0$, known as the magic angle. This angle describes **spatial frequency directions**. Rotating a vessel changes how its Fourier spectrum overlaps the cone. Frequencies near the cone contribute little to the measured field, making direct inversion unstable.

Zero-order Tikhonov regularisation stabilises the inversion by attenuating contributions from poorly constrained frequencies.

$$
\widehat{\chi}_{\lambda}(\mathbf{k}) =
\frac{D(\mathbf{k})}{D(\mathbf{k})^2 + \lambda}\,\widehat{b}(\mathbf{k}).
$$

For an infinite cylinder parallel to $B_0$, all nonzero signal frequencies lie in the $k_z=0$ plane, where $D=1/3$. Substituting this value into the forward and inverse models gives the reconstructed susceptibility contrast.

$$
\Delta\chi_{\lambda} = \frac{\Delta\chi}{1+9\lambda}
$$

For $\Delta\chi = 0.4$ ppm and $\lambda = 0.1$:

$$
\Delta\chi_{\lambda} = \frac{0.4}{1+9(0.1)}\,\mathrm{ppm}
\approx 0.2105\,\mathrm{ppm}.
$$

## Implementation

| Component | Description | Source |
| --- | --- | --- |
| Vessel phantoms | Finite and infinite cylinders with arbitrary 3D orientation | [phantoms.py](src/qsm_vascular/phantoms.py) |
| Forward model | Fourier-domain dipole field simulation | [dipole.py](src/qsm_vascular/dipole.py) |
| Inversion | Closed-form zero-order Tikhonov reconstruction | [inversion.py](src/qsm_vascular/inversion.py) |

## Validation and limitations

The [18 tests](tests) cover two main aspects of the implementation.

- **Parallel cylinders:** The simulated field and reconstructed susceptibility agree with their mean-centred analytical expressions to an absolute tolerance of $10^{-12}$ ppm.
- **Tilted and finite cylinders:** The tests compare vessel geometry against reference masks. Analytical field validation for oblique vessels is still pending.

The current simulations use noise-free data and binary vessel masks. Fractional voxel occupancy and partial-volume effects are not yet modelled.

## Installation

Requires Python 3.12 or later.

```bash
git clone https://github.com/nilufersevde/qsm-vascular-reconstruction.git
cd qsm-vascular-reconstruction
python -m pip install -e ".[dev]"
```

## Usage

```bash
# Run the test suite
python -m pytest

# Simulate the forward model, Tikhonov inversion and reconstruction bias
python scripts/simulations/03_tikhonov_inversion.py

# Generate finite and tilted cylindrical vessel phantoms
python scripts/simulations/05_finite_cylinder.py
```

The mathematical derivations and numerical results for individual simulations are documented in [`docs/simulation_notes`](docs/simulation_notes).

## Planned work

- Compare simulated fields for oblique cylinders with the analytical infinite-cylinder solution.
- Introduce fractional voxel occupancy to model small vessels more realistically.
- Investigate the influence of vessel diameter, orientation and measurement noise on reconstruction accuracy.
- Evaluate orientation-dependent reconstruction bias and compare Tikhonov with total variation regularisation.
- Investigate whether incorporating vessel geometry into the forward model improves susceptibility estimation.

## Author

**Nilüfer Sevde Özdemir, MD**  
MSc student in Computer Engineering, Akdeniz University  
Master's thesis researcher at imec-Vision Lab, University of Antwerp  
Supervised by Prof. Jan Sijbers