# -Engineering-Calculator



# Axial Bar Engineering Calculator

## 1\. Project overview

**Discipline:** General Engineering \(engineering mechanics / strength of materials\)\.

This Python program calculates the axial response of a straight, uniform bar under a tensile force\. It determines:

- Normal stress, in MPa\.
- Normal strain, dimensionless\.
- Axial elongation, in mm\.

The user enters the axial force, cross\-sectional area, original bar length, and Young’s modulus\.

## 2\. Equations and method

The program uses the elementary one\-dimensional linear\-elastic bar equations:

1. **Normal stress**
  `sigma = F / A`
  where `F` is axial force in N and `A` is cross\-sectional area in mm^2\. Since `1 N/mm^2 = 1 MPa`, stress is reported in MPa\.
2. **Normal strain \(Hooke’s law\)**
  `epsilon = sigma / E`
  Young’s modulus is entered in GPa and converted to MPa using `E(MPa) = 1000 * E(GPa)`\.
3. **Axial elongation**
  `delta = epsilon * L`
  where `L` is the original length in mm\. The resulting elongation is in mm\.

## 3\. How the program works

The code is organized into separate functions:

- `calculate_stress()` calculates stress\.
- `calculate_strain()` calculates strain\.
- `calculate_elongation()` calculates elongation\.
- `calculate_bar_response()` validates the inputs and combines the calculations\.
- `get_positive_number()` keeps asking until the user enters a valid positive number\.
- `main()` runs the interactive program and displays the results\.

All four physical inputs must be numeric and greater than zero\. Invalid text, zero, and negative values are rejected\.

## 4\. How to run

Python 3 is required\. No external packages are needed\.

From the project folder, run:

```bash
python main.py
```

Enter the four requested values when prompted\.

## 5\. Verification examples

The following examples are calculated directly from the equations above and provide known\-value checks\.

### Example 1

**Inputs**

- Force = 10,000 N
- Area = 500 mm^2
- Length = 2,000 mm
- Young’s modulus = 200 GPa

**Expected calculations**

- Stress = 10,000 / 500 = 20 MPa
- Strain = 20 / 200,000 = 0\.0001
- Elongation = 0\.0001 \* 2,000 = 0\.200 mm

**Saved example run**

```text
=== Axial Bar Engineering Calculator ===
Enter the bar properties using the units shown.
Axial force (N): 10000
Cross-sectional area (mm^2): 500
Original length (mm): 2000
Young's modulus (GPa): 200

--- Results ---
Axial stress: 20.000 MPa
Normal strain: 0.000100 (dimensionless)
Elongation: 0.200 mm
```

### Example 2

**Inputs**

- Force = 15,000 N
- Area = 300 mm^2
- Length = 1,500 mm
- Young’s modulus = 150 GPa

**Expected calculations**

- Stress = 15,000 / 300 = 50 MPa
- Strain = 50 / 150,000 = 0\.000333333…
- Elongation = 0\.000333333… \* 1,500 = 0\.500 mm

**Saved example run**

```text
=== Axial Bar Engineering Calculator ===
Enter the bar properties using the units shown.
Axial force (N): 15000
Cross-sectional area (mm^2): 300
Original length (mm): 1500
Young's modulus (GPa): 150

--- Results ---
Axial stress: 50.000 MPa
Normal strain: 0.000333 (dimensionless)
Elongation: 0.500 mm
```

## 6\. Assumptions and limitations

This is an introductory engineering calculation, not a complete structural design or safety check\. It assumes:

- The bar is straight, prismatic \(constant cross\-section\), and made of a uniform material\.
- The force is axial and centered, with no bending or shear effects\.
- The material is homogeneous, isotropic, and linearly elastic\.
- Deformations are small, and the material remains below its elastic limit\.
- The stress is uniform across the cross\-section\.

The program does not check yielding, buckling, fatigue, stress concentrations, changing cross\-sections, thermal effects, or design\-code requirements\. It calculates elongation magnitude for a positive tensile force; it is not intended for compression\-member design\.

## 7\. Files

- `main.py` — complete Python source code\.
- `README.md` — project description, equations, run instructions, verification examples, and limitations\.
