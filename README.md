# Positivo Vision R15 server enclosure

3D-printable enclosures for repurposing a Positivo Vision R15 notebook (N15EPE, Ryzen 7 5700U) as a headless server.

## Rectangular case

| Assembled | Exploded |
|---|---|
| ![Assembled rectangular case with a diagonal lid seam, front air intakes, and two hatch locks](r15-case-reta/a-padrao/previas/viewer-assembled.png) | ![Exploded case showing the motherboard, crossbar hatch locks, and sliding dovetail keys](r15-case-reta/a-padrao/previas/viewer-exploded.png) |

The standard shell is **314 × 127 × 24.5 mm**. The base and lid split diagonally and use removable dovetail keys. Two printed quarter-turn keys secure the access hatch in place of its M3 screws. The case also has 12 front intake slots, a recessed power-button mount with a guide for the original ribbon, and a rear power-lead saddle.

See the [rectangular model and print instructions](r15-case-reta/README.md) and the [research on screwless PETG joints](reports/Screwless%20PETG%20case%20joints.md).

| Design | Use |
|---|---|
| [Rectangular case](r15-case-reta/README.md) | Battery-free enclosure with a straight footprint, front air intakes, and a recessed power-button mount |
| [Slim v3](r15-case-slim-v3/README.md) | Battery-free enclosure that retains the auxiliary-board extension and uses the photo-derived motherboard model |
| [Slim v2](r15-case-slim/README.md) | Earlier battery-free design |
| [Case with battery](r15-case/README.md) | Earlier design that retains the notebook battery as backup power |
| [Motherboard model](placa/README.md) | Photo-derived component layout |

## Local preview

Install the viewer dependency once with `npm ci --prefix visualizador`. Run `just preview` from the repository root and open [the local viewer](http://127.0.0.1:38767/). For example, `just preview r15-case-reta/b-baixa` opens the low-profile variant. The viewer picks up rebuilt GLB files automatically.

The CAD scripts, configurations, and viewer use English. Existing model filenames, project IDs, and links retain their original spelling.

## References

- [Earlier geometry and reference measurements](referencia-v2/r15-v2.md)
- [Dimensional and PETG structural reports](reports/)
- [Research notes and sources](research_notes/)

All designs use photo-derived estimates. Verify the standoff locations, port clearances, and thermal behavior on the hardware before committing to a full print.
