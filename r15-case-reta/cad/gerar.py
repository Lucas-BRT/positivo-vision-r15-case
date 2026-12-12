"""Generate CAD for a battery-free rectangular case.

Run as python3 cad/gerar.py <variant>. The selected variant overrides cad/cotas.json
with settings from cad/variantes.json. The board components come from
../placa/cad/componentes.json. Output goes into <variant>/cad.
"""
import json
import re
import sys
from math import atan, degrees, sqrt
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VARIANT = sys.argv[1] if len(sys.argv) > 1 else "a-padrao"
OUT = ROOT / VARIANT
CAD = OUT / "cad"
CAD.mkdir(parents=True, exist_ok=True)


def merge(base, over):
    for key, value in over.items():
        if isinstance(value, dict) and isinstance(base.get(key), dict):
            merge(base[key], value)
        else:
            base[key] = value
    return base


CONFIG = json.loads((ROOT / "cad" / "cotas.json").read_text())
CONFIG = merge(CONFIG, json.loads((ROOT / "cad" / "variantes.json").read_text())[VARIANT])
BOARD = json.loads((ROOT.parent / "placa/cad/componentes.json").read_text())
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


insert = CONFIG["m3_insert"]
lid_config = CONFIG["lid"]
button = lid_config["power_button"]
extra = CONFIG["height_offset"]
division = CONFIG["split"]
reinforcement = division["floor_reinforcement"]
feet = CONFIG["feet"]
outline = CONFIG["outline"]
sides = CONFIG["side_panels"]
vent = CONFIG["ventilation"]
wall_height = 22 + extra
half_x = outline["x"]
y_back = outline["rear_y"]
y_front = outline["front_y"]
wall = 2.5
wall_x = half_x - 1  # side-wall cutout center

# Map the motherboard into case coordinates with X = board X − 144.85.
# Y = board width − photo Y + 0.5. The top of the board is at Z = 7.4.
OX, OY, OZ = -144.85, 0.5, 7.4
BOARD_W = BOARD["motherboard"]["y"][1]
TYPE_COLORS = {
    "motherboard": "0.09,0.32,0.29", "flat": "0.95,0.55,0.12", "external_port": "0.72,0.74,0.76",
    "internal_connector": "0.9,0.9,0.85", "slot_module": "0.25,0.45,0.75", "memory": "0.1,0.5,0.2",
    "heatsink": "0.55,0.33,0.2", "blower": "0.17,0.17,0.19", "component": "0.12,0.12,0.14",
    "mounting_hardware": "0.85,0.78,0.3", "daughterboard": "0.1,0.4,0.35",
}


def board_y(y):
    return BOARD_W - y + OY


def board_part(name, x, y, z, kind):
    cx, cz = (x[0] + x[1]) / 2 + OX, (z[0] + z[1]) / 2 + OZ
    cy = board_y((y[0] + y[1]) / 2)
    return (f"pcb_{name} = box({x[1] - x[0]:.2f},{y[1] - y[0]:.2f},{z[1] - z[0]:.2f}) "
            f"| move({cx:.2f},{cy:.2f},{cz:.2f}) | color({TYPE_COLORS[kind]})")


electronics = [board_part("placa", BOARD["motherboard"]["x"], BOARD["motherboard"]["y"], BOARD["motherboard"]["z"], "motherboard")]
electronics += [board_part(c["name"], c["x"], c["y"], c["z"], c["type"]) for c in BOARD["parts"]]
for c in BOARD["cylinders"]:
    electronics.append(
        f"pcb_{c['name']} = cyl({c['r']},{c['z'][1] - c['z'][0]:.2f},axis=z) "
        f"| move({c['x'] + OX:.2f},{board_y(c['y']):.2f},{(c['z'][0] + c['z'][1]) / 2 + OZ:.2f}) "
        f"| color({TYPE_COLORS[c['type']]})")
reference_parts = "\n".join(electronics) + "\n"

button_board = next(c for c in BOARD["parts"] if c["name"] == "placa_botao_db")
button_ribbon = next(c for c in BOARD["parts"] if c["name"] == "flat_power_fpc")
bx = round(sum(button_board["x"]) / 2 + OX, 2)
by = round(board_y(sum(button_board["y"]) / 2), 2)


def port_cuts(sign):
    """ Make left-side port cutouts from the measured board coordinates."""
    x = sign * wall_x
    z = round(OZ + 3.3, 2)
    ports = {}
    for c in BOARD["parts"]:
        if c["type"] == "external_port":
            ports[c["name"]] = (board_y((c["y"][0] + c["y"][1]) / 2),
                                c["y"][1] - c["y"][0], c["z"][1] - c["z"][0])
    lines = []
    for name, (cy, width, height) in ports.items():
        cy = round(cy, 2)
        if name == "hdmi":
            lines.append("  | cut(extrude2d([(-3.8,-6.4),(-1.6,-8.6),(3.8,-8.6),(3.8,8.6),(-1.6,8.6),(-3.8,6.4)],-6,6) "
                         f"| rot(0,90,0) | move({x},{cy},{z}))")
        elif name == "usb_c":
            lines.append(f"  | cut(box(5.2,{width + 2},12) | bevel(vertical,2.34,4) | rot(0,90,0) | move({x},{cy},{z}))")
        else:
            lines.append(f"  | cut(box(7.8,{width + 2.6:.1f},12) | bevel(vertical,0.85,4) | rot(0,90,0) | move({x},{cy},{z}))")
    return lines


def exhaust_cuts(sign):
    """Align the right-side exhaust slots with the blower fins."""
    cfg = CONFIG["exhaust"]
    return [f"  | cut(box(11,3.05,12) | bevel(vertical,1.1,4) | rot(0,90,0) "
            f"| move({sign * wall_x},{round(cfg['y0'] + i * cfg['pitch'], 3)},12))"
            for i in range(cfg["count"])]


# The rectangular lid is 0.4 mm smaller than the base on each side.
body_depth = y_back - y_front
body_cy = (y_back + y_front) / 2
body_w = 2 * half_x
zc = (wall_height - reinforcement) / 2
ext_height = wall_height + reinforcement
int_height = 25 + extra
int_zc = 15 + extra / 2
base = f"""_ext = box({body_w},{body_depth},{ext_height}) | bevel(vertical,9,8) | bevel(bottom_rim,1.5,3) | move(0,{body_cy},{zc})
_int = box({body_w - 2 * wall},{body_depth - 2 * wall},{int_height}) | bevel(vertical,6.5,8) | move(0,{body_cy},{int_zc})
base = _ext | cut(_int)"""
for x, y in feet["points"]:
    depth = feet["depth"]
    base = cut(base, cylinder(x, y, -reinforcement + (depth - 1) / 2, feet["recess_diameter"], depth + 1))

for x in vent["front_intake_x"]:
    base = cut(base, f"box(10,5,8) | bevel(vertical,1.2,4) | rot(90,0,0) | move({x},{y_front + wall / 2},10)")

side_cfg = {-1: sides["left"], 1: sides["right"]}
for sign in (-1, 1):
    cfg = side_cfg[sign]
    cut_len = cfg["opening_y1"] - cfg["opening_y0"]
    cut_cy = (cfg["opening_y1"] + cfg["opening_y0"]) / 2
    base = cut(base, box(sign * wall_x, cut_cy, 17 + extra / 2, 15, cut_len, 26 + extra))
    for y in cfg["screw_y"]:
        base = add(base, box(sign * (half_x - 2.5), y, 9, 4, 8, 13))
        base = cut(base, cylinder(sign * (half_x - 1.5), y, 11.5, insert["hole_diameter"], 5.2, "x"))
for x, y in lid_config["standoffs"]:
    base = add(base, cylinder(x, y, 11.8 + extra / 2, 10.4, 20.4 + extra))
    base = cut(base, cylinder(x, y, 21 + extra, insert["hole_diameter"], 8.0))

# Perforated supports from a single face. The dimensions come from the photos and are adjustable.
for group in CONFIG["mounts"].values():
    for x, y, top, diameter in group["points"]:
        height = top - 2.1
        base = add(base, cylinder(x, y, 2.1 + height / 2, diameter, height))
        pilot_depth = min(top - 2.8, group["pilot_depth"])
        base = cut(base, cylinder(x, y, top + 0.5 - pilot_depth / 2,
                                 group["pilot_diameter"], pilot_depth + 1))

# Open guides position the ribbon between the boards without bending it.
ribbon_edges = [round(x + OX, 2) for x in button_ribbon["x"]]
ribbon_width = ribbon_edges[1] - ribbon_edges[0]
channel_y0 = round(board_y(0) + 0.5, 2)
channel_y1 = round(board_y(button_board["y"][1]) - 0.5, 2)
channel_depth = channel_y1 - channel_y0
channel_y = (channel_y0 + channel_y1) / 2
for x in (ribbon_edges[0] - 1.75, ribbon_edges[1] + 1.75):
    base = add(base, box(x, channel_y, 5.05, 1.5, channel_depth, 6.1))

# External saddle and two connected slots for a removable cable strap.
cable = CONFIG["power_cable"]
cx, cz, strap = cable["x"], cable["z"], cable["strap_width"]
base = add(base, box(cx, y_back - 3.1, cz, strap + 8, 6, 12))
base = cut(base, box(cx, y_back - 6.5, cz, strap + 1, 4.6, 9.4))
for z in (cz - 3.5, cz + 3.5):
    base = cut(base, box(cx, y_back - 2.1, z, strap, 7, 2.4))
guide_diameter = cable["saddle_diameter"]
base = cut(base, cylinder(cx, y_back + guide_diameter / 2 - 1, cz, guide_diameter, strap + 5, "x"))
base = finish(base, "0.18,0.24,0.31")

panels = []
for sign, name, cuts in ((-1, "lateral-portas", port_cuts(-1)), (1, "lateral-exaustao", exhaust_cuts(1))):
    cfg = side_cfg[sign]
    length = cfg["y1"] - cfg["y0"]
    center = (cfg["y1"] + cfg["y0"]) / 2
    panel = (f"lateral = box(3,{length},{18 + extra}) | bevel(vertical,1.3,3) "
             f"| move({sign * (half_x + 1.75)},{center},{13 + extra / 2})")
    panel += "\n" + "\n".join(cuts)
    for y in cfg["screw_y"]:
        panel = cut(panel, cylinder(sign * (half_x + 1.75), y, 11.5, 3.4, 8, "x"))
    panel = finish(panel, "0.27,0.34,0.41")
    panels.append(panel.replace("lateral =", f"P_{name.replace('-', '_')} =", 1))
    # Lay the rear face on the print bed. The cutouts are vertical in use.
    write(name, panel.rstrip() + " | rot(0,90,0) | align(z,min,0)\n")


def power_button(part, x, y):
    """Recess the top opening above the button PCB mounted in the base."""
    width, depth = button["recess"]
    thickness = button["wall_thickness"]
    floor = button["floor_z"] - extra  # apply the lid height offset during assembly
    bottom = floor - thickness
    part = add(part, box(x, y, (bottom + 23) / 2, width + 2 * thickness,
                         depth + 2 * thickness, 23 - bottom))
    part = cut(part, box(x, y, (floor + 26) / 2, width, depth, 26 - floor))
    return cut(part, cylinder(x, y, floor - thickness / 2, button["hole_diameter"], thickness + 2))


lid_w = body_w - 0.8
lid_depth = body_depth - 0.8
cover = f"tampa = box({lid_w},{lid_depth},3) | bevel(vertical,9,8) | bevel(top_rim,1.2,3) | move(0,{body_cy},23.5)"
hx, hy, hw, hd = lid_config["access_opening"]
cover = cut(cover, box(hx, hy, 23.5, hw, hd, 7))
# Add intake slots above the blower and, for the ventilated variant, above the heatsink.
radius = vent["radius"]
for i in range(-int(radius // 4.1), int(radius // 4.1) + 1):
    half = round(sqrt(radius ** 2 - (i * 4.1) ** 2), 2)
    for sign in (-1, 1):
        y = vent["y"] + sign * (half + 1.2) / 2
        cover = cut(cover, box(round(vent["x"] + i * 4.1, 2), y, 23.5, 2.75, half - 1.2, 8))
for sx in vent.get("heatsink_slot_x", []):
    cover = cut(cover, box(sx, vent["heatsink_slot_y"], 23.5, 2.75, vent["heatsink_slot_length"], 8))
for x, y in lid_config["standoffs"]:
    cover = cut(cover, cylinder(x, y, 23.5, 3.4, 8))
    cover = cut(cover, cylinder(x, y, 25.1, 6.5, 2.3))
cover = power_button(cover, bx, by)
# Segmented ridges center the lid inside the walls.
inner_front = y_front + wall
ridges = (
    (0, y_back - 3.3, 120, 1.1),
    (0, inner_front + 0.8, 2 * half_x - 60, 1.1),
)
for x, y, w, d in ridges:
    cover = add(cover, box(x, y, 21.45, w, d, 1.5))

hatch = f"portinhola = {box(hx, hy, 23.5, hw - .7, hd - .7, 3)}"
for y in (hy - hd / 2 + 2, hy + hd / 2 - 2):
    cover = add(cover, box(hx, y, 21.5, hw + 3, 7, 1.6))
    hatch = cut(hatch, box(hx, y, 21.2, hw, 7.7, 2.3))
for x, y in lid_config["hatch_locks"]:
    # The lower bar passes through both slots, then turns under the bearing pad.
    cover = add(cover, cylinder(x, y, 20.75, 12, 2.5))
    slot = box(x, y, 22, 8.6, 4.6, 8)
    cover = cut(cover, slot)
    hatch = cut(hatch, slot)
hatch = cut(hatch, cylinder(hx + hw / 2 + 0.5, hy, 23.5, 13, 8))
for i in range(12):
    hatch = cut(hatch, box(hx - 23 + i * 4.1, hy + 11, 23.5, 2.65, 28, 7))
cover = finish(cover, "0.46,0.56,0.61")
hatch = finish(hatch, "0.37,0.47,0.53")
write("base", base.rstrip() + " | align(z,min,0)\n")
write("tampa", cover.rstrip() + " | align(z,min,0)\n")
write("portinhola", hatch.rstrip() + " | align(z,min,0)\n")

# The diagonal in plan keeps every key on the same insertion axis.
track_offsets = (-5.75, 5.75)
slope = (division["rear_x"] - division["front_x"]) / body_depth
track_angle = round(-degrees(atan(slope)), 6)


def seam_x(y):
    return division["front_x"] + slope * (y - y_front)


def prism_xz(x_center, outline_points, start, end):
    profile = [(round(x + x_center, 4), z) for x, z in outline_points]
    return f"extrude2d({profile},{-end},{-start}) | rot(90,0,0)"


def key_source(name, allowance):
    key_outline = [(-4.3, -15), (4.3, -15), (9.7, -7.7), (9.7, 6),
                   (6.8, 9), (-6.8, 9), (-9.7, 6), (-9.7, -7.7)]
    key = f"{name} = extrude2d({key_outline},-2,0)"
    key = cut(key, cylinder(0, -11, -1, 4.5, 5))
    for x in track_offsets:
        neck = round(1.58 - allowance, 4)
        crown = round(2.43 - allowance, 4)
        profile = [(-neck - .45, -.48), (neck + .45, -.48), (neck, .18),
                   (crown, 1.65), (-crown, 1.65), (-neck, .18)]
        key = add(key, prism_xz(x, profile, -7.4, 7.4))
    return finish(key, "0.21,0.61,0.62")


def tracks():
    return [(round(seam_x(y), 4), y, track_angle) for y in division["joint_y"]]


def place(feature, x, y, z, angle):
    return f"{feature} | rot(0,0,{angle}) | move({x},{y},{z})"


def add_tracks(part, track_list, z):
    for x, y, angle in track_list:
        for offset in track_offsets:
            channel = [(-1.58, -1), (1.58, -1), (1.58, .06),
                       (2.43, 1.88), (-2.43, 1.88), (-1.58, .06)]
            part = cut(part, place(prism_xz(offset, channel, -11, 8.6), x, y, z, angle))
            entry = box(offset, -18.4, .38, 5.35, 17.2, 3)
            part = cut(part, place(entry, x, y, z, angle))
    return part


def add_lid_gussets(part, track_list, depth):
    for x, y, angle in track_list:
        for sign in (-1, 1):
            root_profile = [(round(sign * a, 3), h)
                            for a, h in [(10.15, .25), (13.6, .25), (11.15, -1.65)]]
            rib = prism_xz(0, root_profile, -9, 8.3)
            part = add(part, place(rib, x, y, depth, angle))
        cap = [(-11.5, 2.72), (11.5, 2.72), (8.9, 3.85), (-8.9, 3.85)]
        part = add(part, place(prism_xz(0, cap, -27.4, 9.3), x, y, depth, angle))
    return part


def halves(surface, source, lower):
    gap = division["joint_clearance"] * sqrt(1 + slope ** 2) / 2
    layout = tracks()
    solid = f"_{surface}_trilhos"
    raw = source.replace(f"{surface} =", f"{solid} =", 1).rstrip()
    if surface == "tampa":
        raw = add_lid_gussets(raw, layout, lower)
    raw = add_tracks(raw, layout, lower) + "\n"
    output = []
    reach = half_x + 14
    front = y_front - 5
    rear = y_back + 5
    for side, direction in (("esquerda", -1), ("direita", 1)):
        name = f"{surface}_{side}"
        outline = [(direction * reach, front), (round(seam_x(front) + direction * gap, 5), front),
                   (round(seam_x(rear) + direction * gap, 5), rear), (direction * reach, rear)]
        if direction > 0:
            outline.reverse()
        clip = f"extrude2d({outline},-5,40)"
        quadrant = f"{name} = {solid} | intersect({clip})\n"
        write(name.replace("_", "-"), raw, quadrant.rstrip() + " | align(z,min,0)\n")
        output.append((quadrant, direction, 0))
    return raw, output


base_source, base_halves = halves("base", base, -reinforcement)
lid_source, lid_halves = halves("tampa", cover, 22)


def hatch_lock(name):
    # The square neck turns freely inside the slot. Print the key on its flat side.
    outline = [(-4, 0), (4, 0), (4, 1.5), (1.5, 1.5), (1.5, 7.4),
               (5.5, 7.4), (5.5, 8.8), (-5.5, 8.8), (-5.5, 7.4),
               (-1.5, 7.4), (-1.5, 1.5), (-4, 1.5)]
    return finish(f"{name} = {prism_xz(0, outline, -1.5, 1.5)}", "0.21,0.61,0.62")


lock = hatch_lock("_trava_portinhola")
write("trava-portinhola", hatch_lock("trava_portinhola").rstrip() + " | rot(90,0,0) | align(z,min,0)\n")
for fit, allowance in division["key_clearances"].items():
    write(f"chave-{FIT_FILE_IDS.get(fit, fit)}", key_source("chave", allowance).rstrip() + " | align(z,min,0)\n")


def placed(parts, height=0, spread=0):
    return [part.rstrip() + f" | move({sx * spread},{sy * spread},{height})\n"
            for part, sx, sy in parts]


def keys(surface, height, offset=0):
    return [
        f"chave_{surface}_{index} = " + place("_chave", x, y, height + offset, angle) + "\n"
        for index, (x, y, angle) in enumerate(tracks(), 1)
    ]


def hatch_locks(offset=0):
    return [
        f"trava_portinhola_{index} = " + place("_trava_portinhola", x, y, 17.7 + extra + offset, 90) + "\n"
        for index, (x, y) in enumerate(lid_config["hatch_locks"], 1)
    ]


key = key_source("_chave", division["key_clearances"]["nominal"])
write("montada", base_source, lid_source, key, lock, *placed(base_halves),
      *panels, *placed(lid_halves, extra), hatch.rstrip() + f" | move(0,0,{extra})\n",
      *keys("base", -reinforcement), *keys("tampa", 22 + extra), *hatch_locks())
write("manutencao", base_source, lid_source, key, lock, *placed(base_halves, spread=7),
      panels[0].rstrip() + " | move(-20,0,8)\n",
      panels[1].rstrip() + " | move(20,0,8)\n",
      *placed(lid_halves, 35 + extra, 11),
      hatch.rstrip() + f" | move(0,0,{62 + extra})\n",
      *keys("base", -reinforcement, -11), *keys("tampa", 22, 25 + extra),
      *hatch_locks(75 + extra),
      reference_parts.rstrip() + "\n")

# 3 mm coupons to test the joint on both sides without printing the halves.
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
sample = power_button(f"amostra = {box(0, 0, 23.5, 44, 34, 3)}", 0, 0)
write("amostra-botao", finish(sample, "0.46,0.56,0.61").rstrip() + " | align(z,min,0)\n")

# Vector mounting template. Check the printed scale before use.
colors = ("#244b7a", "#006d69", "#713900")
cx0, cy0 = half_x + 20, y_back + 20
svg = [
    f'<svg xmlns="http://www.w3.org/2000/svg" width="{2 * cx0}mm" height="{y_back - y_front + 60}mm" '
    f'viewBox="0 0 {2 * cx0} {y_back - y_front + 60}">',
    f'<rect width="{2 * cx0}" height="{y_back - y_front + 60}" fill="white"/>',
    f'<rect x="{cx0 - half_x}" y="{cy0 - y_back}" width="{2 * half_x}" height="{y_back - y_front}" '
    f'fill="none" stroke="#333" stroke-width=".35"/>',
    f'<text x="{cx0}" y="11" text-anchor="middle" font-size="5" font-family="sans-serif">'
    "Positivo Vision R15 • provisional rectangular standoff template • hinge edge at top</text>",
    f'<path d="M14 {y_back - y_front + 50} h100 M14 {y_back - y_front + 48} v4 M114 {y_back - y_front + 48} v4" '
    'stroke="#333" stroke-width=".35"/>',
]
for index, ((group_name, group), color) in enumerate(zip(CONFIG["mounts"].items(), colors)):
    label = group_name.replace("_", " ")
    svg.append(f'<text x="{130 + index * 57}" y="{y_back - y_front + 53}" font-size="4" fill="{color}" '
               f'font-family="sans-serif">{label}</text>')
    for x, y, _, diameter in group["points"]:
        px, py = cx0 + x, cy0 - y
        svg.append(f'<circle cx="{px}" cy="{py}" r="{diameter / 2}" fill="none" stroke="{color}" stroke-width=".4"/>')
        svg.append(f'<path d="M{px-1.5} {py} h3 M{px} {py-1.5} v3" stroke="{color}" stroke-width=".35"/>')
        svg.append(f'<text x="{px+4}" y="{py-2}" font-size="3" fill="{color}" font-family="sans-serif">{x}, {y}</text>')
px, py = cx0 + bx, cy0 - by
svg.append(f'<circle cx="{px}" cy="{py}" r="{button["hole_diameter"] / 2}" fill="none" stroke="#b36b00" stroke-width=".4"/>')
svg.append(f'<text x="{px+5}" y="{py-2}" font-size="3" fill="#b36b00" font-family="sans-serif">button {bx}, {by}</text>')
(OUT / "gabarito-apoios-1-1.svg").write_text("\n".join([*svg, "</svg>", ""]))
