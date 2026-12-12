# Power button and battery-free operation

## Layout changes

- The battery, its four supports, and the front guides were removed. The battery occupied Y = −90 to −14 mm. The main body now starts at Y = −34 mm, with 29 mm of clearance to the board edge near Y = −2 mm.
- The auxiliary audio, SD, and USB board remains in a right-hand lobe at X ≥ +128 mm, which extends to Y = −88 mm and retains the cutouts on the power-input side.
- Leave the motherboard battery connector disconnected. Keep loose wiring away from the board.
- The Ø16 × 0.8 mm foot recesses are centered at (−149, −14), (−149, +92), (+149, +92), and (+149, −70).
- The left panel measures 125 mm (previously 209 mm), and the right measures 194 mm. The front panel screws are at Y = −8 on the left and Y = −18 on the right. The lid standoffs are at (−160, −21), (−160, +103), (+160, +103), and (+139, −62).

> [!WARNING]
> Without the battery, a power cut shuts the machine down immediately. A UPS can maintain power during an outage. Confirm that this unit boots and runs on the charger alone before printing.

## Lid-mounted power button

The button is centered at X = −36 mm, Y = +98 mm on the top of the lid. The photo places M.2 and RAM roughly between X = −105 and −10, and the hinge-side band near Y = +90 to +110. Adjust `lid.power_button` in [cotas.json](../cad/cotas.json).

| Feature | Size | Notes |
|---|---|---|
| Actuator hole | Ø7.0 mm | Check against the module or printed cap. |
| Module frame | 26 × 18 mm, 5 mm high, 2 mm walls | Internal cavity of 22 × 14 mm with a 0.6 mm recess in the lid. |
| Ribbon exit | 12 mm wide on the side facing the board (−Y) | Leaves space so the ribbon can turn without creasing against the edge. |

The button and its ribbon were unavailable in the photos. Print [the 44 × 34 × 8 mm switch sample](../modelos/amostra-botao.stl), fit the actual module, and adjust `hole_diameter`, `frame`, or `cavity` in [cotas.json](../cad/cotas.json).

The legacy model assumes the ribbon starts near X = +58, Y = +4, at the FP-CONN label in photo `oxidezap-3063102E`. The straight path over the RAM and heatsink is about 141 mm. The upward turn needs additional slack. If the loose ribbon measures under about 160 mm, moving the mount toward X = +58 (for example X = +40, Y = +98) brings the path closer to 100 mm. An extension would need to match the pitch and pin count. Avoid tension or a sharp fold.

The orange ribbon in the exploded view shows the proposed route. Check clearance from the heat pipe and other hot parts before assembly.

## Charger and recovery after power loss

See the [power and thermal guide](../../r15-case/docs/energia-e-termica.md) for power-adapter selection and thermal tests.

- With the battery removed, the adapter supplies all operating power. Use the confirmed original replacement part or a compatible 19 V adapter with verified connector and polarity.
- This Slim v2 design does not include a cable anchor. Secure the adapter lead to the table or shelf to relieve the load on the soldered jack.
- Check whether the BIOS offers a restore-after-power-loss setting. Automatic restart depends on the firmware.
- The round yellow part beside the blower appears to be the RTC/CMOS battery. It is absent from the model. Confirm the part and keep it connected, with approximately Ø20 × 3 mm of clearance near X = +113, Y = +75.

## Ventilation

The original chassis takes in air through its underside and exhausts through the power side at positive X. Slim v2 keeps the circular grille above the blower, 18 side exhaust slots, and a 6 mm height offset. The open space in front changes airflow, and the thermal effect remains unmeasured. Run the linked thermal test with a thermocouple on the wall near the blower.
