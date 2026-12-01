# Quantum Optics Tools

An open-source collection of lightweight Python scripts for simulating optical fiber numerical aperture, polarization, and semiconductor device characteristics.

## Features
- **Optical Fiber Numerical Aperture (NA):** Calculates theoretical and experimental Numerical Aperture and acceptance angle from laser spot measurements (`optical_fiber_na.py`).
- **Polarimeter Specific Rotation:** Computes the specific rotation of optical solutions (e.g., sucrose) from concentration, tube length, and angle of rotation data (`polarimeter_rotation.py`).
- **Reproducible Plotting:** Uses `numpy` and `matplotlib` to generate clean, publication-ready lab graphs.

## Getting Started

### Prerequisites
Install the required Python libraries:
```bash
pip install -r requirements.txt
```

### Usage
Run the optical fiber calculator script:
```bash
python optical_fiber_na.py
```

## Contributing
Contributions, additional lab modules, and bug fixes are welcome! Feel free to open an issue or submit a pull request.

## License
This project is licensed under the Apache-2.0 License - see the [LICENSE](LICENSE) file for details.
