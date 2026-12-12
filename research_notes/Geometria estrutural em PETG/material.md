# FFF-printed PETG enclosures

## What guidance and load mode change?

### Takeaway

The strength of a solid tensile test body is not the strength of the lid, a thin rail or the bending junction. In the literature, the performance of the interfaces depends heavily on the orientation and changes according to the test.

### Cited Findings

- In PETG  without backup, ASTM D638, 100 Straight %, layer 0.2 mm, nozzle of 0.4 mm a 240 °C, three specimens per group, the last resistance was 41.68 ± 1.56 MPa with raster on load axle against 12.26 ± 0.14 Cross-sectional MPa in study configuration. Compression changed less, from 69.42 ± 0.85 for 62.64 ± 2.26 MPa (ASTM) D695). Mode I fracture toughness dropped approximately by half (ASTM) D5045). [Anisotropy and Defect Tolerance of FFF-Manufactured PETG tables 1–4](https://www.mdpi.com/2076-3417/16/19/9401)
- A comparison of two open printers with PETG, raster of 0°, ±45° e 90°, 100 Straight % and ASTM D638, use 23 ± 2 °C and newly printed samples. The combination of printer and orientation changed the result. The sample has two repetitions per condition and the experiment does not test flexion, joints or aging. [ Experimental Analysis of Layer Guidance Effects in FFF with PETG](https://www.mdpi.com/2504-4494/10/2/64)
- A printing study with temperature change, speed, density and orientation observes differences even for PETG from the same source. The authors explicitly did not test bending or adhesion between layers. [ Effects of fused filament manufacturing parameters on tensile performances](https://link.springer.com/article/10.1007/s44245-025-00158-8)

### Inferences

- Use wide support surfaces that load in contact and shearing, reduce the lever that opens the lips of the joint and apply fillets where the ribs end. The orientation of the test body must repeat the actual position on the table. Check on the slicer whether roots, walls and coupling points have continuous trajectories.
- For table case, the most representative test loads are foot flexion, torsion aperture and pull perpendicular to the plane in the amendments. Applying the 41.68 MPa value to the nominal area of the fitting would be an undue extrapolation.

### Gaps

-  Without testing the design geometry and PETG, no permissible voltage, weight limit, service life, permissible fall or carcass safety factor are known.

## What benefits do triangular ribs, honeycomb, and other reinforcement profiles provide?

### Takeaway

Triangles are used to lock load paths on a panel, but the form of filling in the slicer does not automatically predict the strength of a housing. The choice depends on the difference between stiffness and rupture, load mode and test geometry.

### Cited Findings

- In ISO traction 527-2 a 23 ± 2 °C, with 30 Fill %, the PETG hexagonal reached 18.54 ± 0.67 MPa, the linear 16.99 ± 0.52 MPa and the triangular 14.15 ± 0.70 MPa. Triangular and linear showed higher measured modulus than hexagonal. In microscopy, the authors associate the acute vertices of the triangular pattern to tension concentrations. The authors restrict the comparison of topologies to the regime of the 30%. for linear, 100% achieved 31.35 ± 0.33 MPa. [ Mechanical and Microstructural Response to Variable Infill, 3 and 5 tables](https://www.mdpi.com/2073-4360/18/5/654)
-  Another test compared triangle, grid, octect and hexagon at nominal densities of 25 a 100%, with a different profile and bodies. 25%, triangle and grid were almost tied (21.12 and 21.06 MPa). the triangle has reached 31.05 MPa a 100Nominal % against 27.05 MPa for grid. The divergence with test of 30% illustrates the dependence of protocol, slicing and section. [ Mechanical Properties of 3D-Printed PETG Samples, Results §3.1](https://iieta.org/node/15751)
- In sandwich panels with six cores of printed PETG, the pentagonal core led in bending (23.2 MPa and 322 N) and the hexagonal nucleus in traction (24.8 MPa). The study did not test the triangular core or the open joints of the case. [Influence of lattice-core geometry on FDM-printed PETG sandwich panels](https://link.springer.com/article/10.1186/s44147-026-01164-7)

### Inferences

- It is more useful to draw short, diagonal and connected CAD ribs to perimeter or supports that change the texture of the whole panel infill. Increasing the height of the section in critical points and using rounded transitions is a possibility of improving flexural stiffness; confer internal clearance and measure the deformation of the set.
- Displaced T amendment avoids making four ends coincide. Continuous material between two support points reduces the number of interfaces on the load path. Long stitching in triangular format can transfer flexion to fine ends and make mounting/tolerance worse.
- To compare two variants, keep material, mass or filament consumption, print conditions, support and load type equal. Test first real subassembly of the joint and then the whole set.

### Gaps

- The studies cited do not directly compare large panels with removable joints, external ribs or the Positive layout. There is no basis to promise percentage gain, nor to choose triangular, hexagonal or gyroid as a universal rule.

## Why does the heat and time matter for the fitting?

### Takeaway

PETG suffers fluency under sustained load. A piece that enters firm on the day of assembly may lose preload during use. Temperature and drawing need to be evaluated separately for the actual application.

### Cited Findings

- In the tensile fluency study, for voltage equal to 50% of the resistance of each orientation, the fluency strain in five hours was about 5% of initial elastic deformation, and the value approximately doubled in twenty hours. 70%, the value after five hours was 25% (X) or 7% (Y) of the initial elastic deformation. The values are related to the immediate deformation and not percentage deformation of the part. Temperature and humidity were not investigated as controlled variables. [ Viscoelastic Creep of 3D-Printed PETG, §4.3 and conclusions](https://pmc.ncbi.nlm.nih.gov/articles/PMC12349189/)
- Va.ková et al. performed monotonic and cyclic tensile and compression tests at various temperatures, with PETG printed horizontally, 100 % fill and ±45°. The model identifies thermal dependence in the module, flow and damage. This does not offer a safe temperature for the case tracks nor describes the retention of a real coupling. [Polymer, 284, 126295](https://doi.org/10.1016/j.polymer.2023.126295)

### Inferences

- Use a trajectory that mechanically captures the joint, with retention independent of the grip, and reserve the adjustment paper to friction. In a clip, some deflection during assembly may be useful. for continuous use, avoid depending on a tongue held flexed by the retention.
-  Measure the temperature in the joints near the exhaust. Compare the slack, residual displacement and key indentation at room temperature and after representative exposure, using test bodies and substitute mass instead of the actual plate or battery. Repeat assembly and disassembly with the final material and process.

### Gaps

- The actual temperature of the fitting, the load history, the manufacturer's PETG type, the printer extrusion configuration and a cycle test of the new set are missing. It is not possible to convert hours results into warranty for months or years.
