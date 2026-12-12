# Seam shape and mechanical keys

## What has been measured for screwless joints?

### Takeaway

A dry joint needs a load-bearing geometric feature and a means of retaining its assembly direction. Tests show that key geometry and support around the female groove matter. They provide no direct strength ranking for diagonal, chevron, or straight seams in this enclosure.

### Cited Findings

- alphaXiv discovery surfaced Sun et al.’s ACM SCF paper on dovetail stiffness. The authors printed **5 mm ABS-like SLA resin** specimens with a 0.1 mm gap, tested three copies per design, and measured displacement between 30 and 60 N. One optimized single dovetail improved from **228.4 ± 53.2 to 406.0 ± 15.1 N/mm** relative to its randomly chosen initial shape. One complex version improved from **518.1 ± 29.2 to 1036.3 ± 61.6 N/mm**. These are stiffness measurements for the tested resin geometries, separate from ultimate strength. [Sun et al., §4.4 and Table 1, PDF read through alphaXiv](https://www.alphaxiv.org/abs/2310.19798?utm_source=alphaxiv-mcp&utm_medium=mcp)
- Reynolds et al. tested dry, separately printed PLA joints with C, dovetail, and T geometries. Their best C configuration achieved **7 MPa**, compared with **44.4 MPa** for their continuous PLA benchmark. The weakest dovetail configuration reached **2.2 MPa**. The study changed dimensions within each family, so its results illustrate geometry sensitivity in its own specimens. [Reynolds et al., Results in Engineering](https://www.sciencedirect.com/science/article/pii/S2590123026044488)
- De Santis et al. compared PET-G and PET-G/nylon FFF interlocks using ISO 527-based tensile specimens. The authors observed permanent deformation in the female member of the mechanical interlocks. Adhesion was the main joining mechanism in their wave specimens. [De Santis et al., conference paper](https://link.springer.com/chapter/10.1007/978-3-032-14953-4_6)
- Azcaray et al. measured approximately **41.68 ± 1.56 MPa** in load-aligned FFF PETG tension and **12.26 ± 0.14 MPa** in the orientation that transferred the load mainly across layer bonds. Their compression results were approximately **69.4 and 62.6 MPa**, respectively. The values describe their specimens. [Azcaray et al., Applied Sciences, Tables 2 and 3](https://www.mdpi.com/2076-3417/16/19/9401)

### Inferences

- Give the female groove thick shoulders and transition radii. Design the key and panel shoulders to carry load in bearing. In the insertion direction, a positive stop and an accessible detent are preferable to depending solely on interference.
- Print the key and groove test coupon in the same orientations as their actual parts. Inspect female lip opening, layer splitting, and permanent deformation after pullout and bending tests.

### Gaps

- alphaXiv did not surface a controlled dry comparison of straight, diagonal, and V-shaped FFF PETG enclosure seams. Sun et al. provide an interlock stiffness result in another material. De Santis et al. provide PET-G observations on another geometry and specimen scale. Neither supplies an allowable for this case or a printer-independent clearance.

## Which seam path is practical for this enclosure?

### Takeaway

A shallow, rounded chevron with separately inserted local keys is a testable option for this build-bed limit. The diagonal and chevron profiles give the interface different bearing directions, with the keys still providing mechanical capture.

### Cited Findings

- Spaggiari and Favali studied polymer lap joints with deliberately designed interlocking geometry combined with adhesives. Their ABS parts and adhesive are part of the load path. A related printed scarf study tested 5 mm PETG, ABS, and PLA specimens bonded with epoxy or polyurethane at three scarf angles. Longer overlap redistributed adhesive loading, with taper and adherend failure remaining important. The reported gains describe bonded specimens. [Spaggiari and Favali, polymeric adhesive and interlocking joints](https://iris.unimore.it/handle/11380/1267790) · [Scarf adhesive bonding study, §§2–3](https://www.mdpi.com/2504-4494/9/4/115)
- Shen et al. experimentally validated a self-locking wedged mortise-and-tenon through tensile and three-point bending tests without adhesive or metal fasteners. The tested joint itself was PLA. The study focused on fixed assembly. [Shen et al., Progress in Additive Manufacturing, §§2.2–2.3](https://link.springer.com/article/10.1007/s40964-026-01565-3)

### Inferences

- A plan-view diagonal across the 127 mm depth can locate the halves and redirect bearing pressure when the faces remain engaged. It still permits separation normal to the face and translation along the face unless other features restrain it. A V has two bearing directions under compression. Avoid a pointed apex and use local keys with compatible and accessible insertion paths. Continuous dovetails following both legs would require different slide directions, which can prevent assembly.
- A steep 45° seam shifts by 127 mm across 127 mm of depth. If centered in a 314 mm shell, both axis-aligned footprints are about 220.5 mm long before print margins. This already exceeds a nominal 220 mm bed. For the existing baseline seam at X = +54 mm and shell edges at X = ±157 mm, the left half is about 211 mm at the seam. Holding a new path to X ≤ +55 mm leaves a nominal left span ≤212 mm before local overlap features. Verify actual STL dimensions, access and adjacent hardware keepouts for the chosen geometry.
- Evaluate a straight control, a shallow diagonal, and a shallow rounded chevron with the same keys, print orientation, perimeter schedule, and PETG spool. Record insertion and withdrawal force, seam movement under flex and twist, and retention after warm dwell and repeated service. If the shell breaks before the joint opens, record the actual failure point as well as peak load.

### Gaps

- No observed evidence establishes improved strength for a shallow chevron in this case. Plate stiffness, female groove distortion, fit variability, enclosure torsion, and temperature require physical comparison.
