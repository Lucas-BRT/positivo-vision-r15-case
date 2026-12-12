# Vision R15 components and maintenance

## Identification and maintenance of SSD and RAM

### Takeaway
The loose SSD of the photos is a FORESEE whose 2280 format has strong evidence and can continue as an approximate reference. The installed bay and the distal point of the SSD 2280 need to guide the drawing of the hatch, as the current platter approaches the screw.

### Cited Findings
- In extended clippings of local photos EB80E892 and 7A6EB064, read FORESEE in SSD  loose and the model is compatible with XP2000F512G. The P/N begins with FSB0C512G and the suffix is not readable with the same security. XP2000 of 512 GB FSB0C512G-B7C0700 as M.2 2280. The announcement by the alphanumeric model also confirms the format. [Longsys, XP2000](https://www.longsys.com/products/solid-state-drive/commercial-pcle-ssd/xp2000-pcie-ssd.html) [ Specific announcement XP2000F512G](https://www.mercadolivre.com.br/ssd-foresee-xp2000f512g-512gb-m2-2280-nvme-pcie-40/up/MLBU5834490798)
- The file of the R58512AI-15  confirms 1 M slot.2  busy factory. Positive reports two slots DDR4 in Vision R15, compatible with the two parts installed in the photo. [ Positive Card attached to the platform, 66 page](https://www.marmeleiro.pr.gov.br/arquivos/licitacoes/071024_1728310004-5%20-%20Sess%C3%A3o%20P%C3%BAblica%20-%20Parte%2002.pdf#page=66) [R15 Positivo Vision Page](https://loja.meupositivo.com.br/vision-r15)
- The photo EB80E892 shows the slot of SSD  discovered, near the RAM, with intermediate anchorage marked “42” and a distal one. In pixels, approximately connector (346.458), anchoring “42” (473.458), distal anchorage (582.458). The two points are fixation positions along the same bay. Locally I do not reproduce the images or serial number.

### Inferences
- Assuming the same datum of v2, approximately (340.720) in the picture, and 2.9 px/mm, transform into X=(y-720)/2.9 and Y=(x-340)/2.9 takes the distal screw to X.−90/Y.+83 mm. It is perspective sensitive estimate.
- The 132 × 88 mm v3 window, center (−56,+38), ends in Y=+82. Its rear crossover occupies approximately Y=76.5 to 83.5. It can precisely prevent the vertical key of the SSD screw. Extend the window or interrupt/relocate the crossover on the X axis of the SSD. Save space to tilt and pull out the M.2. The top part of the SO-DIMMs also needs clearance for fingers and tilt.
- SSD of 80 mm is a plausible visual calibrator. Its plane is above the plate in the photo, so it does not provide the heights nor ensures the accuracy of a drilling gauge.

### Gaps
- The exact position of the distal screw, the insertion height, the output radius of the SSD and the opening points of the RAM locks require checking the physical part. I did not identify the thread or length of this screw in a public manual.

## Battery, button and power supply

### Takeaway
The R58512AI-15 configuration documents an internal battery of 55 Wh, three cells, and an independent switch. The drive photos already give four mounting points visible and expose substantial divergence in v3.

### Cited Findings
- R58512AI-15 public record describes integrated battery Li-polymer, three cells, 55 Wh, 4825 mAh, keyboard with independent power and external source of 65 W, 19 V / 3.42 A. The card is from that commercial configuration, does not prove physical battery code. [ Positive Card, 66 page](https://www.marmeleiro.pr.gov.br/arquivos/licitacoes/071024_1728310004-5%20-%20Sess%C3%A3o%20P%C3%BAblica%20-%20Parte%2002.pdf#page=66)
- The top official view of N15EPE  identifies the separate button. There is also listing of a Power Board card used for “Positivo Vision R15” weak commercial evidence that the module is replaceable. The listing does not establish the part number or the unit variant geometry. [ Official manual, top view](https://static.meupositivo.com.br/manuais/MATRIZ_manualusuario_NTB_Positivo_N15EPE_AMD-VisionR15_v4.pdf#page=4) [OLX Listing](https://www.olx.com.br/anuncios/power-board)
- The four heads/fixing points in the black ears appear in the photo EB80E892 in approximately (73.414), (318.473), (317.889) and (73.1028) pixels on the two long edges of the pack. The insulating/channel region of the cable also appears.

### Inferences
-  With the same approximate transformation used for the SSD, the four ears result in X/Y−106,−92), (−85,−8), (+58,−8), (+106,−92). v3 provides for (−121,−8), (+102,−8), (−128,−94), (+111,−94), longitudinal differences of about 36 and 44 mm on the two side of the plate, 22 mm on the other front and 5 mm on the last. Update or mark the v3 coordinates wrong before any printing. The schematic volume of the battery (292 × 77 mm) is compatible with the visual scale, distancing the ears.
- To preserve the original button, the generic hole Ø12.3 is only an alternative to the panel button. Prefer support/actuator scaled by the original board and stroke. Connection and boot without screen/keyboard are physical tests.

### Gaps
- No spare part number, thread, length, height of ears or reliable mechanical battery design. Photograph the module and check the four ears in the disassembled housing, with reference in the same plane.
- No pinning confirmation, physical support and button stroke. Check the original part and preserve the module holes. There is still no back clearance of the DC plug housing and diameter.

## Cooler, auxiliary board, antennas and audio

### Takeaway
The original set is a unique blower with lateral radiator, visually confirmed in the photos. There are module documentation and antennas of a close relative N15EPE-R, but N15EPE variants can exchange radio, cable and encapsulation.

### Cited Findings
- EB80E892 and 7A6EB064 show the centrifugal fan, the sink/heat pipe and the pile of fins on the side next to the entrance DC. F4521EFB shows the original grid. The white tag on the thermal seems to start by N15EPE, but the resolution is not enough to enter the part number. The manual guides to keep the air intakes and exits free. [Manual N15EPE, ventilation](https://static.meupositivo.com.br/manuais/MATRIZ_manualusuario_NTB_Positivo_N15EPE_AMD-VisionR15_v4.pdf#page=11)
-  Positive identifies the ports in the line and the speakers in the upper region of the original housing. Photos show the separate side plate on the SD/ sideUSB-A/audio. A consumer cites the service designation “PL IO USB N15EPE” independent indication, with no code or dimensions of the set. [ Positive R15 Vision Page](https://loja.meupositivo.com.br/vision-r15) [N15EPE Manual, views](https://static.meupositivo.com.br/manuais/MATRIZ_manualusuario_NTB_Positivo_N15EPE_AMD-VisionR15_v4.pdf#page=4) [ Assistance report](https://www.reclameaqui.com.br/positivo-informatica/notebook-positivo-vision-r15-com-ruido-eletrico-no-audio-desde-a-compra-e-problema-nao-resolvido-pela-assistencia_xvddb7CEIEbg3wu-/)
- The fiche R58512AI-15  display approval 06962-23-11470, associated with FN-Link 6221M-PUC, module 30 × 22 × 2.2  Typical mm. Design of antennas N15EPE-R for QL15R5BM  uses two antennas FPC, one 2.4 Glypsium and other 5 GHz/BT. is a related project, does not prove the configuration of the user unit. [ Positive Data Sheet](https://www.marmeleiro.pr.gov.br/arquivos/licitacoes/071024_1728310004-5%20-%20Sess%C3%A3o%20P%C3%BAblica%20-%20Parte%2002.pdf#page=66) [Datasheet FN-Link](https://rprorwxhqkkmlo5p-static.micyjz.com/Fn-Link_6221M-PUC_datasheet_V2.0_20250402-aidllBplKimloSRlljijrpmiq.pdf#page=5) [ Technical annex of N15EPE-R antennas](https://device.report/m/fac166d9c2f35ed3c57bc9fc236fea49a33ad1f35960cd043fb77023653a79c9)

### Inferences
- The duct must align/sell the output of the radiator against the side panel. R15 original indicates admission by the base and lateral exhaustion. The v3 chassis uses admission to the lid, on the visible side of the rotor, which needs flow test under load if the blower also vacuums from the opposite face. [Original unit comparison](https://pickscribe.com/pt/v/sCzuigp9zVk)
- For the auxiliary board, model hard support on the next part of the plugs, preserving layout/reach of the ribbon cable. For antennas, reuse the FPC elements, cabling and spacing of the original area where possible. Without confirmation of the physical radio, keep the adjustable guides. For speakers, measure the housing and reuse original flexible supports to guide to the outputs.

### Gaps
- The references researched do not give useful diameter of admission, XY/Z of the three points of the blower, profile and thickness of the original duct or firm reference of the spare fan.
- The photos do not reveal exact label of the auxiliary plate, height/recuos, useful length of the coaxials, size of the speakers, supports or course of the cables.
