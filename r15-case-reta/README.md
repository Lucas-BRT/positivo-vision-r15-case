# Battery-free rectangular case

The rectangular design follows the [Slim v3](../r15-case-slim-v3/README.md). It fits the motherboard, blower, heatsink, and small power-button board from the December 12 photos. Omitting the auxiliary USB, card, and audio board allows the enclosure to have a straight rectangular edge.

- The standard shell measures **314 × 127 × 24.5 mm**. The diagonal seam in each shell layer runs from X = +56 mm at the front to X = +40 mm at the rear, about 7.2° from the front-to-rear axis. Three removable dovetail keys follow that axis in each layer. The larger half is approximately 213 mm wide and leaves little margin on a 220 mm print bed.
- Two printed quarter-turn keys replace the access hatch's M3 screws. Insert each key with its grip parallel to the front edge, then turn it 90° so the crossbar catches the underside of the lid pad. Turn it back to remove it. The perimeter lid, port panels, and board mounts retain their hardware.
- In the top view with the hinge edge at the rear, HDMI and USB are on the left. Twelve new front air intakes supplement the top blower grille. Twelve outlets on the right align with the blower fins.
- The power-button board sits at the rear-left on standoffs in the base. Two guides leave a straight, 16 mm-wide channel for the original ribbon. The recessed button opening in the lid is 18 × 12 mm with a 7 mm actuator hole.
- At the rear near the port side, thread a removable strap up to 6 mm wide through the two linked slots and secure the power lead in the external saddle. Leave slack between the saddle and the plug to avoid pulling on the connector.

| Variant | Shell height | Overall height | Nominal clearance above rotor | Top grille |
|---|---:|---:|---:|---|
| [A — Standard](a-padrao/) | 24.5 mm | 28.0 mm | 1.8 mm | Ø60 mm |
| [B — Low profile](b-baixa/) | 24.0 mm | 27.5 mm | 1.3 mm | Ø60 mm |
| [C — Ventilated](c-ventilada/) | 25.5 mm | 29.0 mm | 2.8 mm | Ø72 mm and three slots over the heatsink |

Run these commands from the repository root.

```sh
FORMA=/path/to/forma ./r15-case-reta/gerar-modelos.sh
FORMA=/path/to/forma QUICK=1 ./r15-case-reta/gerar-modelos.sh a-padrao
just preview
```

The second command builds only A and skips animated GIFs. See [base dimensions](cad/cotas.json) and [variant overrides](cad/variantes.json). The `height_offset` field is relative to the 22 mm reference wall height.

## Check before printing

1. The blower position comes from a perspective photo and is uncertain by about ±10 mm in plan. Confirm the position, height, and exhaust alignment against the actual assembly.
2. The motherboard mounting holes are hard to see in the photos, and its underside was unavailable. Check the standoffs against the board.
3. The switch center and travel are estimates. Print [the button fit sample](a-padrao/modelos/amostra-botao.stl) first and confirm the ribbon aligns between the boards without pulling or kinking.
4. Check the cable diameter and confirm there is enough slack between the plug and the strap.
5. Check physical clearance and run a thermal test with the lid closed, especially on the low-profile variant.
6. Try the dovetail fit samples before printing large panels. Print two [hatch keys](a-padrao/modelos/trava-portinhola.stl) flat on their sides. Check that they insert, rotate, and stay indexed under handling and at operating temperature. See the [PETG joint research](../reports/Screwless%20PETG%20case%20joints.md) for the proposed structural comparison.
