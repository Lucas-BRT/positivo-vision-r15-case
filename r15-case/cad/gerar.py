"""Generate the Forma source files for the battery-equipped prototype."""
import json
from math import sqrt
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CAD = ROOT / "cad"
CONFIG = json.loads((CAD / "cotas.json").read_text())
FIT_FILE_IDS = {"tight": "firme", "loose": "livre"}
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


baseline = (ROOT.parent / "referencia-v2/r15-v2-interno.forma").read_text()
base_original, reference_parts = baseline.split("\nbateria = ", 1)
base_original = base_original.removeprefix(HEADER)
left_cuts = [
    line for line in base_original.splitlines() if "| cut(" in line and "move(-175," in line
]
right_cuts = [
    line for line in base_original.splitlines() if "| cut(" in line and "move(175," in line
]
assert len(left_cuts) == 5 and len(right_cuts) == 22

insert = CONFIG["m3_insert"]
lid_config = CONFIG["lid"]
extra = CONFIG["height_offset"]
division = CONFIG["split"]
reinforcement = division["floor_reinforcement"]
feet = CONFIG["feet"]
wall_height = 22 + extra
base = f"""_ext = box(352,228,{wall_height + reinforcement}) | bevel(vertical,9,8) | bevel(bottom_rim,1.5,3) | move(0,0,{(wall_height - reinforcement) / 2})
_int = box(347,223,{25 + extra}) | bevel(vertical,6.5,8) | move(0,0,{15 + extra / 2})
base = _ext | cut(_int)"""
for x in (-feet["x"], feet["x"]):
    for y in (-feet["y"], feet["y"]):
        depth = feet["depth"]
        base = cut(base, cylinder(x, y, -reinforcement + (depth - 1) / 2,
                                  feet["recess_diameter"], depth + 1))
for sign in (-1, 1):
    base = cut(base, box(sign * 175, 5.5, 17 + extra / 2, 15, 185, 26 + extra))
    for y in (-96, 103):
        base = add(base, box(sign * 173.5, y, 9, 4, 8, 13))
        base = cut(base, cylinder(sign * 174.5, y, 11.5, insert["hole_diameter"], 5.2, "x"))
    for y in (-103, 103):
        base = add(base, cylinder(sign * 160, y, 11.8 + extra / 2, 10.4, 20.4 + extra))
        base = cut(base, cylinder(sign * 160, y, 21 + extra, insert["hole_diameter"], 8.0))

# Perforated supports from a single face. Dimensions come from the photo and are adjustable.
for group in CONFIG["mounts"].values():
    for x, y, top, diameter in group["points"]:
        height = top - 2.1
        base = add(base, cylinder(x, y, 2.1 + height / 2, diameter, height))
        pilot_depth = min(top - 2.8, group["pilot_depth"])
        base = cut(base, cylinder(x, y, top + 0.5 - pilot_depth / 2,
                                 group["pilot_diameter"], pilot_depth + 1))
for x, y, width, depth, height in CONFIG["guides"]:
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
    # Lay the rear face on the print bed. The port cutouts are vertical in use.
    print_panel = panel.rstrip() + " | rot(0,90,0) | align(z,min,0)\n"
    write(name, print_panel)

# The access hatch rests on two ledges and lifts from the top.
hx, hy, hw, hd = lid_config["access_opening"]
cover = ("tampa = box(351.2,227.2,3) | bevel(vertical,9,8) "
         "| bevel(top_rim,1.2,3) | move(0,0,23.5)")
cover = cut(cover, box(hx, hy, 23.5, hw, hd, 7))
# Vent above the blower and audio grids, which are outside the access opening.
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
# Segmented ridge leaves space for the I/O panels and rear wiring.
for x, y, w, d in ((0, -110.7, 275, 1.1), (0, 110.7, 120, 1.1)):
    cover = add(cover, box(x, y, 21.45, w, d, 1.5))

hatch = f"portinhola = {box(hx, hy, 23.5, hw - .7, hd - .7, 3)}"
for y in (hy - hd / 2 + 2, hy + hd / 2 - 2):
    cover = add(cover, box(hx, y, 21.5, hw + 3, 7, 1.6))
    hatch = cut(hatch, box(hx, y, 21.2, hw, 7.7, 2.3))
for x, y in lid_config["hatch_screws"]:
    cover = add(cover, cylinder(x, y, 20, 10, 4))
    cover = cut(cover, cylinder(x, y, 21.2, insert["hole_diameter"], 3.8))
    hatch = cut(hatch, cylinder(x, y, 23.5, 3.4, 8))
    hatch = cut(hatch, cylinder(x, y, 25.1, 6.5, 2.3))
hatch = cut(hatch, cylinder(hx + hw / 2 + 0.5, hy, 23.5, 13, 8))
for i in range(12):
    hatch = cut(hatch, box(-79 + i * 4.1, 49, 23.5, 2.65, 28, 7))
cover = finish(cover, "0.46,0.56,0.61")
hatch = finish(hatch, "0.37,0.47,0.53")
write("base", base.rstrip() + " | align(z,min,0)\n")
write("tampa", cover.rstrip() + " | align(z,min,0)\n")
write("portinhola", hatch.rstrip() + " | align(z,min,0)\n")
# Stagger two rows of joints with diagonal transitions along the long seam.
track_offsets = (-5.75, 5.75)


def prism_xz(x_center, outline, start, end):
    profile = [(round(x + x_center, 4), z) for x, z in outline]
    return f"extrude2d({profile},{-end},{-start}) | rot(90,0,0)"


def key_source(name, allowance):
    # Widen the key under the rails and taper it toward the grip and tip.
    outline = [(-4.3, -15), (4.3, -15), (9.7, -7.7), (9.7, 6),
               (6.8, 9), (-6.8, 9), (-9.7, 6), (-9.7, -7.7)]
    key = f"{name} = extrude2d({outline},-2,0)"
    key = cut(key, cylinder(0, -11, -1, 4.5, 5))
    for x in track_offsets:
        neck = round(1.58 - allowance, 4)
        crown = round(2.43 - allowance, 4)
        profile = [(-neck - .45, -.48), (neck + .45, -.48), (neck, .18),
                   (crown, 1.65), (-crown, 1.65), (-neck, .18)]
        key = add(key, prism_xz(x, profile, -7.4, 7.4))
    return finish(key, "0.21,0.61,0.62")


def tracks_for(surface):
    settings = division["lid" if surface == "tampa" else surface]
    return (
        [(settings["front_x"], y, 0) for y in settings["front_tracks"]]
        + [(settings["rear_x"], y, 0) for y in settings["rear_tracks"]]
        + [(x, y, -90 if x < 0 else 90) for x, y in settings["cross_joints"]]
    )


def place(feature, x, y, z, angle):
    return f"{feature} | rot(0,0,{angle}) | move({x},{y},{z})"


def add_tracks(part, tracks, z):
    for x, y, angle in tracks:
        for offset in track_offsets:
            channel = [(-1.58, -1), (1.58, -1), (1.58, .06),
                       (2.43, 1.88), (-2.43, 1.88), (-1.58, .06)]
            part = cut(part, place(prism_xz(offset, channel, -11, 8.6), x, y, z, angle))
            entry = box(offset, -18.4, .38, 5.35, 17.2, 3)
            part = cut(part, place(entry, x, y, z, angle))
    return part


def add_lid_gussets(part, tracks, depth):
    # Two triangular reinforcements on the flanks.
    for x, y, angle in tracks:
        for sign in (-1, 1):
            root_profile = [(round(sign * a, 3), h)
                            for a, h in [(10.15, .25), (13.6, .25), (11.15, -1.65)]]
            rib = prism_xz(0, root_profile, -9, 8.3)
            part = add(part, place(rib, x, y, depth, angle))
        cap = [(-11.5, 2.72), (11.5, 2.72), (8.9, 3.85), (-8.9, 3.85)]
        part = add(part, place(prism_xz(0, cap, -27.4, 9.3), x, y, depth, angle))
    return part


def row_mask(line, front, gap):
    shifted = [(x, round(y + (-gap if front else gap), 4)) for x, y in line]
    outside = -125 if front else 125
    return f"extrude2d({shifted + [(190,outside),(-190,outside)]},-5,35)"


def quadrants(surface, source, lower):
    settings = division["lid" if surface == "tampa" else surface]
    track_layout = tracks_for(surface)
    gap = division["joint_clearance"] / 2
    solid = f"_{surface}_trilhos"
    raw = source.replace(f"{surface} =", f"{solid} =", 1).rstrip()
    if surface == "tampa":
        raw = add_lid_gussets(raw, track_layout, lower)
    raw = add_tracks(raw, track_layout, lower) + "\n"
    output = []
    for front, end, split_key in ((True, "frente", "front_x"), (False, "tras", "rear_x")):
        cx = settings[split_key]
        mask = row_mask(settings["line"], front, gap)
        for x0, x1, side, direction in ((-190, cx - gap, "esquerda", -1),
                                        (cx + gap, 190, "direita", 1)):
            name = f"{surface}_{side}_{end}"
            clip = box((x0 + x1) / 2, 0, 15, x1 - x0, 250, 40)
            quadrant = f"{name} = {solid} | intersect({mask}) | intersect({clip})\n"
            write(name.replace("_", "-"), raw, quadrant.rstrip() + " | align(z,min,0)\n")
            output.append((quadrant, direction, -1 if front else 1))
    return raw, output


base_source, base_quads = quadrants("base", base, -reinforcement)
lid_source, lid_quads = quadrants("tampa", cover, 22)
for fit, allowance in division["key_clearances"].items():
    key = key_source("chave", allowance)
    write(f"chave-{FIT_FILE_IDS.get(fit, fit)}", key.rstrip() + " | align(z,min,0)\n")


def placed(quads, height=0, spread=0):
    return [part.rstrip() + f" | move({sx * spread},{sy * spread},{height})\n"
            for part, sx, sy in quads]


def keys(surface, height, offset=0):
    return [
        f"chave_{surface}_{index} = " + place("_chave", x, y, height + offset, angle) + "\n"
        for index, (x, y, angle) in enumerate(tracks_for(surface), 1)
    ]


key = key_source("_chave", division["key_clearances"]["nominal"])
write("montada", base_source, lid_source, key, *placed(base_quads),
      *panels, *placed(lid_quads, extra), hatch.rstrip() + f" | move(0,0,{extra})\n",
      *keys("base", -reinforcement), *keys("tampa", 22 + extra))
write("manutencao", base_source, lid_source, key, *placed(base_quads, spread=7),
      panels[0].rstrip() + " | move(-20,0,8)\n",
      panels[1].rstrip() + " | move(20,0,8)\n",
      *placed(lid_quads, 35 + extra, 11),
      hatch.rstrip() + f" | move(0,0,{62 + extra})\n",
      *keys("base", -reinforcement, -11), *keys("tampa", 22, 25 + extra),
      "bateria = " + reference_parts)

# Coupons of 3 mm to test the joint on both sides without printing quadrants.
coupon = f"_cupom = {box(0, -8, 1.5, 38, 48, 3)}"
coupon = add_tracks(coupon, [(0, 0, 0)], 0) + "\n"
for side, sign in (("esquerda", -1), ("direita", 1)):
    clip = box(sign * 10.0625, -8, 1.5, 19.875, 50, 6)
    write(f"amostra-junta-{side}", coupon, f"cupom = _cupom | intersect({clip})\n")
write("junta-deslizante", coupon, key,
      "amostra_esquerda = _cupom | intersect(box(20,50,6) | move(-10.125,-8,1.5)) | rot(180,0,0)\n",
      "amostra_direita = _cupom | intersect(box(20,50,6) | move(10.125,-8,1.5)) | rot(180,0,0)\n",
      "chave = _chave | move(0,-16,-10) | rot(180,0,0)\n")
write("amostra-inserto", finish(cut(f"amostra = {box(0, 0, 3, 20, 20, 6)}",
                                   cylinder(0, 0, 5.2, insert["hole_diameter"], 6)), "0.46,0.56,0.61"))

# Vector mounting template. Check the printed scale before use.
colors = ("#244b7a", "#006d69", "#713900", "#7d245a")
svg = [
    '<svg xmlns="http://www.w3.org/2000/svg" width="380mm" height="260mm" viewBox="0 0 380 260">',
    '<rect width="380" height="260" fill="white"/>',
    '<rect x="14" y="16" width="352" height="228" rx="9" fill="none" stroke="#333" stroke-width=".35"/>',
    '<text x="190" y="11" text-anchor="middle" font-size="5" font-family="sans-serif">Positivo Vision R15 • provisional standoff template • hinge edge</text>',
    '<path d="M14 251 h100 M14 249 v4 M114 249 v4" stroke="#333" stroke-width=".35"/>',
    '<text x="52" y="257" font-size="3.5" font-family="sans-serif">100 mm</text>',
]
for index, ((group_name, group), color) in enumerate(zip(CONFIG["mounts"].items(), colors)):
    label = group_name.replace("_", " ")
    svg.append(f'<text x="{130 + index * 57}" y="253" font-size="4" fill="{color}" font-family="sans-serif">{label}</text>')
    for x, y, _, diameter in group["points"]:
        px, py = 190 + x, 130 - y
        svg.append(f'<circle cx="{px}" cy="{py}" r="{diameter / 2}" fill="none" stroke="{color}" stroke-width=".4"/>')
        svg.append(f'<path d="M{px-1.5} {py} h3 M{px} {py-1.5} v3" stroke="{color}" stroke-width=".35"/>')
        svg.append(f'<text x="{px+4}" y="{py-2}" font-size="3" fill="{color}" font-family="sans-serif">{x}, {y}</text>')
(ROOT / "docs/gabarito-apoios-1-1.svg").write_text("\n".join([*svg, "</svg>", ""]))
