import numpy as np
import matplotlib.pyplot as plt


def DIFF(num_gridpoints: int, maxex: int, nmax: int, alpha: float, s: float, tmax: float):
    dx = 1.0 / float(num_gridpoints - 1)
    timestep_size = dx**2.0 * s / alpha

    print("num_gridpoints = ", num_gridpoints, "MAXEX = ", maxex, ", NMAX = ", nmax, ", TMAX = ", tmax)
    print(
        "S = ", s, " alpha = ", alpha, " timestep_size = ", timestep_size, " DX =", dx
    )

    # set initial conditions
    temperatures = np.zeros(num_gridpoints)
    t = 0.0

    # Set initial boundary conditions to 50
    temperatures[0] = 50.0
    temperatures[-1] = 50.0

    plt.figure()
    plt.xlabel('x')
    plt.ylabel('T')
    plt.title('Temperature Distribution')

    while t < tmax:
        # In-place update using a copy of temperatures
        temperatures_old = temperatures.copy()
        temperatures[1:-1] = (1.0 - 2.0 * s) * temperatures_old[1:-1] + s * (
            temperatures_old[:-2] + temperatures_old[2:]
        )

        t += timestep_size
        print(f"t = {t:.2f} | " + " ".join(f"{temp:.2f}" for temp in temperatures))
        
        if int(t) in [500, 1500, 3000]:
            plt.plot(np.linspace(0, 1., temperatures.size), temperatures, label=f"t = {int(t)}")

        # After the first step, set BC to 100
        temperatures[0] = 100.0
        temperatures[-1] = 100.0

    plt.grid()
    plt.legend()
    plt.show()


if __name__ == "__main__":
    DIFF(11, 10, 500, 0.1e-4, 0.5, 2999.0)
