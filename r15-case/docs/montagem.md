# Assembly and validation

## Parts

| Part |  Function |
|---|---|
| `base.stl` |  Background with drilled supports, internal guides and four cover points |
| `tampa.stl` | Cap with alignment guides, air input, sound grids and button hole |
| `portinhola.stl` | Access superior to RAM and SSD, with two screws and lower to the finger |
| `lateral-hdmi.stl` | HDMI, two USB-A, USB-C and clipping for the original lock hardware |
| `lateral-energia.stl` | DC, USB-A, SD, audio and 18 exhaust slots |
| `amostra-inserto.stl` | Test column for nominal insert hole M3 |

The two sides come out. Installation of the plates is done with them removed. Kensington lock only has structural function if the original hardware can be reused and properly supported.

## Hardware

See [list of materials](lista-de-materiais.md) for purchase quantities and pending measures. [power guide](energia-e-termica.md) covers the source and the thermal test.

| Point |  Starting lock | Check |
|---|---|---|
| Main cap | 4 M3 × 0.5 with low head and 4 thermal inserts M3 |  Useful length after the bass, head and depth of the blind holes |
|  Lateral | 2 M3 per side and 4 inserts M3 in total | The screw passes through the 3 mm of the ruler, crosses the clearance and enters the insert without reaching the connectors |
| Access hatch | 2 M3 with low head 2 inserts M3 short | The useful thickness of the platter is small. Check the depth before ordering the length |
|  Motherboard, auxiliary board, battery, cooler and SSD | Original position screws and fittings |  Identify thread, length, supports and metal chassis contacts before taking advantage |
|  Button | 12 mm nominal panel model with the nut of the button itself, if compatible | The hole is Ø12.3 mm. Check body, terminals and connection. The assembly of the original button requires measuring its support |

The initial hole of the inserts in the carcass is Ø4.0 mm. Adjust the quota to the actual insert and test on it PETG The configuration uses Ø1 pilots.5 mm on the support of the components as starting point. They need to be changed by the actual thread and depth. The length of each screw is determined with the parts in hand and with the tip out of the plate and battery space. Install the inserts in the empty housing. [ Insert manufacturer's guide](https://www.spirol.com/resources/white-papers/how-to-design-the-proper-hole-for-heat-ultrasonic-inserts/)

## Fit checks

1. Open the SVG template and print in real size, in A3 or divided into sheets. The reference bar must measure 100 mm. Compare the centers with the original housing. Register the height of the supports and the position of everything that is projected under the plate.
2.  Correct the centers and heights in JSON. The dots are [X, Y, top Z, external diameter] in mm. Negative X is the HDMI side, positive Y points to the old hinges and zero Z is the outer face of the background. Centers of the port clippings are inherited from the v2 reference form file. Adjust each clipping by the real plug.
3. Print the sides and insert sample first. Check horizontal and vertical alignment, connector indentation, cable head passage and access to the SD. Special test HDMI, USB-C and energy. The face of the ruler has Ø3.4 mm of passage to the screws.
4.  Dry mount with disconnected battery. Check that the plate and auxiliary board are based on the supports, whether it is possible to remove them, whether the tapes reach the connectors and whether the battery rests without pressure. Preserve the original insulators and grounding points. Test the supports from the actual bottom of the board.
5. Test open the locks of SO-DIMM, tilt the modules, access the SSD screw vertically and remove the SSD. The cover window measures nominally 132 × 88 mm. Adjust screw head and window edges if the modules touch the platter.
6.  Fix the speakers and antennas next to your guides with the fixture compatible with the original parts. The guides locate the parts, and the fastening measures depend on the disassembled assembly. Leave relief on the wires and check that the movement of the lid does not pull the cables. The model reserves the rear region for this.
7. Check the space between the blower and the lid and between the radiator and the output. Use the seal or the original duct if reused. The new seal depends on the measured span. Test the button with disconnected screen and keyboard, help identify the state by the original LEDs and evaluate recovery after power loss. Compare temperatures under load with and without cover. [ Vision N15EPE Manual R15](https://static.meupositivo.com.br/manuais/MATRIZ_manualusuario_NTB_Positivo_N15EPE_AMD-VisionR15_v4.pdf#page=4)

## Printing and maintenance

The first version is designed for PETG and heated table. Fatiate each piece separately and check the orientation of the lid and the need for support under the bottom. The cap assembly has locator tracks, and the door opens up after releasing two screws. Turn off and disconnect the battery before removing RAM or SSD.

## Feet and vertical clearance

Four basses of Ø16 × 0.8 mm receive feet of 14–15 mm diameter. With feet of 4–5 mm thick, about 3.2–4.2 mm are below the base without load. Centers are at X ±149 e Y ±92 mm. Clean the area before pasting and test the adhesive in PETG  used.

The v4 increases the base height of 22 for 28 mm and the external mounted height of 25 for 31 mm. The two sides grow above the cuttings of the doors. The inner supports and connector centers maintain the Z of v3. The new clearance separates the cap from the components and does not change the position of the radiator. To compare the cooling, record the ambient temperature and temperature under the same load. Also note if the new distance between the blower and the grid allows the hot air to return to the intake.
