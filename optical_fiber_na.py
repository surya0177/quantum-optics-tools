import numpy as np
import matplotlib.pyplot as plt


def calculate_theoretical_na(n_core: float, n_clad: float) -> tuple[float, float]:
    """Calculate theoretical Numerical Aperture (NA) and acceptance angle in degrees."""
    if n_core <= n_clad:
        raise ValueError("Core refractive index must be greater than cladding refractive index.")
    na = np.sqrt(n_core**2 - n_clad**2)
    acceptance_angle_deg = np.degrees(np.arcsin(min(na, 1.0)))
    return float(na), float(acceptance_angle_deg)


def calculate_experimental_na(distances_cm: np.ndarray, diameters_cm: np.ndarray) -> np.ndarray:
    """Calculate experimental Numerical Aperture from laser spot diameters at given distances."""
    radii = diameters_cm / 2.0
    return radii / np.sqrt(distances_cm**2 + radii**2)


def plot_na_measurements(distances_cm: np.ndarray, diameters_cm: np.ndarray, mean_na: float) -> None:
    """Plot laser spot diameter vs. screen distance."""
    plt.figure(figsize=(7, 4.5))
    plt.plot(distances_cm, diameters_cm, "o-", linewidth=2, label=f"Measured Spot (Mean NA = {mean_na:.3f})")
    plt.title("Optical Fiber Numerical Aperture Measurement")
    plt.xlabel("Distance from Fiber Tip, L (cm)")
    plt.ylabel("Laser Spot Diameter, D (cm)")
    plt.grid(True, linestyle="--", alpha=0.6)
    plt.legend()
    plt.tight_layout()
    plt.savefig("na_measurement_plot.png", dpi=150)
    plt.show()


if __name__ == "__main__":
    # Example 1: Theoretical NA for a standard step-index optical fiber
    n1, n2 = 1.48, 1.46
    theo_na, theta_max = calculate_theoretical_na(n1, n2)
    print(f"Theoretical NA: {theo_na:.4f} | Max Acceptance Angle: {theta_max:.2f}°")

    # Example 2: Experimental measurements (Distance L in cm, Spot Diameter D in cm)
    L = np.array([2.0, 4.0, 6.0, 8.0, 10.0])
    D = np.array([0.98, 1.96, 2.95, 3.92, 4.90])

    exp_na_values = calculate_experimental_na(L, D)
    mean_exp_na = float(np.mean(exp_na_values))
    print(f"Experimental NA Values: {np.round(exp_na_values, 4)}")
    print(f"Mean Experimental NA: {mean_exp_na:.4f}")

    # Generate plot
    plot_na_measurements(L, D, mean_exp_na)
