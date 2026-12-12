# Scale and geometry from photographs

## Does the used scale SSD have a known size?

### Takeaway

Yes. The expanded label on the photo is FORESEE XP2000F512G, and the technical file links this exact model to the format of 80 × 22 mm. The remaining doubt is the transfer of this scale to other parts at different heights.

### Cited Findings

- In the photo [EB80E892](/home/lucasbrt/Downloads/oxidezap-EB80E892.jpg), enlarge the x= region231, y=284, width=90, height=245 in the original image of 720 × 1600 and rotate 90In the anti-clockwise direction. The label identifies FORESEE and XP2000F512GIt was not necessary to use serial number.
- The product fiche explicitly associates XP2000F512G to the NVMe of 512 GB M.2 2280The mechanical table specifies 80.00 ± 0.15 mm in length, 22.00 ± 0.15 mm width and maximum height of 2.23 mm. [Model data sheet](https://www.positivoempresas.com.br/wp-content/uploads/2025/10/FSB0C256G-512G.pdf#page=5) · [ Mechanical table](https://www.positivoempresas.com.br/wp-content/uploads/2025/10/FSB0C256G-512G.pdf#page=10) · [Family XP2000 in manufacturer](https://www.longsys.com/products/solid-state-drive/commercial-pcle-ssd/xp2000-pcie-ssd.html)

### Inferences

- Replicable transformation into pixels: `ffmpeg -i oxidezap-EB80E892.jpg -vf 'crop=660:1040:5:204,transpose=2,scale=1560:-1' -frames:v 1 mapa.png`. On the map the battery is below and the blower on the right, as in the convention of CADThe extremes of SSD in the long direction are x125 e x≈482, approximately 357 px by 80 mm = 4.46 px/mm on the map, or 2.98 px/mm in the original photo. The short axis has about 96 px by 22 mm = 4.36 px/mm. 2.3% between axes is reason enough to round readings and keep the perspective in mind.
- In the second view [7A6EB064](/home/lucasbrt/Downloads/oxidezap-7A6EB064.jpg), reverse orientation, the extremes of the same SSD are approximately x=956 to 1179, difference ~223 px or 2.79 px/mm local. It confirms the order of the components, but the different slope and distance advise against combining crude coordinates between the photos.

### Gaps

- The SSD rests on the battery. It calibrates its local plane, not the support plane, the top of the connectors or the height Z. Without a coplanar and perpendicular photo reference, it does not assign manufacturing tolerance or adjust submillimetric clippings.
- The raw outline of the chassis on the map measures approximately 1.520 × 970 px (~)341 × 218 mm by long scale). This is an approximate projection of the exposed part of the chassis, not the external measurement of the closed notebook or the ideal measurement of the case.

## What can you check on CAD with this scale?

### Takeaway

The distribution of connectors and ventilation is reasonable in XY. The port is at the edge of the apparent higher SSD fixation point and several v3 supports do not coincide with metallic points adjacent to the visible battery.

### Cited Findings

-  Values to compare and editable source: [dimensions.json](../../r15-case/cad/cotas.json), [ generator](../../r15-case/cad/gerar.py) and [ geometric reference v2](../../referencia-v2/r15-v2-interno.forma).
- The manufacturer's N15EPE manual identifies the left/right connections and the button position on the keyboard's face. The options and numbering are from Vision R15. The Z center conference and the space for each plug's body depends on the drive. [ Positive Manual, side views](https://static.meupositivo.com.br/manuais/MATRIZ_manualusuario_NTB_Positivo_N15EPE_AMD-VisionR15_v4.pdf#page=4)

### Inferences

- In the rotated map of 1560 × 990, I adopted approximate origin in the center x=780, y=495, using X=(x−780)/4.46 e Y=(495−y)/4.46. Screen readings are manual and rounded. The source photo↔CAD  was not registered with fiducials, and the plans differ.
- Four metal connectors on the negative X side have Ypx image centers around 172, 269, 360, 439. This is tantamount to +72, +51, +30 and +13 mm. Clippings HDMI / USB-A / USB-A / USB-C of v3 are in +72, +50, +28 and +10.5 mm. The order agreement supports the concept; differences in 0–3 mm still make it impossible to infer plug adjustment. For the energy side, the smaller connectors are partially occluded and I did not estimate dimensions with the same precision.
-  Rotor centre around (1241.335) px,+103,+36) mm, consistent with the intended entry on (+106,+35) mm. The visible circle of the blades measures approximately 190–195 px diameter (~)43 mm). this is the projection of visible blades, different from the size of the blower or the required input area.
- Probable Connector SSD  at the RAM (x≈379, y≈452 px) and rear ring aligned (x379, y≈124 px) project in X−90, with Y+10 and +83 mm. The middle ring is marked “42” (~+47 mm), compatible with multiple lengths on the same axis. The v3 nominal port ends in Y=+82 And there's a platter on this edge, if the rear ring is the one 2280, the key can hit on the edge or on the tray. Test scroll/widen the window locally or create specific vertical access by checking the speaker grid.
-  Examples of metallic centers adjacent to the battery in the photo: (402.520), (1027.523), (312.888), (1235.886) px. Transformation provides ?(−85,−6), (+55,−6), (−105,−88), (+102,−88) mm. V3  contains candidates (−121,−8), (+102,−8), (−128,−94), (+111,−94). Longitudinal differences of ~9 a 47 mm are large in relation to click uncertainties and show that provisional points should not be taken as a unit map. Metal centers can be battery or chassis attachments. The photo does not confirm function, thread or height; therefore do not replace the dots in the frame. CAD.

### Gaps

- The holes under the plate, the function of each metallic ring and the geometry of the ears are partially covered. The photo required to lock the design is perpendicular with one SSD of 80 mm in the plane of the tops of the supports, the mainboard, auxiliary plate and battery removed to expose the original chassis. A separate photo of the face of the plate outside the chassis, with the same coplanar reference, associates holes to the parts.
- The heights of the supports, the distance from the connectors' mouth to the bottom, the diameter and the step of the screws, the span between the radiator and the grid and the button retainers need lateral measurement. no projection from above provides these values. The lateral photo focused with a card or strip of known vertical size helps in approximate heights. for thread and pilot, test the original screw and measure with caliper.
