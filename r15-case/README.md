# Positivo Vision R15 server case with battery

This variant retains the battery. For charger-only operation, see [Slim v2](../r15-case-slim/README.md).

The v7 prototype repurposes the Vision R15 (N15EPE) as a headless server. The enclosure accommodates the battery, both boards, SSD, RAM, cooling assembly, speakers, and original antennas. Each port has its own cutout.

## Assembled and exploded views

| Assembled case | Exploded view |
|---|---|
| ![ Case v7 mounted in isometric view](previas/montada.png) | ![Exploded view of v7 with quadrants, unions and electronics](previas/manutencao.png) |
| ![Mounted Case Spin](previas/montada.gif) | ![Rotating exploded view](previas/manutencao.gif) |

[ See Sliding Key Detail](previas/junta-deslizante.png) · [PETG geometry and resistance research](../reports/Geometria%20estrutural%20em%20PETG.md)

- [Assembled model](modelos/montada.glb) and [ exploded model](modelos/manutencao.glb) to open in F3D.
- V7 [STLs](modelos/) and [220 mm print-bed guide](docs/impressao-220.md).
- [ Assembly, hardware and test sequence](docs/montagem.md).
- [ List of materials, quantities and measures](docs/lista-de-materiais.md).
- [ Source, diagnosis of shutdown and thermal testing](docs/energia-e-termica.md).
- [Adjustable dimensions](cad/cotas.json) e [1:1 support template](docs/gabarito-apoios-1-1.svg).
- [V2 reference](../referencia-v2/r15-v2.md) with the origin of the dimensions.

The base and lid each split into four sections for a 220 × 220 mm print bed. The seams form staggered T-junctions with diagonal transitions. Sixteen removable dovetail keys hold the sections. Triangular gussets thicken the lid near its joint rails. 209 mm is the longest part. To confirm the fit with your PETG, start with the samples and the three keys of the [ print guide](docs/impressao-220.md).

## Preview of the current version

To select and move the parts in the browser, install the dependencies once with `npm ci --prefix ../visualizador`, turn `node ../visualizador/servidor.mjs r15-case` and open <http://127.0.0.1:38767/>. The viewer reloads the GLBs after a CAD rebuild.

Open `./abrir-previa.sh` to track `modelos/montada.glb` in F3D. Whenever you complete a CAD revision, regenerate the models in the same way with `./gerar-modelos.sh` and leave the current version open in F3D. `--watch` mode reloads the file after a change.

## Generate files

Use Python 3.9+, FFmpeg and official binary Sculta/Forma 0.4.6. The script writes the Forma sources in `cad/`, STLs and GLBs in `modelos/` and updates the PNGs and GIFs in `previas/` from the same CAD scenes. When publishing a review, include the previously regenerated files in the same commit.

```bash
FORMA=/path/to/forma ./gerar-modelos.sh
```

The STL meshes were reimported and the GLBs generated. Verify the standoffs, fastener threads, port cutouts, button position, and thermal performance on the hardware. The layout and scale come from photographs and an M.2 2280 SSD.
