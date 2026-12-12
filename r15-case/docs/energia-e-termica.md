# Server power and thermal testing

## Identify the notebook and charger

The owner identified the unit as a **Positivo Vision R15 AMD N15EPE**. The label includes `SC: 7.20.N15EPE.D0001`. The manual specifies a **19 V DC, 3.42 A, 65 W** adapter. The notebook configuration code and the original adapter part number are separate identifiers. [N15EPE Positive Manual, specifications](https://static.meupositivo.com.br/manuais/MATRIZ_manualusuario_NTB_Positivo_N15EPE_AMD-VisionR15_v3.pdf#page=5)

The **Vision R15 R716512AI-15** data sheet specifies a **Ryzen 7 5700U**, a **100–240 V AC input and 19 V DC, 3.42 A, 65 W output** adapter, and a **55 Wh** battery. Identify the unit from its SKU and use the Linux `lscpu` model field to confirm the processor. AMD lists a **105 °C** junction limit for the 5700U. Use the processor data for the actual unit. The junction limit is distinct from safe continuous operating temperatures for the battery or enclosure. [R716512AI-15 Positive Data Sheet](https://www.ourilandiadonorte.pa.leg.br/transparencia-legislativo/receitas-despesas/licitacoes/lic_2025/proc_005_ti/prostas_readequadas/douglas-roberto/ft-3002885-ntb-positivo-vision-r15-r716512ai-15-v2-5.pdf/%40%40download/file/FT%203002885%20-%20NTB%20POSITIVO%20VISION%20R15%20R716512AI-15%20v2%205.pdf#page=2) · [Ryzen 7 AMD Specifications 5700U](https://www.amd.com/en/support/downloads/drivers.html/processors/ryzen/ryzen-5000-series/amd-ryzen-7-5700u.html)

Item 1 in the manual’s side view and photos `oxidezap-F4521EFB.jpg` and `oxidezap-8AE0B43F.jpg` identify the round DC jack near the hinge and exhaust. The manual’s **3.5 mm** dimension refers to item 4, the audio port. The references omit the plug’s outer and inner diameters, insertion length, and polarity. Confirm the replacement from the original adapter’s part number or notebook SKU. [N15EPE Positive Manual, left side view](https://static.meupositivo.com.br/manuais/MATRIZ_manualusuario_NTB_Positivo_N15EPE_AMD-VisionR15_v4.pdf#page=4)

## Adapter options

- **First test.** Use an original replacement or a known-good adapter with a part number confirmed for the notebook SKU. Use the factory DC input. The manual lists USB-C as a USB 3.2 port and identifies the DC input separately. [N15EPE Positive Manual](https://static.meupositivo.com.br/manuais/MATRIZ_manualusuario_NTB_Positivo_N15EPE_AMD-VisionR15_v3.pdf#page=5)
- **Higher-capacity option.** Consider a regulated **19 V, 4.74 A, 90 W** supply only after verifying voltage and tolerance, polarity, plug dimensions, insertion length, and any identification pin. The higher current rating is available capacity. The notebook and connector retain their original limits. Check the protections, thermal derating curve, and the required mains cable and grounding.
- **Data sheet example.** The Mean Well GST90A19-P1M is rated 19 V and 4.74 A, with a center-positive plug measuring Ø5.5 mm outside, Ø2.5 mm inside, and 11 mm long. Compatibility with this unit remains unverified. Verify the connector and polarity before testing. [ Technical details Mean Well GST90A](https://www.meanwell.com/Upload/PDF/GST90A/GST90A-SPEC.PDF)

## Investigate shutdown before operating continuously

Heating followed by shutdown warrants testing with a known-good compatible adapter. The cable, DC jack, and internal temperatures are other possible causes. Stop using an adapter that smells, deforms, has a damaged cable, or repeatedly cuts power. Place the adapter outside the case on a firm, ventilated surface away from the blower exhaust. [ Diagnosis of notebook power supplys](https://www.dell.com/support/contents/en-aw/article/product-support/self-support-knowledgebase/battery-and-power/ac-adapter)

1. Start with an attended idle test on the known-good source. Check the charge LED and AC power status.
2. Run the same workload with the battery charged and while it is charging. Record inlet air temperature, AC power status, outlet consumption, and available CPU and SSD temperatures. Outlet consumption includes adapter losses.
3. On shutdown, note whether the AC status or LED disappeared and whether the notebook continued on battery. If AC stayed steady, inspect cooling and temperature logs. The battery can mask the loss of AC until it discharges.
4. Compare the open and closed case under the same load. Check the blower duct and the clearance around both vents. Check any firmware charge-limit settings before leaving the battery connected continuously in a hot environment.
5. Test clean shutdown on low battery and recovery when AC returns. Supervise the first test on site.

Positivo specifies an ambient range of **5 to 35 °C** with the openings clear. Measure the inlet temperature at the hottest time. Above 35 °C, find a cooler location for continuous use. The v4 case adds 6 mm of clearance. Confirm airflow and temperatures in the enclosure under load. [ Positive Manual, place of use](https://static.meupositivo.com.br/manuais/MATRIZ_manualusuario_NTB_Positivo_N15EPE_AMD-VisionR15_v4.pdf#page=11)
