---
layout: project
title: Truss Bridge Design
description: ENGRD 2020 design project.
technologies:
  - Statics
  - Structural Analysis
image: /assets/images/truss-hero.png
imagealt: Pratt truss with members colored blue for tension and orange for compression, labeled with member forces in kN
featured: true
---

## Executive Summary

The goal of this project was to design a lightweight truss for a 12 m pedestrian bridge in Ithaca that safely carries a 30 kN load. My final design is a **6-panel Pratt truss, 2.0 m tall, made of 6061-T6 aluminum round tubes**. Each truss weighs 31.1 kg, so both trusses together weigh **62.1 kg**. The lowest factor of safety of any member is 2.00, and the midspan deflection is 15.7 mm, under the 25 mm limit.

**Design objectives**
- Carry the 30 kN pedestrian load plus the trusses' own weight
- Factor of safety of at least 2.0 in every member
- Midspan deflection of 25 mm or less
- Use as little material (weight) as possible

## Given

- Span = 12 m, width = 2.0 m, truss height between 2.0 and 3.0 m
- Total load = 30 kN, uniformly distributed and split equally between two trusses
- Pin support on the left (A), roller on the right (B)
- Planar, pin-jointed, symmetric truss
- FoS ≥ 2.0, deflection ≤ 25 mm, include self-weight

## Find

- Truss shape and height
- Material and tube size for each member
- Member forces, factors of safety and midspan deflection
- Total mass

## Plan

1. Sketch a few truss types and pick one
2. Turn the deck load into point loads at the joints
3. Find the reactions, then the member forces with the method of joints
4. Pick a material and tube sizes so every member has FoS ≥ 2 (yield in tension, buckling in compression)
5. Find the midspan deflection with the unit-load method
6. Add self-weight, recheck everything, and add up the total mass

## Solution

### 1. Initial Sketches and Truss Geometry

I sketched three common truss types, each with 6 panels of 2 m:

![Pratt, Howe and Warren truss sketches]({{ "/assets/images/truss-concepts.png" | relative_url }})

I picked the **Pratt truss**. In a Pratt truss the long diagonals are in tension and only the short verticals and the top chord are in compression. 

**Dimensioned drawing:**

![Dimensioned drawing of the Pratt truss with joint labels and member sizes]({{ "/assets/images/truss-geometry.png" | relative_url }})

- Panels: 6 × 2.0 m = 12 m, height h = 2.0 m
- Diagonals: √(2² + 2²) = 2.828 m at 45°, so sin θ = cos θ = 0.7071
- Joints j = 12, members m = 21, reactions r = 3. Since m + r = 24 = 2j, the truss is statically determinate. It is made entirely of triangles, so it is rigid.

### 2. Loads

Each truss carries half the load: 30 kN / 2 = **15 kN per truss**.

Floor beams carry the deck load to the bottom joints:
- Interior joints L1 to L5: 15 kN × (2 m / 12 m) = **2.50 kN** each
- End joints L0 and L6: 15 kN × (1 m / 12 m) = **1.25 kN** each
- Check: 5(2.50) + 2(1.25) = 15 kN ✓

### 3. Free Body Diagram and Reactions

![Free body diagram of the truss]({{ "/assets/images/truss-fbd.png" | relative_url }})

ΣF<sub>x</sub> = 0 → A<sub>x</sub> = 0

ΣM<sub>A</sub> = 0: B<sub>y</sub>(12) − 2.50(2 + 4 + 6 + 8 + 10) − 1.25(12) = 0 → B<sub>y</sub> = (75 + 15)/12 = **7.50 kN**

ΣF<sub>y</sub> = 0: A<sub>y</sub> + 7.50 − 15 = 0 → **A<sub>y</sub> = 7.50 kN**

### 4. Member Force Analysis (Method of Joints)

Tension is positive. Because the truss is symmetric, I only solved the left half.

![Free body diagrams of joints L0, L1, U1, L2, U2 and L3]({{ "/assets/images/truss-joints.png" | relative_url }})

**Joint L0**
- ΣF<sub>y</sub>: 7.50 − 1.25 + 0.7071 F<sub>L0U1</sub> = 0 → F<sub>L0U1</sub> = **−8.84 kN (C)**
- ΣF<sub>x</sub>: F<sub>L0L1</sub> + 0.7071(−8.84) = 0 → F<sub>L0L1</sub> = **6.25 kN (T)**

**Joint L1**
- ΣF<sub>y</sub>: F<sub>L1U1</sub> − 2.50 = 0 → F<sub>L1U1</sub> = **2.50 kN (T)**
- ΣF<sub>x</sub>: F<sub>L1L2</sub> − 6.25 = 0 → F<sub>L1L2</sub> = **6.25 kN (T)**

**Joint U1**
- ΣF<sub>y</sub>: 0.7071(8.84) − 2.50 − 0.7071 F<sub>U1L2</sub> = 0 → F<sub>U1L2</sub> = **5.30 kN (T)**
- ΣF<sub>x</sub>: 0.7071(8.84) + F<sub>U1U2</sub> + 0.7071(5.30) = 0 → F<sub>U1U2</sub> = **−10.00 kN (C)**

**Joint L2**
- ΣF<sub>y</sub>: F<sub>L2U2</sub> + 0.7071(5.30) − 2.50 = 0 → F<sub>L2U2</sub> = **−1.25 kN (C)**
- ΣF<sub>x</sub>: −6.25 + F<sub>L2L3</sub> − 0.7071(5.30) = 0 → F<sub>L2L3</sub> = **10.00 kN (T)**

**Joint U2**
- ΣF<sub>y</sub>: 1.25 − 0.7071 F<sub>U2L3</sub> = 0 → F<sub>U2L3</sub> = **1.77 kN (T)**
- ΣF<sub>x</sub>: 10.00 + F<sub>U2U3</sub> + 0.7071(1.77) = 0 → F<sub>U2U3</sub> = **−11.25 kN (C)**

**Joint U3:** the two top chord members are in line and there is no load, so F<sub>L3U3</sub> = **0**.

**Check with method of sections** (cut through panel 3, moments about L3):
7.50(6) − 1.25(6) − 2.50(4) − 2.50(2) + F<sub>U2U3</sub>(2.0) = 0 → F<sub>U2U3</sub> = −11.25 kN ✓

**Self-weight:** each member's weight (ρ·A·L·g) was split half to each of its end joints. The trusses weigh 304.8 N, which raises each reaction from 7.50 kN (pedestrian load only) to 7.65 kN and the member forces go up by about 2%. The full results with self-weight:

| Member | L (m) | F, live only (kN) | F, live + self-weight (kN) | T/C |
|---|---|---|---|---|
| L0L1 | 2.000 | +6.250 | +6.377 | T |
| L1L2 | 2.000 | +6.250 | +6.377 | T |
| L2L3 | 2.000 | +10.000 | +10.201 | T |
| L3L4 | 2.000 | +10.000 | +10.201 | T |
| L4L5 | 2.000 | +6.250 | +6.377 | T |
| L5L6 | 2.000 | +6.250 | +6.377 | T |
| U1U2 | 2.000 | -10.000 | -10.201 | C |
| U2U3 | 2.000 | -11.250 | -11.476 | C |
| U3U4 | 2.000 | -11.250 | -11.476 | C |
| U4U5 | 2.000 | -10.000 | -10.201 | C |
| L0U1 | 2.828 | -8.839 | -9.019 | C |
| L6U5 | 2.828 | -8.839 | -9.019 | C |
| L1U1 | 2.000 | +2.500 | +2.511 | T |
| L2U2 | 2.000 | -1.250 | -1.309 | C |
| L3U3 | 2.000 | +0.000 | -0.029 | C |
| L4U4 | 2.000 | -1.250 | -1.309 | C |
| L5U5 | 2.000 | +2.500 | +2.511 | T |
| U1L2 | 2.828 | +5.303 | +5.408 | T |
| U5L4 | 2.828 | +5.303 | +5.408 | T |
| U2L3 | 2.828 | +1.768 | +1.803 | T |
| U4L3 | 2.828 | +1.768 | +1.803 | T |

### 5. Material and Cross-Section Selection

**Cross-section:** I used **round tubes** because they have a large moment of inertia for their area, which helps against buckling, and they buckle the same in every direction.

**Material:** I compared aluminum and steel:

| | 6061-T6 Aluminum | A500 Steel |
|---|---|---|
| Yield strength σ<sub>y</sub> | 276 MPa | 317 MPa |
| Elastic modulus E | 68.9 GPa | 200 GPa |
| Density ρ | 2700 kg/m³ | 7850 kg/m³ |

The forces in this truss are small, so many members end up as the smallest available tube no matter what. Aluminum is about 3 times lighter than steel for the same tube, so I chose **aluminum**.

**Tube properties** (1 in = 25.4 mm, d = D − 2t):

A = (π/4)(D² − d²)  I = (π/64)(D⁴ − d⁴)

| Member group | Tube (OD × wall) | A (mm²) | I (mm⁴) |
|---|---|---|---|
| Bottom chord | 1″ × 0.065″ | 123.2 | 8 726 |
| Top chord | 2″ × 0.125″ | 475.0 | 135 280 |
| End posts | 2.5″ × 0.120″ | 578.9 | 265 100 |
| Verticals | 1.25″ × 0.065″ | 156.1 | 17 732 |
| Diagonals | 1″ × 0.065″ | 123.2 | 8 726 |

Example (top chord): D = 50.80 mm, t = 3.175 mm, d = 44.45 mm
A = (π/4)(50.80² − 44.45²) = 475.0 mm², I = (π/64)(50.80⁴ − 44.45⁴) = 135 280 mm⁴

**Stress analysis**

- Tension members: σ = F/A, FoS = σ<sub>y</sub> / σ
- Compression members: a long, slender member in compression fails by buckling (bending sideways) before it yields. I checked this with the Euler buckling formula for a pin-ended column, P<sub>cr</sub> = π²EI/L², which I looked up. FoS = P<sub>cr</sub> / F, using the size of F without the minus sign.

Example 1, top chord U2U3:
P<sub>cr</sub> = π²(68 900 N/mm²)(135 280 mm⁴) / (2000 mm)² = 23 000 N = 23.0 kN
FoS = 23.0 / 11.48 = **2.00 ✓** 

All members:

| Member | F (kN) | Tube | A (mm²) | σ (MPa) | P<sub>cr</sub> (kN) | FoS |
|---|---|---|---|---|---|---|
| L0L1 | +6.38 | 1"×0.065" | 123.2 | +51.8 | — | 5.33 |
| L1L2 | +6.38 | 1"×0.065" | 123.2 | +51.8 | — | 5.33 |
| L2L3 | +10.20 | 1"×0.065" | 123.2 | +82.8 | — | 3.33 |
| L3L4 | +10.20 | 1"×0.065" | 123.2 | +82.8 | — | 3.33 |
| L4L5 | +6.38 | 1"×0.065" | 123.2 | +51.8 | — | 5.33 |
| L5L6 | +6.38 | 1"×0.065" | 123.2 | +51.8 | — | 5.33 |
| U1U2 | -10.20 | 2"×0.125" | 475.0 | -21.5 | 23.00 | 2.25 |
| U2U3 | -11.48 | 2"×0.125" | 475.0 | -24.2 | 23.00 | 2.00 |
| U3U4 | -11.48 | 2"×0.125" | 475.0 | -24.2 | 23.00 | 2.00 |
| U4U5 | -10.20 | 2"×0.125" | 475.0 | -21.5 | 23.00 | 2.25 |
| L0U1 | -9.02 | 2.5"×0.120" | 578.9 | -15.6 | 22.53 | 2.50 |
| L6U5 | -9.02 | 2.5"×0.120" | 578.9 | -15.6 | 22.53 | 2.50 |
| L1U1 | +2.51 | 1.25"×0.065" | 156.1 | +16.1 | — | 17.16 |
| L2U2 | -1.31 | 1.25"×0.065" | 156.1 | -8.4 | 3.01 | 2.30 |
| L3U3 | -0.03 | 1.25"×0.065" | 156.1 | -0.2 | 3.01 | — |
| L4U4 | -1.31 | 1.25"×0.065" | 156.1 | -8.4 | 3.01 | 2.30 |
| L5U5 | +2.51 | 1.25"×0.065" | 156.1 | +16.1 | — | 17.16 |
| U1L2 | +5.41 | 1"×0.065" | 123.2 | +43.9 | — | 6.29 |
| U5L4 | +5.41 | 1"×0.065" | 123.2 | +43.9 | — | 6.29 |
| U2L3 | +1.80 | 1"×0.065" | 123.2 | +14.6 | — | 18.86 |
| U4L3 | +1.80 | 1"×0.065" | 123.2 | +14.6 | — | 18.86 |

Every member has FoS ≥ 2.0 ✓

### 6. Vertical Deflection (Unit-Load Method)

To find the deflection at midspan (joint L3), I applied a 1 N downward load at L3 by itself and found the member forces f from that load. The deflection is:

δ = Σ (F · f · L) / (A · E)

where F is the real member force and f is the member force from the 1 N load.

![Unit load at L3 and the resulting member forces f]({{ "/assets/images/truss-unitload.png" | relative_url }})

Example, L2L3: (10 201)(1.0)(2000) / [(123.2)(68 900)] = 2.40 mm

| Member | F (N) | f (N/N) | L (mm) | A (mm²) | F·f·L/(A·E) (mm) |
|---|---|---|---|---|---|
| L0L1 | +6377 | +0.5000 | 2000 | 123.2 | 0.751 |
| L1L2 | +6377 | +0.5000 | 2000 | 123.2 | 0.751 |
| L2L3 | +10201 | +1.0000 | 2000 | 123.2 | 2.404 |
| L3L4 | +10201 | +1.0000 | 2000 | 123.2 | 2.404 |
| L4L5 | +6377 | +0.5000 | 2000 | 123.2 | 0.751 |
| L5L6 | +6377 | +0.5000 | 2000 | 123.2 | 0.751 |
| U1U2 | -10201 | -1.0000 | 2000 | 475.0 | 0.623 |
| U2U3 | -11476 | -1.5000 | 2000 | 475.0 | 1.052 |
| U3U4 | -11476 | -1.5000 | 2000 | 475.0 | 1.052 |
| U4U5 | -10201 | -1.0000 | 2000 | 475.0 | 0.623 |
| L0U1 | -9019 | -0.7071 | 2828 | 578.9 | 0.452 |
| L6U5 | -9019 | -0.7071 | 2828 | 578.9 | 0.452 |
| L1U1 | +2511 | +0.0000 | 2000 | 156.1 | 0.000 |
| L2U2 | -1309 | -0.5000 | 2000 | 156.1 | 0.122 |
| L3U3 | -29 | -0.0000 | 2000 | 156.1 | 0.000 |
| L4U4 | -1309 | -0.5000 | 2000 | 156.1 | 0.122 |
| L5U5 | +2511 | +0.0000 | 2000 | 156.1 | 0.000 |
| U1L2 | +5408 | +0.7071 | 2828 | 123.2 | 1.274 |
| U5L4 | +5408 | +0.7071 | 2828 | 123.2 | 1.274 |
| U2L3 | +1803 | +0.7071 | 2828 | 123.2 | 0.425 |
| U4L3 | +1803 | +0.7071 | 2828 | 123.2 | 0.425 |
| **Σ** | | | | | **15.71** |

**δ = 15.7 mm ≤ 25 mm ✓**

### 7. Total Structural Mass

Mass = ρ · A · L for each member:

| Group | Count × Length | Mass (kg) |
|---|---|---|
| Bottom chord | 6 × 2.0 m | 6 × 2700(123.2×10⁻⁶)(2.0) = 3.99 |
| Top chord | 4 × 2.0 m | 4 × 2700(475.0×10⁻⁶)(2.0) = 10.26 |
| End posts | 2 × 2.828 m | 2 × 2700(578.9×10⁻⁶)(2.828) = 8.84 |
| Verticals | 5 × 2.0 m | 5 × 2700(156.1×10⁻⁶)(2.0) = 4.22 |
| Diagonals | 4 × 2.828 m | 4 × 2700(123.2×10⁻⁶)(2.828) = 3.76 |
| **One truss** | | **31.07** |
| **Both trusses** | | **62.1** |

### 8. Final Design

The final design is a 6-panel aluminum Pratt truss, 2.0 m tall. The geometry is in Section 1 and the tube sizes are in Section 5.

| Requirement | Result |
|---|---|
| Lowest factor of safety | 2.00 ≥ 2.0 ✓ |
| Midspan deflection | 15.7 mm ≤ 25 mm ✓ |
| Total mass (both trusses) | 62.1 kg |

**Engineering Recommendations**
- The top chord needs to be placed sideways at each joint so it can't buckle out of plane. Since 2.0 m is too short for overhead bracing, the verticals should be rigidly connected to the floor beams.
- The top chord is right at FoS = 2.00. For more margin, the next tube size up (2″ × 0.188″) raises it to about 2.7 for 4.7 kg more per truss.
- Gusset plates, bolts, floor beams and the deck were not included in the mass, and a real design should also check wind and loads.

## AI Disclosure

I used Claude to help make the figures and format this page.

For the figures, I gave Claude my calculated numbers and some example truss diagrams from the textbook. Then I had it draw the truss model for my design. I checked each image as it went, and that's how I got the structure, FBD, and reaction PNGs on this page. All the numbers in them are from my own calculations. Claude didn't do any of the math.

This was also my first time using GitHub, so Claude helped me with the page formatting: the tables, the subscripts, and the general layout. The work and calculations are all mine. Claude just helped me present them. 
