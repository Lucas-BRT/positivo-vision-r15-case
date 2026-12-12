# Batteryless variant printing in 220 × 220 × 220 mm

The base and lid have two halves each. The seams mount by sliding fitting with ** six keys**  printed (three at the base and three at the lid), without plates or metal screws. The joint is the same as the [v7 with battery](../../r15-case/docs/impressao-220.md): swallow tail of 25° on rails, removable key of 19.4 × 24 × 3.65 mm and nominal aperture of 0.25 mm between the halves. The key retains by friction, not by locking. It still needs retention test, especially with the case heated.

## Print list

| File | Quantity |  Size (mm) |
|---|---:|---|
| `base-esquerda.stl` | 1 | 199.9 × 148.0 × 29.5 |
| `base-direita.stl` | 1 | 151.9 × 202.0 × 29.5 |
| `tampa-esquerda.stl` | 1 | 199.5 × 147.2 × 8.9 |
| `tampa-direita.stl` | 1 | 151.5 × 201.2 × 5.5 |
| `chave-firme.stl`, `chave-nominal.stl`, `chave-livre.stl` | 1 of each for testing, then 6 of the chosen fit | 19.4 × 24.0 × 3.65 |
| `lateral-hdmi.stl` | 1 | 125 × 24 × 3 |
| `lateral-energia.stl` | 1 | 194 × 24 × 3 |
| `portinhola.stl` | 1 | 131.3 × 87.3 × 3 |
| `amostra-junta-esquerda.stl`, `amostra-junta-direita.stl` | 1 of each | 18.9 × 48 × 3 |
| `amostra-inserto.stl` | 1 | 20 × 20 × 6 |
| `amostra-botao.stl` | 1 | 44 × 34 × 8 |

`base.stl` and `tampa.stl` are the whole pieces, only for large tables or to check on the slicer. The widest piece to print is `base-direita`, with 202 mm deep: 9 mm left on each side on a 220 mm table. Check the edges of your slicer (edge, skirt, purge).

## Orientation

- **Base:** with the floor down. The rails of the joint are open on the face of the table and the roof of the swallow-tail channel has sloped 25° without flat bridge.
- **Cap:** with ** External face down**. The ribs, the button frame and the door pins are facing up, without support. The keys are on the bottom side of the lid, so the lid should be mounted before closing the case.
- **Laterals:** lying down, with the back face on the table. Port cutouts are vertical and printing does not need support.
- **Keys:** with wide face on the table.
- Perimeters, filling and supports were not defined or tested in this variant.

## Sequence

1. Print and check `amostra-junta-*`the three keys and `amostra-inserto`. Choose the key adjustment that slides with finger pressure and does not come back alone. If all lock or enter loose, change `key_clearances`  in [dimensions.json](../cad/cotas.json).
2. Print `amostra-botao`, fit the actual button module and adjust. Also measure the ribbon cable ([ details](sem-bateria.md)).
3.  Before the large parts, check the [1:1 mounting template](gabarito-apoios-1-1.svg) on the board (print in A3 or in two A4 sheets) to validate the supports.
4. Print the two halves of the base and mount with the keys on a flat surface: wide entrance first, sliding to the stop. Base keys enter the outside of the floor and are ~2 mm of the floor, then check if the feet of 5 mm leave them free from the table.
5. Mount the cover (outside down) and close only after testing the electronics.

[Assembled](../modelos/montada.glb) · [Exploded](../modelos/manutencao.glb) · [ Detail of the joint](../modelos/junta-deslizante.glb)
