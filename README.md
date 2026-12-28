# qsm-vascular-reconstruction

Simulation and reconstruction code for my master's thesis on quantitative susceptibility mapping (QSM) of cerebral veins, at imec-Vision Lab, University of Antwerp.

**Question:** why can the same reconstruction method give different susceptibility estimates for otherwise identical veins at different angles to the main magnetic field (B0)?

![Magic-angle cone of the dipole kernel](outputs/figures/magic_angle_cone_3d.png)

*The dipole kernel is zero on a cone in Fourier space. Spatial frequencies near this cone are poorly constrained, which makes the inversion ill-posed.*

## What is implemented

| Part | Description | Code |
| --- | --- | --- |
| Vessel phantoms | Cylinders with any 3D orientation, infinite or finite length | `phantoms.py` |
| Forward model | Fourier-domain dipole kernel, susceptibility to local field | `dipole.py` |
| Inversion | Zero-order Tikhonov regularisation (closed form in Fourier space) | `inversion.py` |

## Validation

- For a cylinder parallel to B0, the simulated field and the Tikhonov reconstruction match their analytical expressions within 1e-12 ppm.
- Tilted and finite cylinders are checked for correct geometry against reference phantoms.
- The test suite has 18 tests.

**Example result.** For a noise-free vessel of 0.4 ppm parallel to B0, Tikhonov regularisation lowers the reconstructed contrast to `0.4 / (1 + 9λ)` ppm. With λ = 0.1 this gives 0.21 ppm, a bias of −47%.

## Installation

Requires Python 3.12 or later.

```bash
git clone https://github.com/nilufersevde/qsm-vascular-reconstruction.git
cd qsm-vascular-reconstruction
pip install -e ".[dev]"
```

## Usage

```bash
python -m pytest                                   # run the tests
python scripts/simulations/03_tikhonov_inversion.py  # forward model, inversion and bias
python scripts/simulations/05_finite_cylinder.py     # finite and tilted vessels
```

The derivations and results for each simulation are in [`docs/simulation_notes`](docs/simulation_notes).

## Current limitations

- Simulated data only, without noise.
- Voxels are either fully inside or outside the vessel, so partial-volume effects are not modelled yet.
- The simulated field has been validated analytically only for vessels parallel to B0.

## Next step

Fractional voxel occupancy, to represent small vessels more realistically.

## Author

Nilüfer Sevde Özdemir, master's student in Computer Engineering, Akdeniz University
