# 1D Explicit Finite Difference Diffusion Solver

This project implements a simple 1D explicit finite difference solver for the heat (diffusion) equation. The code numerically solves the following partial differential equation (PDE):

## Problem Statement

We solve the 1D heat equation:

$$
\frac{\partial T}{\partial t} = \alpha \frac{\partial^2 T}{\partial x^2}
$$

where:
- $T(x, t)$ is the temperature at position $x$ and time $t$
- $\alpha$ is the thermal diffusivity constant

## Domain
- $x \in [0, 1]$
- $t \geq 0$

## Initial Condition
At $t = 0$:

$$
T(x, 0) = 0 \quad \text{for} \; 0 < x < 1
$$

## Boundary Conditions
- For $t < t_0$ (e.g., $t_0 = 0.01$):
  - $T(0, t) = 50$
  - $T(1, t) = 50$
- For $t \geq t_0$:
  - $T(0, t) = 100$
  - $T(1, t) = 100$

## Numerical Method
- The spatial domain is discretized into a uniform grid.
- The explicit finite difference method is used to advance the solution in time.
- The code updates the temperature at each grid point using the standard explicit scheme:

$$
T_j^{n+1} = (1 - 2s) T_j^n + s (T_{j-1}^n + T_{j+1}^n)
$$

where $s = \alpha \Delta t / (\Delta x)^2$ and $j$ indexes the spatial grid.

## Usage
Run the solver with default parameters:

```
python3 fletcher.py
```

You can modify the parameters in the `__main__` block of `fletcher.py` to experiment with different grid sizes, time steps, and boundary conditions.

---

This code is intended for educational purposes and demonstrates the basics of explicit finite difference methods for parabolic PDEs.
