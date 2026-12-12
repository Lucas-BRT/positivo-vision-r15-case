# Geometry of joints and printed panels

## What tests show on panel geometry

### Takeaway

The best shape depends on loading and the type of failure. A geometry with less abrupt corners and better support between parts can improve a panel, but the articles do not allow assigning a percentage gain to the case.

### Cited Findings

- Ogaili and co-authors tested monolithic sandwich panels entirely in PETG eSUN, of 150 × 25 × 10 mm, with two skins of 1 mm, core of 8 mm and three specimens per configuration. In three-point bending, the pentagonal core reached 322 N e 23.2 MPa, ante 190 N e 13.7 MPa of the square. In traction, the hexagonal nucleus led. The six cores did not include triangles. The square panel broke abruptly in the test, and the authors associate this to the concentration in their wall encounters. [Ogaili et al., 2026, Materials and methods and Table 3](https://link.springer.com/article/10.1186/s44147-026-01164-7)
-  Tunay tested circular, hexagonal, square and triangular nuclei in monolithic sandwiches of **PLA** the topology changed the energy absorption, and the thermal aging reduced the performance of the evaluated configurations. [ Tunay, Thin-Walled Structures, 2024](https://doi.org/10.1016/j.tws.2023.111329)
- In triangular truss panels by printing FDM of polyamide with 20% by weight of short carbon fibre, the buckling load changed with cell width, thickness and size. The specimens showed local or global flambaging modes, mainly due to rib thickness. Compression load and reinforced polyamide are different from a case of PETG. [3D printing and testing of composite isogrid structures, 2020, Fig. 10 and conclusion](https://doi.org/10.1007/s00170-020-05770-4)

### Inferences

-  Instead of triangulating the silhouette of the panels, use triangles as a local reinforcement: ribs/ shallow gussets between the joint track and stretches that actually transfer effort to the feet or walls. A nervure that ends near a cutout can simply displace the fragile point. Seek continuity and rounded transitions.
- The gain in the PETG article is 69.3% in the bending voltage measured on that test body, without quantitative transfer to a thin sheet, divided into parts with slack. For v7, the defensible claim is that the load path changes, with confirmation by comparative trial.

### Gaps

- I found no study with PETG notebook case, thin walls, four removable panels and the supports of this unit. Nor are there in the articles a radius or a great height of gusset for this case.

## Joint load transfer and service access

### Takeaway

The coupling must unload efforts on wide support faces. Leave the removable retainer only the function of preventing the indentation. A wedge joint fixed in an article has different requirements from an open cabinet repeatedly.

### Cited Findings

- Shen, Zhang and Qin tested cob/cob joints with FFF wedge, with optimized versions ** ed PLA**. The article distinguishes preliminary data from materials and tests of the final joint. The final reached 5.16 ± 0.66 MPa in traction and 8.13 ± 0.37 MPa flexing, against 2.46 ± 1.00 MPa in traction for glued assembly used as control. It was a fixed joint. The investigation of durability stayed for future work. Preliminary values of filament traction in the section 2.2  are atypical and should not be reused as properties of PETG. [ Progress in Additive Manufacturing, 2026](https://doi.org/10.1007/s40964-026-01565-3)
-  From Santis, Montalti and Liverani used PET-G and PET-G/nylon in traction tests of swallow, T and wave tail sockets according to ISO-based specimens 527. The summary reports consistent plastic deformation in the female part of the mechanical sockets. In the wave variant adhesion was the main mechanism. It is a chapter of anals, with limited qualitative transference. [ Institutional registration of the University of Bologna and DOI, 2026](https://cris.unibo.it/handle/11585/1042530)
- In another assay with polymers FFF, including PETG, tensile strength of omega joints and swallow tail was sensitive to geometry, to the pair of materials and to the overlapping of tracks in the sample. The interfaces were manufactured in the same process, with comparison PETG–PETG, and the overlap intercalated layers, a condition different from a removable part. [Tensile Behavior of Joints of Strip Ends Made of Polymeric Materials, 2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC9699347/)

### Inferences

-  Treat the female lip as a critical element. In v6, nominal track of 1.88 mm in plate of 3 mm leaves about 1.12 mm above the bottom of the rail. At the base of 4 mm leaves about 2.12 mm. Increase local section instead of removing more material for deep fittings. See space under RAM, SSD, battery, plate and grid before choosing between internal or external reinforcement.
- A scaled overlap in thickness or a wide shear support helps to limit vertical movement and relative bending. The mismatch of the amendments in the plane does not produce this support alone. A mechanical shoulder resists shearing. A removable pin, releaseable rebound or geometrically retained lock can prevent recoil. It does not depend on a thin tooth flexed permanently or excessive interference.
-  Insert the connectors so that there is an assembly and removal path available after fitting the other panels. Brakes that only enter under the plate or battery invalidate maintenance. Leave the routine service by the port, without dismounting the base amendments.

### Gaps

- No source establishes load capacity, life in cycles or thermal range reachable by this machine, filamentation and case. It is also necessary to check the retention after heating and cooling and after mounting and dismounting a few times.

## How to split the case for a 220 mm print bed

### Takeaway

Four pieces remain practical, but two undiscounted T amendments avoid gathering the four corners and their slacks at the same point. The gain depends on supporting the T and preserving the paths of strength and fitting, and needs comparison with the previous version.

### Cited Findings

- The search of PETG  Monolithic distinguishes bending, traction and different failure modes. It shows that change in topology can displace the location of stresses, but does not compare four quadrants' amendments with non-contrast amendments. [Ogaili et al., 2026, Results](https://link.springer.com/article/10.1186/s44147-026-01164-7)
-  Structures composed with discrete parts can redistribute load by combined interlocking, but tests of architectural ceramic panels depend on frame confinement, geometry and support conditions. Do not use your percentages to predict DIY reuse of PETG. [ Mirkhalaf, Zhou and Barthelat, PNAS, 2018](https://barthelat-lab.mcgill.ca/files/papers/PNAS2018.pdf)

### Inferences

- Test a main transverse amendment and change the position of the longitudinal amendment in the front and back, for example negative X in the front and positive X in the rear. With X ±26 mm on a basis of 352 mm, the largest dimension X of surrounding rectangle is close to 202 mm before possible local reinforcements. Position the rear seam of the cover in the corridor between window and ventilation, keeping doorbar, grating, feet, supports and full cable corridor. See the current dimensions before adopting this suggestion as CAD.
-  If you use a step amendment on the surface or in a plant, smooth the direction changes. The T-joint can still concentrate load, increase the risk of threading in the fitting and open air escape path. Protect each end with broad support and a continuous stretch and do not claim reinforcement just by changing the silhouette. A diagonal that goes from one corner to another of a 352 × 228 mm rectangle produces parts that still occupy this surrounding rectangle. Splitting into narrow tips makes it difficult to maintain grip area of the first layer.
-  Validate in the CAD and in the slicer the envelope of each STL, table-facing reliefs, clearances and interferences when inserting the joint. In the physical test, compare v6 and v7 with even PETG, same orientation and same load. In test bodies, apply a repeatable bending on two supports, observe deflection and slip, and check the failure mode. At the empty base, replace the components by inert masses in the real positions, compare with four feet supported and with an unloaded corner, and check the retention after repeating the opening and use at the measured temperature.

### Gaps

- An experimental comparison v6 × v7 is missing. The final rigidity can be limited by slacks, interaction with removable rules, rigidity of the cap/base set and printing orientation. The SATA bay still under investigation does not define design area at this stage.
