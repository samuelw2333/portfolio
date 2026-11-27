---
layout: project
title: Lightweight Pedestrian Truss Bridge
description: ENGRD 2020 design project — a 12 m aluminum Pratt truss footbridge sized for minimum weight with a factor of safety of 2
technologies:
  - Statics
  - Python
  - NumPy
  - Matplotlib
featured: true
image: /assets/images/truss-hero.png
imagealt: Elevation of a six-panel Pratt truss with each member colored blue for tension or orange for compression and labeled with its force in kilonewtons
---

## Executive summary

The Ithaca community needs a 12 m pedestrian bridge across a narrow gorge that carries a 30 kN crowd load safely with as little material as possible. I compared three truss types (Pratt, Howe, Warren), five truss heights (2.0–3.0 m) and two materials (6061-T6 aluminum, A500 steel). For every combination I found the lightest set of stock round tubes that passed all checks. The recommended design is a **six-panel aluminum Pratt truss, 2.0 m tall**:

| Result | Value | Requirement |
|---|---|---|
| Mass of both trusses | **62.1 kg** (31.07 kg each) | minimize |
| Lowest member factor of safety | **2.00** (top chord buckling) | ≥ 2.0 |
| Midspan deflection, live load + self-weight | **15.7 mm** | ≤ 25 mm |
| Members / joints | 21 / 12 per truss, statically determinate and rigid | rigid, pin-jointed, symmetric |

The Pratt layout won because its long diagonals carry **tension** and only the short 2 m verticals and chords carry compression. Buckling, not yield, sets the size of compression members, so keeping those members short is what saves weight.

## Given

- Span L = 12 m, width b = 2.0 m, truss height h between 2.0 and 3.0 m
- Total pedestrian load W = 30 kN, uniformly distributed, shared equally by the two longitudinal trusses
- Pin support at A (left), roller at B (right); planar, pin-jointed, symmetric about midspan
- Factor of safety FoS ≥ 2.0; midspan deflection δ ≤ 25 mm
- Self-weight of the truss members must be included in the final check

## Find

1. A truss configuration (topology and height)
2. A material and a tube size for every member
3. Proof that every member has FoS ≥ 2.0 and that δ ≤ 25 mm
4. The lightest design that satisfies 1–3

## Plan

1. **Load path:** turn the deck load into point loads at the truss joints.
2. **Concepts:** sketch Pratt, Howe and Warren trusses and check that each one is rigid and determinate.
3. **Analysis:** support reactions from global equilibrium, then member forces from the method of joints (checked with the method of sections).
4. **Sizing:** choose round tubes so that tension members don't yield and compression members don't buckle (Euler) or local-buckle, each with FoS ≥ 2.
5. **Deflection:** unit-load (virtual work) method, δ = Σ F·f·L/(A·E).
6. **Optimize:** search every combination of topology × height × material × tube size and keep the lightest design that passes. Add self-weight and repeat until the sizes stop changing.
7. **Verify:** check the deflection independently with a stiffness-matrix model.

---

## Solution

### 1. Load path: deck → floor beams → trusses

![Bridge cross-section showing the uniform deck load splitting into 15 kN per truss]({{ "/assets/images/truss-loadpath.png" | relative_url }})

The deck spans across the bridge between transverse **floor beams** at each bottom-chord joint, and the floor beams deliver their load to the two trusses. Because the load and the cross-section are both symmetric, each truss takes half:

W<sub>truss</sub> = W / 2 = 30 kN / 2 = **15 kN per truss**

Equivalent deck pressure (shown for physical meaning only): w = 30 kN / (12 m × 2 m) = 1.25 kN/m².

With six 2.0 m panels, each interior bottom joint collects one full panel of deck (tributary length 2 m) and each end joint collects half a panel (1 m):

- Interior joints L1–L5: P = 15 kN × (2 m / 12 m) = **2.50 kN**
- End joints L0, L6: P = 15 kN × (1 m / 12 m) = **1.25 kN**
- Check: 5(2.50) + 2(1.25) = 12.5 + 2.5 = 15.0 kN ✓

The end-joint loads sit directly over the supports, so they go straight into the reactions and cause no member force.

### 2. Initial sketches and proposed geometry

![Pratt, Howe and Warren truss concepts with members colored by tension or compression]({{ "/assets/images/truss-concepts.png" | relative_url }})

I set the panel length at 2.0 m (six panels), which gives 45° diagonals when h = 2.0 m. That angle is efficient for shear, and the short panels keep the compression chords short.

| Concept | What carries compression | Notes |
|---|---|---|
| **Pratt** | top chord, end posts, short verticals | long diagonals are in **tension**, so they can't buckle |
| Howe | top chord, end posts, long **diagonals** | the 2.83 m diagonals buckle easily, so they need heavy tubes |
| Warren | top chord and half of the diagonals | no verticals, but every other 2.24 m diagonal is in compression |

**Determinacy and rigidity of the Pratt truss.** Joints j = 12 (L0–L6, U1–U5), members m = 21, reactions r = 3 (A<sub>x</sub>, A<sub>y</sub>, B<sub>y</sub>):

m + r = 21 + 3 = 24 = 2j = 2(12) = 24 ✓

So the truss is statically determinate. It is also a *simple truss*: it is built entirely of triangles added one at a time, so it is rigid. Member forces therefore depend only on geometry and loads, not on the tube sizes. The only feedback between sizing and forces is self-weight.

![Final geometry with joint labels, dimensions and member groups]({{ "/assets/images/truss-geometry.png" | relative_url }})

**Joint coordinates** (origin at A, x to the right, y up, in m): L<sub>i</sub> = (2i, 0) for i = 0…6; U<sub>i</sub> = (2i, 2.0) for i = 1…5.

**Member lengths:** chords and verticals = 2.000 m; diagonals and end posts = √(2.0² + 2.0²) = √8 = 2.828 m.

**Direction cosines of the 45° members:** cos θ = sin θ = 2.0 / 2.828 = 0.7071.

### 3. Free body diagram and reactions

![Free body diagram of one truss with joint loads and support reactions]({{ "/assets/images/truss-fbd.png" | relative_url }})

The hand calculation uses the live load only (15 kN). Self-weight is added in Section 5.

ΣF<sub>x</sub> = 0: A<sub>x</sub> = 0 (no horizontal loads).

ΣM<sub>A</sub> = 0 (counter-clockwise positive):

B<sub>y</sub>(12) − 1.25(0) − 2.50(2 + 4 + 6 + 8 + 10) − 1.25(12) = 0

B<sub>y</sub>(12) − 2.50(30) − 15 = 0 → B<sub>y</sub>(12) = 75 + 15 = 90 → **B<sub>y</sub> = 7.50 kN**

ΣF<sub>y</sub> = 0: A<sub>y</sub> + B<sub>y</sub> − 15 = 0 → **A<sub>y</sub> = 7.50 kN** (as symmetry requires)

### 4. Member forces: method of joints

Sign convention: tension (T) is positive, and a member in tension pulls *away* from the joint. Every 45° member contributes 0.7071·F to both ΣF<sub>x</sub> and ΣF<sub>y</sub>. Joints are solved in an order that leaves at most two unknowns each time.

![Joint free body diagrams for L0, L1, U1, L2, U2 and L3]({{ "/assets/images/truss-joints.png" | relative_url }})

**Joint L0.** Members L0U1 (up-right at 45°) and L0L1 (right). External forces: A<sub>y</sub> = 7.50 kN up, 1.25 kN down.

ΣF<sub>y</sub>: 7.50 − 1.25 + 0.7071·F<sub>L0U1</sub> = 0 → F<sub>L0U1</sub> = −6.25 / 0.7071 = **−8.839 kN (C)**

ΣF<sub>x</sub>: F<sub>L0L1</sub> + 0.7071·F<sub>L0U1</sub> = 0 → F<sub>L0L1</sub> = −0.7071(−8.839) = **+6.250 kN (T)**

**Joint L1.** Members L0L1 (left), L1L2 (right), L1U1 (up). Load 2.50 kN down.

ΣF<sub>y</sub>: F<sub>L1U1</sub> − 2.50 = 0 → **F<sub>L1U1</sub> = +2.500 kN (T)**. This member is a hanger that lifts the floor beam load up to U1.

ΣF<sub>x</sub>: −F<sub>L0L1</sub> + F<sub>L1L2</sub> = 0 → **F<sub>L1L2</sub> = +6.250 kN (T)**

**Joint U1.** Members L0U1 (direction to L0 = (−0.7071, −0.7071)), L1U1 (down), U1U2 (right), U1L2 (direction to L2 = (+0.7071, −0.7071)).

ΣF<sub>y</sub>: −0.7071·F<sub>L0U1</sub> − F<sub>L1U1</sub> − 0.7071·F<sub>U1L2</sub> = 0

−0.7071(−8.839) − 2.500 − 0.7071·F<sub>U1L2</sub> = 0 → 6.250 − 2.500 = 0.7071·F<sub>U1L2</sub> → **F<sub>U1L2</sub> = +5.303 kN (T)**

ΣF<sub>x</sub>: −0.7071·F<sub>L0U1</sub> + F<sub>U1U2</sub> + 0.7071·F<sub>U1L2</sub> = 0

6.250 + F<sub>U1U2</sub> + 3.750 = 0 → **F<sub>U1U2</sub> = −10.000 kN (C)**

**Joint L2.** Members L1L2 (left), L2L3 (right), L2U2 (up), U1L2 (direction to U1 = (−0.7071, +0.7071)). Load 2.50 kN down.

ΣF<sub>y</sub>: F<sub>L2U2</sub> + 0.7071(5.303) − 2.50 = 0 → F<sub>L2U2</sub> = 2.50 − 3.75 = **−1.250 kN (C)**

ΣF<sub>x</sub>: −6.250 + F<sub>L2L3</sub> − 0.7071(5.303) = 0 → F<sub>L2L3</sub> = 6.250 + 3.750 = **+10.000 kN (T)**

**Joint U2.** Members U1U2 (left), U2U3 (right), L2U2 (down), U2L3 (direction to L3 = (+0.7071, −0.7071)).

ΣF<sub>y</sub>: −F<sub>L2U2</sub> − 0.7071·F<sub>U2L3</sub> = 0 → 1.250 = 0.7071·F<sub>U2L3</sub> → **F<sub>U2L3</sub> = +1.768 kN (T)**

ΣF<sub>x</sub>: −F<sub>U1U2</sub> + F<sub>U2U3</sub> + 0.7071·F<sub>U2L3</sub> = 0 → 10.000 + F<sub>U2U3</sub> + 1.250 = 0 → **F<sub>U2U3</sub> = −11.250 kN (C)**

**Joint U3.** U2U3 and U3U4 are collinear and U3 carries no load, so **F<sub>L3U3</sub> = 0** (zero-force member). It still matters: it braces joint U3, which sets the top chord's in-plane buckling length at 2 m instead of 4 m.

**Check at joint L3:** ΣF<sub>y</sub> = 2(0.7071)(1.768) + 0 − 2.50 = 2.500 − 2.500 = 0 ✓. The right half follows by symmetry.

**Method-of-sections check.** Cut through panel 3 (members U2U3, U2L3, L2L3) and take moments about L3 (x = 6 m) using the left part:

ΣM<sub>L3</sub> = 0: 7.50(6) − 1.25(6) − 2.50(4) − 2.50(2) + F<sub>U2U3</sub>(h) = 0

45 − 7.5 − 10 − 5 + F<sub>U2U3</sub>(2.0) = 0 → 22.5 + 2.0·F<sub>U2U3</sub> = 0 → F<sub>U2U3</sub> = −11.25 kN ✓

The 22.5 kN·m is the midspan bending moment of a simply supported beam, W<sub>truss</sub>·L/8 = 15(12)/8 = 22.5 kN·m. Physically, the chords form a couple that resists the bending moment, and the web members carry the shear.

### 5. Self-weight

Each member's weight, m<sub>i</sub>·g = ρ·A<sub>i</sub>·L<sub>i</sub>·g, is lumped half at each of its end joints. Because the tube areas depend on the forces, I iterated: size → add self-weight → re-solve → re-size. The sizes stopped changing after two passes. Example joint loads:

- U3: ½(m<sub>U2U3</sub> + m<sub>U3U4</sub> + m<sub>L3U3</sub>)·g = ½(2.565 + 2.565 + 0.843)(9.81) = **29.3 N**
- L3: 2500 + ½(2×0.665 + 0.843 + 2×0.941)(9.81) = 2500 + 19.9 = **2519.9 N**

Total self-weight per truss = 31.07 kg × 9.81 m/s² = 304.8 N, so the reactions become A<sub>y</sub> = B<sub>y</sub> = (15 000 + 304.8)/2 = **7652 N**. Self-weight raises the member forces by about 2%:

| Member | Group | L (m) | F, live only (kN) | F, live + self-weight (kN) | T/C |
|---|---|---|---|---|---|
| L0L1 | bottom chord | 2.000 | +6.250 | +6.377 | T |
| L1L2 | bottom chord | 2.000 | +6.250 | +6.377 | T |
| L2L3 | bottom chord | 2.000 | +10.000 | +10.201 | T |
| L3L4 | bottom chord | 2.000 | +10.000 | +10.201 | T |
| L4L5 | bottom chord | 2.000 | +6.250 | +6.377 | T |
| L5L6 | bottom chord | 2.000 | +6.250 | +6.377 | T |
| U1U2 | top chord | 2.000 | -10.000 | -10.201 | C |
| U2U3 | top chord | 2.000 | -11.250 | -11.476 | C |
| U3U4 | top chord | 2.000 | -11.250 | -11.476 | C |
| U4U5 | top chord | 2.000 | -10.000 | -10.201 | C |
| L0U1 | end posts | 2.828 | -8.839 | -9.019 | C |
| L6U5 | end posts | 2.828 | -8.839 | -9.019 | C |
| L1U1 | verticals | 2.000 | +2.500 | +2.511 | T |
| L2U2 | verticals | 2.000 | -1.250 | -1.309 | C |
| L3U3 | verticals | 2.000 | +0.000 | -0.029 | C |
| L4U4 | verticals | 2.000 | -1.250 | -1.309 | C |
| L5U5 | verticals | 2.000 | +2.500 | +2.511 | T |
| U1L2 | diagonals | 2.828 | +5.303 | +5.408 | T |
| U5L4 | diagonals | 2.828 | +5.303 | +5.408 | T |
| U2L3 | diagonals | 2.828 | +1.768 | +1.803 | T |
| U4L3 | diagonals | 2.828 | +1.768 | +1.803 | T |

![Final member forces including self-weight]({{ "/assets/images/truss-hero.png" | relative_url }})

### 6. Material and cross-section selection

**Cross-section: round tube.** A tube places material far from the centroid, so it has a large I for its A, which is what resists buckling. Its I is also the same in every direction, so a member is equally stiff in-plane and out-of-plane. Tubes are stocked in standard OD × wall sizes.

**Material properties used** (wrought, at room temperature):

| Property | 6061-T6 aluminum | A500 Gr. C steel (round HSS) |
|---|---|---|
| Yield strength σ<sub>y</sub> | 276 MPa | 317 MPa |
| Elastic modulus E | 68.9 GPa | 200 GPa |
| Density ρ | 2700 kg/m³ | 7850 kg/m³ |
| σ<sub>y</sub> / ρ (strength per weight) | 102 kN·m/kg | 40 kN·m/kg |
| E / ρ (stiffness per weight) | 25.5 MN·m/kg | 25.5 MN·m/kg |

Both materials have the same stiffness-to-weight ratio. Aluminum, however, is 2.5 times stronger per kilogram, and here many members are sized by the smallest stock tube rather than by stress. Aluminum therefore gives **46% less weight** (62.1 kg vs. 115 kg for the lightest steel design).

**Tube section properties.** Inch sizes are converted with 1 in = 25.4 mm (exact). For outer diameter D and wall t, the inner diameter is d = D − 2t, and

A = (π/4)(D² − d²)  I = (π/64)(D⁴ − d⁴)

| Group | Tube | D (mm) | t (mm) | d (mm) | A (mm²) | I (mm⁴) | D/t |
|---|---|---|---|---|---|---|---|
| Bottom chord | 1″ × 0.065″ | 25.40 | 1.651 | 22.098 | 123.2 | 8 726 | 15.4 |
| Top chord | 2″ × 0.125″ | 50.80 | 3.175 | 44.450 | 475.0 | 135 280 | 16.0 |
| End posts | 2.5″ × 0.120″ | 63.50 | 3.048 | 57.404 | 578.9 | 265 100 | 20.8 |
| Verticals | 1.25″ × 0.065″ | 31.75 | 1.651 | 28.448 | 156.1 | 17 732 | 19.2 |
| Diagonals | 1″ × 0.065″ | 25.40 | 1.651 | 22.098 | 123.2 | 8 726 | 15.4 |

Worked example for the top chord: d = 50.80 − 2(3.175) = 44.45 mm

A = (π/4)(50.80² − 44.45²) = (π/4)(2580.64 − 1975.80) = (π/4)(604.84) = 475.0 mm²

I = (π/64)(50.80⁴ − 44.45⁴) = (π/64)(6 659 703 − 3 903 795) = (π/64)(2 755 908) = 135 280 mm⁴

Members are grouped into five sizes (bottom chord, top chord, end posts, verticals, diagonals). Five sizes keep fabrication simple: fewer distinct tubes and repeated gusset details.

### 7. Strength checks (FoS ≥ 2.0)

Units: 1 MPa = 1 N/mm², 1 GPa = 1000 N/mm², so E = 68 900 N/mm².

**Tension members (yield):** FoS = σ<sub>y</sub> / σ = σ<sub>y</sub>·A / F

**Compression members:** FoS = min(σ<sub>y</sub>·A, P<sub>cr</sub>) / |F|, with the Euler buckling load for a pinned–pinned member (effective length factor K = 1):

P<sub>cr</sub> = π²·E·I / (K·L)²

**Local wall buckling:** a thin tube wall can crinkle before the member buckles as a whole. I required every compression tube to be *compact*, D/t ≤ 0.11·E/σ<sub>y</sub>. This is the AISC 360 Table B4.1a non-slender limit for round HSS in axial compression, applied to both materials. For aluminum the limit is 0.11(68 900)/276 = **27.5**. Every tube above is below 21 ✓. This check eliminated the thin-wall 3″ × 0.065″ tube (D/t = 46) that a buckling-only search had picked.

**Worked check 1: top chord U2U3 (most critical member), F = −11.476 kN**

P<sub>cr</sub> = π²(68 900 N/mm²)(135 280 mm⁴) / (2000 mm)² = (9.8696)(68 900)(135 280) / 4 000 000 = 22 998 N = 23.00 kN

Squash load σ<sub>y</sub>·A = 276(475.0) = 131 100 N = 131.1 kN > P<sub>cr</sub>, so buckling governs.

FoS = 23.00 / 11.476 = **2.00 ✓**

**Worked check 2: end post L0U1, F = −9.019 kN, L = 2828 mm**

P<sub>cr</sub> = (9.8696)(68 900)(265 100) / 2828.4² = 1.8027×10¹¹ / 8.0×10⁶ = 22 534 N = 22.53 kN → FoS = 22.53 / 9.019 = **2.50 ✓**

The end post is the longest compression member, because buckling strength falls off as 1/L². That is why it gets the largest tube.

**Worked check 3: vertical L2U2, F = −1.309 kN**

P<sub>cr</sub> = (9.8696)(68 900)(17 732) / 2000² = 3014 N = 3.01 kN → FoS = 3.01 / 1.309 = **2.30 ✓**

**Worked check 4: bottom chord L2L3 (tension), F = +10.201 kN**

σ = 10 201 N / 123.2 mm² = 82.8 MPa → FoS = 276 / 82.8 = **3.33 ✓**

This member already uses the smallest tube in the catalog, so its FoS is above 2 by default.

**All 21 members:**

| Member | Tube | A (mm²) | F (kN) | σ = F/A (MPa) | P<sub>cr</sub> (kN) | Capacity (kN) | Governs | FoS |
|---|---|---|---|---|---|---|---|---|
| L0L1 | 1" OD × 0.065" wall | 123.2 | +6.377 | +51.77 | — | 34.00 | yield | **5.33** |
| L1L2 | 1" OD × 0.065" wall | 123.2 | +6.377 | +51.77 | — | 34.00 | yield | **5.33** |
| L2L3 | 1" OD × 0.065" wall | 123.2 | +10.201 | +82.82 | — | 34.00 | yield | **3.33** |
| L3L4 | 1" OD × 0.065" wall | 123.2 | +10.201 | +82.82 | — | 34.00 | yield | **3.33** |
| L4L5 | 1" OD × 0.065" wall | 123.2 | +6.377 | +51.77 | — | 34.00 | yield | **5.33** |
| L5L6 | 1" OD × 0.065" wall | 123.2 | +6.377 | +51.77 | — | 34.00 | yield | **5.33** |
| U1U2 | 2" OD × 0.125" wall | 475.0 | -10.201 | -21.47 | 23.00 | 23.00 | buckling | **2.25** |
| U2U3 | 2" OD × 0.125" wall | 475.0 | -11.476 | -24.16 | 23.00 | 23.00 | buckling | **2.00** |
| U3U4 | 2" OD × 0.125" wall | 475.0 | -11.476 | -24.16 | 23.00 | 23.00 | buckling | **2.00** |
| U4U5 | 2" OD × 0.125" wall | 475.0 | -10.201 | -21.47 | 23.00 | 23.00 | buckling | **2.25** |
| L0U1 | 2.5" OD × 0.120" wall | 578.9 | -9.019 | -15.58 | 22.53 | 22.53 | buckling | **2.50** |
| L6U5 | 2.5" OD × 0.120" wall | 578.9 | -9.019 | -15.58 | 22.53 | 22.53 | buckling | **2.50** |
| L1U1 | 1.25" OD × 0.065" wall | 156.1 | +2.511 | +16.08 | — | 43.09 | yield | **17.16** |
| L2U2 | 1.25" OD × 0.065" wall | 156.1 | -1.309 | -8.38 | 3.01 | 3.01 | buckling | **2.30** |
| L3U3 | 1.25" OD × 0.065" wall | 156.1 | -0.029 | -0.19 | 3.01 | 3.01 | buckling | ∞ (≈0 force) |
| L4U4 | 1.25" OD × 0.065" wall | 156.1 | -1.309 | -8.38 | 3.01 | 3.01 | buckling | **2.30** |
| L5U5 | 1.25" OD × 0.065" wall | 156.1 | +2.511 | +16.08 | — | 43.09 | yield | **17.16** |
| U1L2 | 1" OD × 0.065" wall | 123.2 | +5.408 | +43.90 | — | 34.00 | yield | **6.29** |
| U5L4 | 1" OD × 0.065" wall | 123.2 | +5.408 | +43.90 | — | 34.00 | yield | **6.29** |
| U2L3 | 1" OD × 0.065" wall | 123.2 | +1.803 | +14.63 | — | 34.00 | yield | **18.86** |
| U4L3 | 1" OD × 0.065" wall | 123.2 | +1.803 | +14.63 | — | 34.00 | yield | **18.86** |

### 8. Deflection: unit-load (virtual work) method

The unit-load method finds the displacement of one joint in one direction:

1. **Real system:** find the member forces F under the actual loads (Section 5).
2. **Virtual system:** remove the real loads, apply a **1 N downward force at L3** (the point and direction where we want δ), and find the member forces f. The f values are dimensionless (N per N).
3. **Virtual work:** external virtual work equals internal virtual work, 1 · δ = Σ f · (F·L / A·E). Here F·L/(A·E) is each member's real elongation, so

δ<sub>L3</sub> = Σ F·f·L / (A·E)

![Virtual unit-load system with member forces f]({{ "/assets/images/truss-unitload.png" | relative_url }})

The f forces come from the same joint-by-joint solution as Section 4 with one 1 N load at L3. The reactions are 0.5 N each, so f<sub>L0U1</sub> = −0.5/0.7071 = −0.7071, f<sub>L0L1</sub> = +0.5, f<sub>L1U1</sub> = 0, f<sub>U1L2</sub> = +0.7071, f<sub>U1U2</sub> = −1.0, f<sub>L2U2</sub> = −0.5, f<sub>L2L3</sub> = +1.0, f<sub>U2L3</sub> = +0.7071, f<sub>U2U3</sub> = −1.5. Members with f = 0 (the hangers L1U1, L5U5 and the zero-force member L3U3) add nothing to δ<sub>L3</sub>.

Worked term for L2L3: F·f·L / (A·E) = (10 201)(1.0)(2000) / [(123.2)(68 900)] = 20 402 000 / 8 488 480 = 2.404 mm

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

**δ<sub>L3</sub> = 15.7 mm ≤ 25 mm ✓** (span/764). The bottom chord contributes half the deflection (7.8 mm) because it uses the smallest tubes and has the largest f values. Deflection is *not* the active constraint in this design, so the sizes are set by buckling and by the smallest stock tube.

**Independent verification.** I also built a 2D stiffness-matrix model: each member gets a 4 × 4 stiffness matrix (EA/L)[c, s] ⊗ [c, s] assembled into a 24 × 24 global matrix, solved for K·u = P with the pin and roller restraints. The midspan deflection matches the unit-load result to 0.01 mm.

![Deflected shape of the truss magnified 40 times]({{ "/assets/images/truss-deflected.png" | relative_url }})

### 9. Weight minimization

For each topology × height × material, the program:

1. lists, for each member group, every catalog tube (11 diameters × 6 walls) that passes yield, Euler buckling and compactness with FoS ≥ 2;
2. evaluates every combination of the passing tubes across the five groups and keeps the lightest one with δ ≤ 25 mm;
3. adds self-weight and repeats steps 1–2 until the chosen tubes stop changing.

![Mass of the lightest passing design versus truss height for each topology and material]({{ "/assets/images/truss-study.png" | relative_url }})

The study gave two findings:

- **Pratt beats Howe and Warren at every height.** In the Howe and Warren trusses the long diagonals are in compression and need 2–2.5″ tubes, while the Pratt diagonals are in tension and work with 1″ tubes.
- **The shortest allowed height (2.0 m) is lightest.** A taller truss lowers the chord forces (F<sub>chord</sub> ≈ M/h), but it also lengthens the end posts and verticals, and their buckling capacity drops with 1/L². Since deflection never governed, the shortest truss wins.

**Final mass per truss:**

| Group | Tube | Count × length | Mass = ρ·A·L (kg) |
|---|---|---|---|
| Bottom chord | 1″ × 0.065″ | 6 × 2.000 m | 6 × 2700(123.2×10⁻⁶)(2.0) = 3.99 |
| Top chord | 2″ × 0.125″ | 4 × 2.000 m | 4 × 2700(475.0×10⁻⁶)(2.0) = 10.26 |
| End posts | 2.5″ × 0.120″ | 2 × 2.828 m | 2 × 2700(578.9×10⁻⁶)(2.828) = 8.84 |
| Verticals | 1.25″ × 0.065″ | 5 × 2.000 m | 5 × 2700(156.1×10⁻⁶)(2.0) = 4.22 |
| Diagonals | 1″ × 0.065″ | 4 × 2.828 m | 4 × 2700(123.2×10⁻⁶)(2.828) = 3.76 |
| **One truss** | | | **31.07 kg** |
| **Both trusses** | | | **62.1 kg** |

### 10. Assumptions and limitations

- Joints are ideal pins and loads act only at joints (floor beams frame into the bottom-chord joints). The floor beams, deck and gusset plates are not part of the truss mass. Gussets and bolts typically add roughly 10–15%.
- The top chord and end posts are assumed braced out-of-plane at every panel point (K = 1, L = 2 m). With h = 2.0 m there is too little headroom for overhead bracing, so in practice this would be a *pony truss* stabilized by U-frames (verticals rigidly fixed to the floor beams). Alternatively, the 2.5 m design (69 kg total) leaves room for overhead bracing.
- Welding 6061-T6 roughly halves its strength near the weld, so the design assumes **bolted** gusset connections.
- The governing top chord sits exactly at FoS = 2.00. If the client wanted extra margin, the next tube size up (2″ × 0.188″) raises it to about 2.7 for +4.7 kg per truss.
- Only the specified 30 kN uniform load was checked. A real footbridge would also be checked for partial-span (unbalanced) crowd loads, wind, and pedestrian-induced vibration.

**Analysis code:** [truss.py]({{ "/assets/code/truss.py" | relative_url }}). This is the matrix truss solver, the unit-load deflection and the sizing search used for every number on this page.

---

## Reflection

Choosing a topology where the long members are in tension mattered far more for weight than fine-tuning tube sizes, so on a truss problem I would sketch where tension and compression go before computing anything. Doing a full hand analysis of one design first, then automating the search and checking it with a separate stiffness model, made the optimized result something I could trust rather than a black box.
