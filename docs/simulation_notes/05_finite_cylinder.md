
# Simulation 05 — Finite-Length Cylindrical Phantom

## 1. Objective

Extend the arbitrary-orientation cylindrical phantom
developed in Simulation 04 to support finite vessel
lengths.

This extension allows vessel length to be controlled
independently of the computational volume.

## 2. Mathematical Model

The cylinder orientation is defined by the unit vector:

$$
\mathbf{u} =
(\sin\theta\cos\phi,
 \sin\theta\sin\phi,
 \cos\theta)
$$

For a spatial position $\mathbf{r}=(x,y,z)$,
the squared perpendicular distance from the cylinder
axis is:

$$
d_\perp^2 = \|\mathbf{r}\times\mathbf{u}\|^2
$$

The signed axial distance is obtained through the
dot product:

$$
d_\parallel = \mathbf{r}\cdot\mathbf{u}
$$

A voxel center belongs to the finite cylinder if
both conditions are satisfied:

$$
d_\perp^2 \leq R^2
$$

$$
|d_\parallel| \leq \frac{L}{2}
$$

where $R$ is the cylinder radius and $L$ is its
total physical length.

## 3. Implementation

The existing function
`create_tilted_cylindrical_phantom()` was extended
with an optional `length` parameter.

- `length=None` preserves the previous infinite
  cylinder behavior.
- A positive length generates a finite cylinder.
- Zero and negative lengths raise a ValueError.

The radial and axial masks are combined using
an element-wise logical AND operation.

The radial floating-point tolerance introduced
in Simulation 04 is retained.

## 4. Visualization

The simulation script is located at:

`scripts/simulations/05_finite_cylinder.py`

Three configurations were visualized:

- Infinite z-aligned cylinder.
- Finite z-aligned cylinder.
- Finite cylinder tilted by 45 degrees.

Simulation parameters:

| Parameter | Value |
|---|---|
| Grid size | 64 x 64 x 64 |
| Voxel size | 1 mm |
| Radius | 5 mm |
| Finite length | 20 mm |
| Vessel susceptibility | 0.4 ppm |
| Background susceptibility | 0 ppm |

## 5. Automated Validation

The finite-cylinder implementation was evaluated
using the following tests:

| Test | Result |
|---|---|
| z-axis alignment | Passed |
| x-axis alignment | Passed |
| y-axis alignment | Passed |
| Oblique x-z orientation | Passed |
| Full 3D diagonal orientation | Passed |
| Zero length rejection | Passed |
| Negative length rejection | Passed |

All previously implemented tests also passed,
confirming backward compatibility for the tested
configurations.

Total test suite: 18 passed.

## 6. Research Relevance

Finite-length cylinders provide a foundation for
investigating:

- Vessel-end effects.
- Finite versus infinite cylinder approximations.
- Geometry-dependent magnetic field distributions.
- FFT periodic boundary effects.
- Vessel-specific susceptibility reconstruction.

These investigations are outside the scope of
the current geometry-validation milestone.

## 7. Current Limitations

- Binary voxel occupancy.
- Flat cylinder ends.
- Cylinder centered at the origin.
- Discretization errors at vessel boundaries.
- No explicit partial-volume modeling.
- No independent forward-field validation.
- Input validation is limited to zero and
  negative lengths.
- Finite cylinders do not eliminate FFT
  periodic boundary effects.

## 8. Next Steps

Simulation 06 will introduce supersampling and
fractional voxel occupancy to improve the
representation of continuous vessel geometry
on discrete computational grids.

## Status

Completed.

All 18 automated tests passed.

