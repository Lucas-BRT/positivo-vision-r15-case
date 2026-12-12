# Vision R15 (N15EPE) motherboard model

This preliminary model uses photographs to estimate the board dimensions and component positions.

![Motherboard from above](previas/placa-topo.png)

- [GLB model](modelos/placa.glb) and [component data](cad/componentes.json). Run `python3 cad/gerar.py` to generate the Forma source.
- The board measures 229 × 83 mm with the component side up. X starts at the port edge, Y at the hinge edge, and Z points up.
- Board markings are `N15EPE-POWER-FPC-V1` and `CYD-2P026198`. The ribbon is marked `N15EPE-AB528_USB_BOARD_FPC_V1.0`. The controller is the ITE IT8987E, and the YINGFAN 3E6 blower is marked 5 V, 0.5 A.

## Measurement method

- The [reference photo](fotos/oxidezap-EB80E892.jpg) shows an 80 mm M.2 2280 SSD beside the board. Other photos in `fotos/` help identify parts.
- The cropped image was scaled to 8.28 px/mm. The M.2 2280 and 2242 mounting points measured 36.6 mm apart, compared with the standard 38 mm. HDMI and USB spacing matched the manual within ±1 mm.
- The 69.6 mm RAM modules measured 67.6 mm in the image, suggesting about 3% scale error.
- The `confidence` field in `componentes.json` distinguishes photo measurements, estimates, and standard dimensions. Port, M.2, and RAM positions in XY have the best evidence. Most Z dimensions are estimates.

## Measurements still needed

- Board outline, including corners, notches, mounting-hole positions, and thickness (currently assumed to be 1.0 mm).
- Actual port heights, CPU location, and the heat pipe's route and height. The model approximates the heat pipe with two bars.
- Functions and pinouts of the small FPC connectors, including `fpc_a` through `fpc_d`.
- Clearance under the board, which was unavailable in the photos.

An overhead photo with a ruler in the board plane and edge-on photos would help refine the model. Caliper measurements can confirm the dimensions directly.
