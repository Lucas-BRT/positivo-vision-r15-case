# PETG print orientation and long-term fit

## Which measured material properties matter for the rail and latch?

### Takeaway

FFF PETG responds differently to tension, compression, and crack opening. Orient and shape the connectors so broad shoulders carry service loads. Print test pieces with the exact orientation and perimeter layout planned for the case.

### Cited Findings

- Azcaray and colleagues compared two orientations in unreinforced FFF PETG with 100% rectilinear infill, 0.2 mm layers, and three repeats per orientation and test. Mean tensile strength was 41.68 MPa along deposition and 12.26 MPa across it. Mean compressive strength was 69.42 and 62.64 MPa, respectively. Transverse mode-I fracture toughness was about half the load-aligned value. These numbers characterize the test specimens and printing process. [Combined tensile, compression, and fracture tests, Tables 1–4 and Figure 10](https://www.mdpi.com/2076-3417/16/19/9401)
- Mercado-Colmenero and Martin-Doñate tested PETG in uniaxial compression using cylindrical specimens and a variable-section case-study part. They compared four infill patterns and Z and X/Y print directions. The particular part displaced less in the X/Y builds than in the Z builds at 600 N. This is a preprint about elastic compression in its own geometries. [alphaXiv preprint, Tables 6–12](https://www.alphaxiv.org/abs/2508.13164?utm_source=alphaxiv-mcp&utm_medium=mcp)

### Inferences

- A key that bears on two broad shoulders and a generously supported rail root is preferable to a flexible lip that carries the sustained joint load across layers. Use a radius at a snap-arm root, keep the intended flex span clear, and place flexible arms so continuous extrusion paths follow their length where possible.
- A diagonal seam can redistribute where a load crosses the case. It still needs a joint profile that transfers that load. Use dimensional and mechanical results on the whole joint to compare seam shapes.

### Gaps

- The measured strengths above do not establish an allowable load for the enclosure, its rail lips, or its latches. No paper in this evidence set compares the proposed PETG diagonal seam with the straight baseline while holding rail geometry, mass and toolpaths fixed.

## How do sustained load, temperature and filament source change retention?

### Takeaway

An interference fit can loosen even at room temperature. Give the seam key a positive stop or released catch so the shoulders still retain it after initial grip changes.

### Cited Findings

- Valvez and colleagues measured stress relaxation and creep of separately printed neat PETG specimens at room temperature. After three hours with compressive displacement fixed, stress was 10.5%, 13.8%, and 16.4% below its initial value for displacements selected to start at 25%, 50%, and 75% of compressive yield stress. In constant-stress tests at the corresponding stress levels, displacement increased by 5.5%, 7.4%, and 16.4%. [Aerospace 9, 124, Figures 6–7](https://www.mdpi.com/2226-4310/9/3/124)
- Stankevics and colleagues tested unidirectional Devil Design PETG at a mean 21.3 °C. At half of each orientation’s tensile strength, five-hour creep was about 5% of the immediate elastic strain and about 10% after 20 hours. The percentage is relative to immediate strain. It does not represent percent dimensional growth or a prediction for a closed joint. [Polymers 17, 2075, §§3–4.3](https://www.mdpi.com/2073-4360/17/15/2075)
- Vaňková and colleagues measured monotonic and cyclic tension and compression at several temperatures on flat-printed, fully filled PETG bars with a ±45° raster. They fit a temperature-dependent elastic-plastic damage model to the measurements. [Polymer 284, 126295](https://doi.org/10.1016/j.polymer.2023.126295)
- Yost and colleagues examined Overture, Hatchbox, and Polymaker filaments. Their accelerated physical-aging experiments found filament-dependent changes in tensile strength and strain at break. Specimens of all three brands showed embrittlement after an exposure estimated to represent one year at 25 °C. This was an aging and tensile study. It did not directly measure interference-fit retention. [RSC Applied Polymers 3, 934–947](https://doi.org/10.1039/D5LP00045A) · [Supplementary measurements](https://www.rsc.org/suppdata/d5/lp/d5lp00045a/d5lp00045a1.pdf)

### Inferences

- For a sliding joint, use shoulders to carry transverse load, a hard stop to seat the key, and a releasable catch or interference feature that needs only small assembly deflection to resist withdrawal. Favor a catch that relaxes after seating. Treat friction as a source of fit and rattle control.
- Measure actual temperatures near the outlet-side rail, cable strain relief, and latch. The adapter rating, processor temperature, bulk glass-transition temperature, and accelerated-aging setpoints do not give the local attachment temperature.

### Gaps

- No warm retention curve or service life has been established for the case’s actual PETG spool, dimensions, loads, orientation and print profile. AlphaXiv discovery also found a flexural-creep study that sounded material-agnostic. Reading its full text through the MCP confirmed the experiments used PLA only. [Fischbach and Weinberg, arXiv:2302.11240](https://www.alphaxiv.org/abs/2302.11240?utm_source=alphaxiv-mcp&utm_medium=mcp)

## How should the case joints be screened before full prints?

### Takeaway

Measure fit on small replicas of the real interfaces, then compare full assemblies. Use the same spool, nozzle, layer height, perimeters, extrusion profile, and part orientation at both stages.

### Cited Findings

- Muñiz-Ochoa and colleagues measured printed fits in PLA and PETG across five attachment types including clips and sliding guides, evaluating clearance, transition and interference fits. Their experimental PETG shapes needed CAD compensations of 0.15–0.30 mm. That range belongs to their geometries and measurement convention. [Revista UIS Ingenierías 25(4), 1–26](https://doi.org/10.18273/revuin.v25n4-2026001)
- The cited room-temperature PETG studies distinguish holding load while displacement changes from holding displacement while force falls. Test and describe those two conditions separately. [Compressive stress relaxation and creep](https://www.mdpi.com/2226-4310/9/3/124) · [Tensile creep and recovery](https://www.mdpi.com/2073-4360/17/15/2075)

### Inferences

- Print at least three copies of each test geometry where time permits. Use the case generator’s tight, nominal, and loose key sizes. Record which CAD dimension changes per face, then measure the actual key width and throat and record insertion, extraction and release force using the same fixture and pull direction. Include the first-layer region and actual lip thickness. A pin gauge alone would miss the rail’s combined flexure, friction and capture.
- Recheck at room temperature and after a representative warm dwell. Measure retained force, residual gap, and any whitening or layer splitting. Add a repeated assembly and release check. Treat a short dwell and a small number of cycles as screening conditions, not a lifetime qualification.
- For a straight vs diagonal vs rounded chevron comparison, keep material, print profile, bearing area and key spacing alike where the geometry allows. Record printed mass and seam length. With inert hardware substitutes and identical supports, compare center-load deflection, seam opening under torsion, and residual movement after unloading. Draw conclusions from the load and failure mode measured for each coupon or assembly.

### Gaps

- Fit, body twist, release force, acceptable play, and temperature limits still need project-specific acceptance criteria. There are no physical enclosure tests in these notes.
