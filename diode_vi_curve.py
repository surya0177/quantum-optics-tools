import numpy as np
import matplotlib.pyplot as plt


def shockley_diode_current(
    voltage: np.ndarray,
    i_sat: float = 1e-12,
    ideality_factor: float = 1.0,
    temp_k: float = 300.0,
) -> np.ndarray:
    """Calculate diode current (A) using the Shockley ideal diode equation."""
    q = 1.60217663e-19  # Elementary charge (C)
    k = 1.380649e-23    # Boltzmann constant (J/K)
    thermal_voltage = (k * temp_k) / q
    return i_sat * (np.exp(voltage / (ideality_factor * thermal_voltage)) - 1.0)


def estimate_knee_voltage(
    voltage: np.ndarray, current_ma: np.ndarray, threshold_ma: float = 1.0
) -> float:
    """Estimate the forward knee (cut-in) voltage where current crosses threshold_ma."""
    idx = np.where(current_ma >= threshold_ma)[0]
    if len(idx) == 0:
        raise ValueError("Diode current did not reach the specified threshold.")
    return float(voltage[idx[0]])


def plot_diode_vi(voltage: np.ndarray, current_ma: np.ndarray, knee_v: float) -> None:
    """Plot forward bias V-I characteristic curve for a PN junction diode."""
    plt.figure(figsize=(7, 4.5))
    plt.plot(voltage, current_ma, linewidth=2, label="Forward V-I Curve (Si)")
    plt.axvline(knee_v, color="r", linestyle="--", label=f"Knee Voltage ≈ {knee_v:.2f} V")
    plt.title("Semiconductor Diode Forward V-I Characteristics")
    plt.xlabel("Forward Voltage, V (V)")
    plt.ylabel("Forward Current, I (mA)")
    plt.ylim(0, 50)
    plt.grid(True, linestyle="--", alpha=0.6)
    plt.legend()
    plt.tight_layout()
    plt.savefig("diode_vi_curve.png", dpi=150)
    plt.show()


if __name__ == "__main__":
    # Simulate a standard Silicon (Si) PN junction diode at room temperature (300 K)
    forward_v = np.linspace(0.0, 0.85, 500)
    current_a = shockley_diode_current(forward_v, i_sat=1e-12, ideality_factor=1.1, temp_k=300.0)
    current_ma = current_a * 1e3

    knee_voltage = estimate_knee_voltage(forward_v, current_ma, threshold_ma=1.0)
    print(f"Estimated Silicon Diode Knee Voltage: {knee_voltage:.3f} V")

    plot_diode_vi(forward_v, current_ma, knee_voltage)
