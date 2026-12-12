# Printing of v7 in 220 × 220 × 220 mm

The v7 divides the base and the cover into four sections each. **The amendments between quadrants mount by sliding fitting**, without the plates and the 40 metal fixations of the v5. The door, the main cover and the side rules retain their removable and independent anchorages. The cuts of the lid pass outside the door and the cooler grid. The front and rear cuts have different X and end in the longitudinal division, forming two T encounters. Small diagonal stretches remove the transitions from the rails themselves.

## How the joint works

![Key and rails at the bottom of the amendment](../previas/junta-deslizante.png)

Each key has two trapezoidal ribs of ** swallowtail**, one on each side of the seam. The widest mouth allows you to fit the ribs with the insulated pieces. When sliding to the end, the flanks of the rail capture the heads and resist the lateral separation and the opening between the quadrants. The stop limits the advance. The friction between key and rail retains the key in the direction of removal. Use the adjustment and test variants if it stays in place before the final assembly. The key can be changed separately if worn out.

There's ** eight keys on the base and eight on the lid**In v7, they have tapered body on the handle and extended foot in the transition from the rib to the body. The caps joints have triangular reinforcements on the flanks and a snap on the rail. The nominal thickness of material directly above the narrow stretch has gone from 1.12 for about 1.97 mm, in the regions under the rise. The floor won **1.5 mm from the outside**, adding 4 mm in the ribbon cable region, to receive the tracks with material above them. The rails have nominal depth of 1.88 mm. Keys project about 2 mm of the floor or lower side of the lid. The nominal position of the components and doors follows v5.

## Print list

| File | Quantity |
|---|---:|
| `base-esquerda-frente.stl`, `base-esquerda-tras.stl`, `base-direita-frente.stl`, `base-direita-tras.stl` | One of each |
| `tampa-esquerda-frente.stl`, `tampa-esquerda-tras.stl`, `tampa-direita-frente.stl`, `tampa-direita-tras.stl` | One of each |
| `chave-firme.stl`, `chave-nominal.stl`, `chave-livre.stl` | One of each for testing. Then 16 set keys chosen |
| `lateral-hdmi.stl`, `lateral-energia.stl`, `portinhola.stl` | One of each |
| `amostra-junta-esquerda.stl`, `amostra-junta-direita.stl` | One of each to test the fitting |
| `amostra-inserto.stl` | One to test the inserts of removable anchorages |

The key measures **19.4 × 24 × 3.65 mm**- The breaks. CAD on each flank of the rib are **0.12 mm (firm), 0.24 mm (nominal) and 0.36 mm (free)** in X track site. They serve as starting point and depend on the first layer and calibration. The nominal opening between quadrants is **0.25 mm**. [ Prusa, clearances and orientation for FDM](https://help.prusa3d.com/article/modeling-with-3d-printing-in-mind_164135)

`base.stl` and `tampa.stl` files are monolithic options for larger tables. The largest width between the case sections is approximately 204.5 mm. The 209 mm ruler leaves 5.5 mm at each end if it is centered on a 220 mm table. Confirm printer and slicer margins.

## Assembly and maintenance

1. Print the two specimens and the three keys with the same PETG, profile and orientation of the final work. Support the wide face of the keys on the table. Check the slicer if the rail roof needs support or can be printed as a bridge. Wipe rebars at the entrance before testing.
2. Add the two pieces on a flat surface. Align the two rails, insert the key through the wide input and slide towards the narrow stretch to the stop. Choose a key that slides with finger pressure and do not come back alone when you tilt and handle the sample. If all enter loose or lock, adjust `key_clearances` to [dimensions.json](../cad/cotas.json).
3. Mount the base and cover separately, always by the face where the rails are exposed. At the base, place the rails up temporarily and then turn the assembly to the service position. On the cover, turn the piece with the outer face down and slide the keys before closing the case. The hole at the end of the key gives grip to pull it back to the entrance.
4. Check if the four adhesive feet keep the base supported without the keys touching the table. With a foot of 5 mm, the bass of 0.8 mm leaves approximately 4.2 mm below the floor before compression. Inspect the fitting after several mounting cycles and after an accompanying thermal test. Do not load the first mounting by the cover or sides.
5. To review RAM or SSD, open only the hatch. To remove the electronics, release the cover and the door rules on your own fixing points. To change a quadrant, work with the empty case and remove the keys from the snippets that hold it.

The keys still need physical strength and restraint testing, especially with the case heated. The position of the battery and plate supports, the height of the doors and access to the SSD screw remain temporary. Check [dimensional report](../../reports/Medidas%20do%20Vision%20R15.md) and [list of materials](lista-de-materiais.md).

[Assembled](../modelos/montada.glb) · [Exploded](../modelos/manutencao.glb) · [ Detail of the joint](../modelos/junta-deslizante.glb)


## Compare v7 with v6

Use the same roller, configuration, orientation and temperature on both impressions. Test the assembly and removal of the key separately from bending. For bending, support the base on the four feet and distribute an inert weight equivalent to that of electronics. Measure the deflection in the center and opening of the amendments, and repeat at the expected temperature of service. For twisting, simulate uneven support with a stable shoe under one foot and keep the electronics out of the case during comparison. Check the cracks, residual deformation and indentation of the keys after cycles of use. O CAD it checks geometry, and these tests allow us to compare stiffness and retention. [Research and limits of studies](../../reports/Geometria%20estrutural%20em%20PETG.md)
