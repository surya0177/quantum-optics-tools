import numpy as np


def calculate_specific_rotation(
    angle_deg: float, length_dm: float, concentration_g_ml: float
) -> float:
    """Calculate specific rotation [alpha] = theta / (l * c) in deg·mL/(g·dm)."""
    if length_dm <= 0 or concentration_g_ml <= 0:
        raise ValueError("Tube length and concentration must be positive values.")
    return angle_deg / (length_dm * concentration_g_ml)


def calculate_unknown_concentration(
    angle_deg: float, length_dm: float, specific_rotation: float
) -> float:
    """Determine unknown solution concentration (g/mL) from measured optical rotation."""
    if length_dm <= 0 or specific_rotation == 0:
        raise ValueError("Tube length must be positive and specific rotation non-zero.")
    return angle_deg / (length_dm * specific_rotation)


if __name__ == "__main__":
    # Standard sodium D-line (589.3 nm) sucrose solution example
    tube_length_dm = 2.0  # 20 cm polarimeter tube = 2.0 dm
    concentrations = np.array([0.05, 0.10, 0.15, 0.20])  # g/mL
    measured_angles = np.array([6.65, 13.30, 19.95, 26.60])  # degrees

    specific_rotations = [
        calculate_specific_rotation(theta, tube_length_dm, c)
        for theta, c in zip(measured_angles, concentrations)
    ]

    mean_alpha = float(np.mean(specific_rotations))
    print(f"Calculated Specific Rotations: {np.round(specific_rotations, 2)}")
    print(f"Mean Specific Rotation [α]: {mean_alpha:.2f} deg·mL/(g·dm)")
