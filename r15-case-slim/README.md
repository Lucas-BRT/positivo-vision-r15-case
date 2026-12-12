# Positivo Vision R15 Slim v2 server case

Slim v2 runs the Vision R15 (N15EPE) from the charger, without its battery, screen, or keyboard. It uses the same reference measurements as the [battery-equipped design](../r15-case/README.md).

| | `r15-case` (with battery) | `r15-case-slim` (no battery) |
|---|---|---|
|  Plant |  rectangle 352 × 228 mm | **L** of 352 × 202 mm (body) 352 × 148 + tab 48 mm for the auxiliary plate). 32% lower |
|  Battery | 4 supports and reserved volume |  removed. 4 supports and front guides were removed |
|  Amendments | 4 quadrants per layer, 8 keys per layer | **2  halfs** per layer, a straight seam, **3  keys** per layer |
|  Large pieces | 8 panels + 16 keys | **4 panels + 6 keys** |
| Power button | Ø12.3 mm in X −137 (estimated original position) | ** frame and hole in the lid, to the right of the M.2 and RAM** (X −36, Y +98), for the button module with the ribbon cable folded |

## Assembled and exploded views

| Assembled case | Exploded view |
|---|---|
| ![Slim case mounted in isometric view](previas/montada.png) | ![Exploded view with halves, keys, electronics and the orange button ribbon](previas/manutencao.png) |
| ![Mounted Case Spin](previas/montada.gif) | ![Rotating exploded view](previas/manutencao.gif) |

[ Detail of the sliding key](previas/junta-deslizante.png)

- [Assembled model](modelos/montada.glb) and [ exploded model](modelos/manutencao.glb) to open in F3D.
- [STLs](modelos/) e [220 mm print-bed guide](docs/impressao-220.md).
- [Power button, battery-free power and risk](docs/sem-bateria.md). **Read before printing.**
- [ List of materials](docs/lista-de-materiais.md) e [1:1 support template](docs/gabarito-apoios-1-1.svg).
- [Adjustable dimensions](cad/cotas.json). The measurement base, general assembly and research on PETG are in [`r15-case`](../r15-case/docs/montagem.md) and [ reports](../reports/).

## How the panels split

The base and lid each split along X = +24 mm between the access opening and the blower grille, clear of the RAM and SSD. The left half measures 200 × 148 mm and the right half 152 × 202 mm. Both fit a 220 × 220 mm print bed. The 19.4 × 24 × 3.65 mm dovetail keys use the v7 geometry and come in three clearances. They slide in from the front at Y = −3, +38, and +79 mm.

## Preview of the current version

To select and move the parts in the browser: `npm ci --prefix ../visualizador`, then `node ../visualizador/servidor.mjs r15-case-slim` and open <http://127.0.0.1:38767/>. For F3D, use `./abrir-previa.sh`.

## Generate files

Python 3.9+, FFmpeg and Sculta/Forma 0.4.6 binary. The script writes Forma sources in `cad/`, STLs and GLBs in `modelos/` and updates `previas/`.

```bash
FORMA=/path/to/forma ./gerar-modelos.sh
```

**State:** all STLs were generated and meshes pass in the Forma’s watertightness check. There is no physical validation. The positions of the supports, clippings, the button, blower clearance and the thermal performance need to be checked with the real part, as in the battery variant.
