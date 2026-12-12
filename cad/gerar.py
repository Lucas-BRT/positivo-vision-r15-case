"""Gera as fontes Sculta do protótipo a partir das cotas em milímetros."""
import json
from math import sqrt
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CAD = ROOT / "cad"
CONFIG = json.loads((CAD / "cotas.json").read_text())
HEADER = 'units("mm")\n'


def box(x, y, z, width, depth, height):
    return f"box({width},{depth},{height}) | move({x},{y},{z})"


def cylinder(x, y, z, diameter, height, axis="z"):
    return f"cyl({diameter / 2},{height},axis={axis}) | move({x},{y},{z})"


def add(part, feature):
    return f"{part}\n  | add({feature})"


def cut(part, feature):
    return f"{part}\n  | cut({feature})"


def finish(part, color):
    return f"{part}\n  | color({color})\n"


def write(name, *parts):
    (CAD / f"{name}.forma").write_text(HEADER + "".join(parts))


baseline = (ROOT / "referencia-v2/r15-v2-interno.forma").read_text()
base_original, reference_parts = baseline.split("\nbateria = ", 1)
base_original = base_original.removeprefix(HEADER)
left_cuts = [
    line for line in base_original.splitlines() if "| cut(" in line and "move(-175," in line
]
right_cuts = [
    line for line in base_original.splitlines() if "| cut(" in line and "move(175," in line
]
assert len(left_cuts) == 5 and len(right_cuts) == 22

insert = CONFIG["inserto_m3"]
tampa = CONFIG["tampa"]
extra = CONFIG["altura_extra"]
feet = CONFIG["pes"]
wall_height = 22 + extra
base = f"""_ext = box(352,228,{wall_height}) | bevel(vertical,9,8) | bevel(bottom_rim,1.5,3) | move(0,0,{wall_height / 2})
_int = box(347,223,{25 + extra}) | bevel(vertical,6.5,8) | move(0,0,{15 + extra / 2})
base = _ext | cut(_int)"""
for x in (-feet["x"], feet["x"]):
    for y in (-feet["y"], feet["y"]):
        depth = feet["profundidade"]
        base = cut(base, cylinder(x, y, (depth - 1) / 2,
                                  feet["diametro_rebaixo"], depth + 1))
for sign in (-1, 1):
    base = cut(base, box(sign * 175, 5.5, 17 + extra / 2, 15, 185, 26 + extra))
    for y in (-96, 103):
        base = add(base, box(sign * 173.5, y, 9, 4, 8, 13))
        base = cut(base, cylinder(sign * 174.5, y, 11.5, insert["furo"], 5.2, "x"))
    for y in (-103, 103):
        base = add(base, cylinder(sign * 160, y, 11.8 + extra / 2, 10.4, 20.4 + extra))
        base = cut(base, cylinder(sign * 160, y, 21 + extra, insert["furo"], 8.0))

# Apoios perfurados a partir de uma única face. As cotas vêm da foto e são ajustáveis.
for group in CONFIG["pontos_de_apoio"].values():
    for x, y, top, diameter in group["pontos"]:
        height = top - 2.1
        base = add(base, cylinder(x, y, 2.1 + height / 2, diameter, height))
        pilot_depth = min(top - 2.8, group["profundidade_piloto"])
        base = cut(base, cylinder(x, y, top + 0.5 - pilot_depth / 2,
                                 group["diametro_piloto"], pilot_depth + 1))
for x, y, width, depth, height in CONFIG["guias"]:
    base = add(base, box(x, y, 2.2 + height / 2, width, depth, height))
base = finish(base, "0.18,0.24,0.31")

panels = []
for sign, name, port_cuts in (
    (-1, "lateral-hdmi", left_cuts),
    (1, "lateral-energia", right_cuts),
):
    panel = f"lateral = box(3,209,{18 + extra}) | bevel(vertical,1.3,3) | move({sign * 177.75},3.5,{13 + extra / 2})"
    panel += "\n" + "\n".join(port_cuts)
    for y in (-96, 103):
        panel = cut(panel, cylinder(sign * 177.75, y, 11.5, 3.4, 8, "x"))
    panel = finish(panel, "0.27,0.34,0.41")
    emitted = f"P_{'hdmi' if sign < 0 else 'energia'}"
    panels.append(panel.replace("lateral =", f"{emitted} ="))
    # Achata a face traseira na mesa. Os recortes de porta ficam verticais em uso.
    print_panel = panel.rstrip() + " | rot(0,90,0) | align(z,min,0)\n"
    write(name, print_panel)

# A portinhola tem apoio em duas travessas e abre pelo lado de cima.
hx, hy, hw, hd = tampa["janela"]
cover = ("tampa = box(351.2,227.2,3) | bevel(vertical,9,8) "
         "| bevel(top_rim,1.2,3) | move(0,0,23.5)")
cover = cut(cover, box(hx, hy, 23.5, hw, hd, 7))
# Respiro sobre o blower e grelhas de áudio, que ficam fora da janela de manutenção.
for i in range(-8, 9):
    half = round(sqrt(36 ** 2 - (i * 4.1) ** 2), 2)
    for sign in (-1, 1):
        y = 35 + sign * (half + 1.2) / 2
        cover = cut(cover, box(round(106 + i * 4.1, 2), y, 23.5, 2.75, half - 1.2, 8))
for x in (-83, 83):
    for i in range(3):
        cover = cut(cover, box(x, 96 + i * 3.4, 23.5, 54, 1.7, 8))
cover = cut(cover, cylinder(-137, 98, 23.5, 12.3, 10))
for x in (-160, 160):
    for y in (-103, 103):
        cover = cut(cover, cylinder(x, y, 23.5, 3.4, 8))
        cover = cut(cover, cylinder(x, y, 25.1, 6.5, 2.3))
# Ressalto segmentado, liberando as laterais de I/O e a fiação traseira.
for x, y, w, d in ((0, -110.7, 275, 1.1), (0, 110.7, 120, 1.1)):
    cover = add(cover, box(x, y, 21.45, w, d, 1.5))

hatch = f"portinhola = {box(hx, hy, 23.5, hw - .7, hd - .7, 3)}"
for y in (hy - hd / 2 + 2, hy + hd / 2 - 2):
    cover = add(cover, box(hx, y, 21.5, hw + 3, 7, 1.6))
    hatch = cut(hatch, box(hx, y, 21.2, hw, 7.7, 2.3))
for x, y in tampa["parafusos_portinhola"]:
    cover = add(cover, cylinder(x, y, 20, 10, 4))
    cover = cut(cover, cylinder(x, y, 21.2, insert["furo"], 3.8))
    hatch = cut(hatch, cylinder(x, y, 23.5, 3.4, 8))
    hatch = cut(hatch, cylinder(x, y, 25.1, 6.5, 2.3))
hatch = cut(hatch, cylinder(hx + hw / 2 + 0.5, hy, 23.5, 13, 8))
for i in range(12):
    hatch = cut(hatch, box(-79 + i * 4.1, 49, 23.5, 2.65, 28, 7))
cover = finish(cover, "0.46,0.56,0.61")
hatch = finish(hatch, "0.37,0.47,0.53")
write("base", base)
write("tampa", cover.rstrip() + " | align(z,min,0)\n")
write("portinhola", hatch.rstrip() + " | align(z,min,0)\n")
# As cinco chapas por superfície atravessam as juntas. O centro liga as quatro seções.
division = CONFIG["divisao"]
bolt_offsets = [(x, y) for x in (-8, 8) for y in (-8, 8)]
pin_offsets = [(-4, -4), (4, 4)]
bridge = f"uniao = {box(0, 0, -1.75, 28, 28, 3.5)}"
for x, y in bolt_offsets:
    bridge = cut(bridge, cylinder(x, y, -1.75, 3.4, 6))
    bridge = cut(bridge, f"cyl(3.35,3.15,segs=6,rot=(0,0,30)) | move({x},{y},-1.075)")
for x, y in pin_offsets:
    bridge = add(bridge, cylinder(x, y, 0.4, 2.5, 1.4))
bridge = finish(bridge, "0.22,0.55,0.60")
write("chapa-uniao", bridge.rstrip() + " | align(z,min,0)\n")


def add_joinery(part, centers, lower, upper):
    for cx, cy in centers:
        for dx, dy in bolt_offsets:
            x, y = cx + dx, cy + dy
            part = cut(part, cylinder(x, y, upper - 1.5, 3.4, 6))
            part = cut(part, f"cone(1.48,3.45,1.97) | move({x},{y},{upper - .735})")
        for dx, dy in pin_offsets:
            part = cut(part, cylinder(cx + dx, cy + dy, lower + .22, 3, 2.1))
    return part


def quadrants(surface, source, lower, upper):
    settings = division[surface]
    cx, cy = settings["corte"]
    gap = division["folga_junta"] / 2
    solid = f"_{surface}_furada"
    raw = source.replace(f"{surface} =", f"{solid} =", 1).rstrip()
    raw = add_joinery(raw, settings["centros"], lower, upper) + "\n"
    output = []
    for ix, (x0, x1) in enumerate(((-190, cx - gap), (cx + gap, 190))):
        for iy, (y0, y1) in enumerate(((-125, cy - gap), (cy + gap, 125))):
            side = ("esquerda", "direita")[ix]
            end = ("frente", "tras")[iy]
            name = f"{surface}_{side}_{end}"
            clip = box((x0 + x1) / 2, (y0 + y1) / 2, 15, x1 - x0, y1 - y0, 40)
            quadrant = f"{name} = {solid} | intersect({clip})\n"
            write(name.replace("_", "-"), raw, quadrant.rstrip() + " | align(z,min,0)\n")
            output.append((quadrant, -1 if ix == 0 else 1, -1 if iy == 0 else 1))
    return raw, output


base_source, base_quads = quadrants("base", base, 0, 2.5)
lid_source, lid_quads = quadrants("tampa", cover, 22, 25)


def bridge_instances(surface, height, spread=0):
    return [
        f"uniao_{surface}_{index} = _chapa | move({x},{y},{height + spread})\n"
        for index, (x, y) in enumerate(division[surface]["centros"], 1)
    ]


def placed(quads, height=0, spread=0):
    return [part.rstrip() + f" | move({sx * spread},{sy * spread},{height})\n"
            for part, sx, sy in quads]


bridge_source = bridge.replace("uniao =", "_chapa =", 1)
write("montada", base_source, lid_source, bridge_source, *placed(base_quads),
      *panels, *placed(lid_quads, extra), hatch.rstrip() + f" | move(0,0,{extra})\n",
      *bridge_instances("base", 0), *bridge_instances("tampa", 22 + extra))
write("manutencao", base_source, lid_source, bridge_source, *placed(base_quads, spread=6),
      panels[0].rstrip() + " | move(-20,0,8)\n",
      panels[1].rstrip() + " | move(20,0,8)\n",
      *placed(lid_quads, 35 + extra, 10),
      hatch.rstrip() + f" | move(0,0,{62 + extra})\n",
      *bridge_instances("base", 0, -12), *bridge_instances("tampa", 22, 25 + extra),
      "bateria = " + reference_parts)

# Dois cupões reproduzem o piso e a emenda fora da case.
coupon = f"_cupom = {box(0, 0, 1.25, 32, 32, 2.5)}"
coupon = add_joinery(coupon, [(0, 0)], 0, 2.5) + "\n"
for side, sign in (("esquerda", -1), ("direita", 1)):
    clip = box(sign * 10.0625, 0, 1.25, 19.875, 40, 6)
    write(f"amostra-junta-{side}", coupon, f"cupom = _cupom | intersect({clip})\n")
write("amostra-inserto", finish(cut(f"amostra = {box(0, 0, 3, 20, 20, 6)}",
                                   cylinder(0, 0, 5.2, insert["furo"], 6)), "0.46,0.56,0.61"))

# Gabarito vetorial com as coordenadas do CAD. O usuário confere a escala antes de usar.
colors = ("#244b7a", "#006d69", "#713900", "#7d245a")
svg = [
    '<svg xmlns="http://www.w3.org/2000/svg" width="380mm" height="260mm" viewBox="0 0 380 260">',
    '<rect width="380" height="260" fill="white"/>',
    '<rect x="14" y="16" width="352" height="228" rx="9" fill="none" stroke="#333" stroke-width=".35"/>',
    '<text x="190" y="11" text-anchor="middle" font-size="5" font-family="sans-serif">Positivo Vision R15 • gabarito provisório dos apoios • lado das dobradiças</text>',
    '<path d="M14 251 h100 M14 249 v4 M114 249 v4" stroke="#333" stroke-width=".35"/>',
    '<text x="52" y="257" font-size="3.5" font-family="sans-serif">100 mm</text>',
]
for index, ((group_name, group), color) in enumerate(zip(CONFIG["pontos_de_apoio"].items(), colors)):
    label = group_name.replace("_", " ")
    svg.append(f'<text x="{130 + index * 57}" y="253" font-size="4" fill="{color}" font-family="sans-serif">{label}</text>')
    for x, y, _, diameter in group["pontos"]:
        px, py = 190 + x, 130 - y
        svg.append(f'<circle cx="{px}" cy="{py}" r="{diameter / 2}" fill="none" stroke="{color}" stroke-width=".4"/>')
        svg.append(f'<path d="M{px-1.5} {py} h3 M{px} {py-1.5} v3" stroke="{color}" stroke-width=".35"/>')
        svg.append(f'<text x="{px+4}" y="{py-2}" font-size="3" fill="{color}" font-family="sans-serif">{x}, {y}</text>')
(ROOT / "docs/gabarito-apoios-1-1.svg").write_text("\n".join([*svg, "</svg>", ""]))
