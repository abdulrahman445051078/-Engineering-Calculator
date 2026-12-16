"""
Engineering Calculator: Axial stress, strain, and elongation of a straight bar.

Units:
- Force: N
- Cross-sectional area: mm^2
- Original length: mm
- Young's modulus: GPa
- Stress: MPa (equivalent to N/mm^2)
- Strain: dimensionless
- Elongation: mm
"""

def calculate_stress(force_n, area_mm2):
    """Return axial stress in MPa (N/mm^2)."""
    return force_n / area_mm2


def calculate_strain(stress_mpa, young_modulus_gpa):
    """Return normal strain using Hooke's law (linear elastic range)."""
    modulus_mpa = young_modulus_gpa * 1000.0
    return stress_mpa / modulus_mpa


def calculate_elongation(strain, length_mm):
    """Return axial elongation in mm."""
    return strain * length_mm


def calculate_bar_response(force_n, area_mm2, length_mm, young_modulus_gpa):
    """Validate inputs and return stress, strain, and elongation."""
    values = {
        "force_n": force_n,
        "area_mm2": area_mm2,
        "length_mm": length_mm,
        "young_modulus_gpa": young_modulus_gpa,
    }

    for name, value in values.items():
        if not isinstance(value, (int, float)) or isinstance(value, bool):
            raise ValueError(f"{name} must be a number.")
        if value <= 0:
            raise ValueError(f"{name} must be greater than zero.")

    stress = calculate_stress(force_n, area_mm2)
    strain = calculate_strain(stress, young_modulus_gpa)
    elongation = calculate_elongation(strain, length_mm)

    return {
        "stress_mpa": stress,
        "strain": strain,
        "elongation_mm": elongation,
    }


def get_positive_number(prompt):
    """Read a positive number, repeating until valid input is entered."""
    while True:
        raw_value = input(prompt).strip()
        try:
            value = float(raw_value)
            if value <= 0:
                print("Error: enter a value greater than zero.")
                continue
            return value
        except ValueError:
            print("Error: enter a valid numeric value.")


def main():
    print("=== Axial Bar Engineering Calculator ===")
    print("Enter the bar properties using the units shown.")

    force = get_positive_number("Axial force (N): ")
    area = get_positive_number("Cross-sectional area (mm^2): ")
    length = get_positive_number("Original length (mm): ")
    modulus = get_positive_number("Young's modulus (GPa): ")

    try:
        result = calculate_bar_response(force, area, length, modulus)
    except ValueError as error:
        print(f"Input error: {error}")
        return

    print("\n--- Results ---")
    print(f"Axial stress: {result['stress_mpa']:.3f} MPa")
    print(f"Normal strain: {result['strain']:.6f} (dimensionless)")
    print(f"Elongation: {result['elongation_mm']:.3f} mm")


if __name__ == "__main__":
    main()
