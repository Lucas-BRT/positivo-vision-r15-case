# Battery-free case, Slim v3

Slim v3 updates the [earlier Slim design](../r15-case-slim/README.md) using the [photo-derived motherboard layout](../placa/README.md). The dimensions need physical verification.

| Feature | Slim v2 | Slim v3 |
|---|---|---|
| Electronics | Approximate volumes from `referencia-v2` | Separate PCB, ribbons, ports, internal connectors, memory, heatsink, and blower from `placa/cad/componentes.json` |
| Cooling | Blower at X = 106, CPU at X = 34 | Photo 131887A2 places the heatsink next to RAM (X ≈ −10 to +24) and the blower at X = 88 |
| Port cutouts | Estimated centers | Centers from the photo model. HDMI at 70.5, USB-A at 49.3 and 28.8, and USB-C at 11.3 mm in Y |
| Access opening | X = −122 to +10 | X = −133 to −9, covering Wi-Fi, M.2, and RAM |
| Motherboard standoffs | Four | Seven, based on visible holes and heatsink screws, with low confidence |
| Power button | Lid opening at X = −36 and Y = +98 with an approximately 141 mm ribbon path | Opening above the button board at X = −141 and Y = +92, using the original POWER-FPC ribbon |

| Variant | Geometry |
|---|---|
| [A — Standard](a-padrao/) | 6 mm height offset and Ø60 mm blower grille |
| [B — Low profile](b-baixa/) | 2 mm height offset (24 mm wall). Confirm clearance above the blower housing, which is modeled up to Z = 17.4 mm. |
| [C — Ventilated](c-ventilada/) | Ø72 mm grille and three slots above the heatsink |

Each variant contains Forma sources in `cad/`, STL and GLB models in `modelos/`, and previews in `previas/`. From the repository root, run `just preview r15-case-slim-v3/a-padrao`.

## Build

```sh
FORMA=/path/to/forma ./gerar-modelos.sh
FORMA=/path/to/forma QUICK=1 ./gerar-modelos.sh b-baixa
```

Run the commands from this design folder. The second command builds one variant without GIFs. See the [shared dimensions](cad/cotas.json) and [variant overrides](cad/variantes.json).

## Check before printing

1. The blower center is estimated at X = 254 mm in board coordinates, within about ±10 mm. Confirm its distance from the port edge to validate the grille and the three blower standoffs.
2. Confirm the motherboard mounting holes against the real board. The underside was unavailable in the photos.
3. The model assumes the switch is centered on the small board near the hinge (X = −168 to −123, Y = +86 to +97). Check the geometry with `amostra-botao.stl` and adjust `lid.power_button` in `cotas.json`.
4. The blower ends near X = 130 and the right wall is at X = 176, leaving about 45 mm to the outlets. Check thermal performance with the lid in place, particularly on B.
5. See the [Slim v2 notes on the power button and battery-free operation](../r15-case-slim/docs/sem-bateria.md).
