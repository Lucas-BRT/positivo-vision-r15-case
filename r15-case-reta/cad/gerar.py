"""Gera as fontes Sculta da case retangular sem bateria (reta).

Uso: python3 cad/gerar.py <variante>. Le cad/cotas.json e aplica por cima as diferencas de
cad/variantes.json. So a placa-mae, o cooler e a placa do botao entram (fotos de 12/12), sem
a placa auxiliar. A eletronica vem de ../placa/cad/componentes.json, separada por tipo.
Saida em <variante>/cad e <variante>/modelos.
"""
import json
import re
import sys
from math import sqrt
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


insert = CONFIG["inserto_m3"]
tampa = CONFIG["tampa"]
button = tampa["botao"]
extra = CONFIG["altura_extra"]
division = CONFIG["divisao"]
reinforcement = division["reforco_fundo"]
feet = CONFIG["pes"]
outline = CONFIG["contorno"]
sides = CONFIG["laterais"]
wall_height = 22 + extra
half_x = outline["x"]
y_back = outline["y_tras"]
y_front = outline["y_frente"]
wall = 2.5
wall_x = half_x - 1  # centro do recorte da parede lateral

# Eletronica: placa real em coordenadas da case. X = X da placa - 144,85 (centra o conjunto),
# Y = largura - Y da foto + 0,5, face de cima da placa em Z = 7,4.
OX, OY, OZ = -144.85, 0.5, 7.4
BOARD_W = BOARD["placa"]["y"][1]
TYPE_COLORS = {
    "placa": "0.09,0.32,0.29", "flat": "0.95,0.55,0.12", "conector_porta": "0.72,0.74,0.76",
    "conector_interno": "0.9,0.9,0.85", "modulo_slot": "0.25,0.45,0.75", "memoria": "0.1,0.5,0.2",
    "dissipador": "0.55,0.33,0.2", "cooler": "0.17,0.17,0.19", "componente": "0.12,0.12,0.14",
    "fixacao": "0.85,0.78,0.3", "modulo_externo": "0.1,0.4,0.35",
}


def board_y(y):
    return BOARD_W - y + OY


def board_part(name, x, y, z, kind):
    cx, cz = (x[0] + x[1]) / 2 + OX, (z[0] + z[1]) / 2 + OZ
    cy = board_y((y[0] + y[1]) / 2)
    return (f"pcb_{name} = box({x[1] - x[0]:.2f},{y[1] - y[0]:.2f},{z[1] - z[0]:.2f}) "
            f"| move({cx:.2f},{cy:.2f},{cz:.2f}) | color({TYPE_COLORS[kind]})")


electronics = [board_part("placa", BOARD["placa"]["x"], BOARD["placa"]["y"], BOARD["placa"]["z"], "placa")]
electronics += [board_part(c["nome"], c["x"], c["y"], c["z"], c["tipo"]) for c in BOARD["pecas"]]
for c in BOARD["cilindros"]:
    electronics.append(
        f"pcb_{c['nome']} = cyl({c['r']},{c['z'][1] - c['z'][0]:.2f},axis=z) "
        f"| move({c['x'] + OX:.2f},{board_y(c['y']):.2f},{(c['z'][0] + c['z'][1]) / 2 + OZ:.2f}) "
        f"| color({TYPE_COLORS[c['tipo']]})")
reference_parts = "\n".join(electronics) + "\n"


def port_cuts(sign):
    """Recortes dos conectores de porta (lado esquerdo) em coordenadas medidas na placa."""
    x = sign * wall_x
    z = round(OZ + 3.3, 2)
    ports = {}
    for c in BOARD["pecas"]:
        if c["tipo"] == "conector_porta":
            ports[c["nome"]] = (board_y((c["y"][0] + c["y"][1]) / 2),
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
    """Fendas de exaustao na lateral direita, alinhadas as aletas do blower."""
    cfg = CONFIG["exaustao"]
    return [f"  | cut(box(11,3.05,12) | bevel(vertical,1.1,4) | rot(0,90,0) "
            f"| move({sign * wall_x},{round(cfg['y0'] + i * cfg['passo'], 3)},12))"
            for i in range(cfg["quantidade"])]


# Corpo retangular. A tampa e 0,4 mm menor que a base em cada lado.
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
for x, y in feet["pontos"]:
    depth = feet["profundidade"]
    base = cut(base, cylinder(x, y, -reinforcement + (depth - 1) / 2, feet["diametro_rebaixo"], depth + 1))

side_cfg = {-1: sides["esquerda"], 1: sides["direita"]}
for sign in (-1, 1):
    cfg = side_cfg[sign]
    cut_len = cfg["corte_y1"] - cfg["corte_y0"]
    cut_cy = (cfg["corte_y1"] + cfg["corte_y0"]) / 2
    base = cut(base, box(sign * wall_x, cut_cy, 17 + extra / 2, 15, cut_len, 26 + extra))
    for y in cfg["parafusos_y"]:
        base = add(base, box(sign * (half_x - 2.5), y, 9, 4, 8, 13))
        base = cut(base, cylinder(sign * (half_x - 1.5), y, 11.5, insert["furo"], 5.2, "x"))
for x, y in tampa["postes"]:
    base = add(base, cylinder(x, y, 11.8 + extra / 2, 10.4, 20.4 + extra))
    base = cut(base, cylinder(x, y, 21 + extra, insert["furo"], 8.0))

# Apoios perfurados a partir de uma unica face. As cotas vem das fotos e sao ajustaveis.
for group in CONFIG["pontos_de_apoio"].values():
    for x, y, top, diameter in group["pontos"]:
        height = top - 2.1
        base = add(base, cylinder(x, y, 2.1 + height / 2, diameter, height))
        pilot_depth = min(top - 2.8, group["profundidade_piloto"])
        base = cut(base, cylinder(x, y, top + 0.5 - pilot_depth / 2,
                                 group["diametro_piloto"], pilot_depth + 1))
base = finish(base, "0.18,0.24,0.31")

panels = []
for sign, name, cuts in ((-1, "lateral-portas", port_cuts(-1)), (1, "lateral-exaustao", exhaust_cuts(1))):
    cfg = side_cfg[sign]
    length = cfg["y1"] - cfg["y0"]
    center = (cfg["y1"] + cfg["y0"]) / 2
    panel = (f"lateral = box(3,{length},{18 + extra}) | bevel(vertical,1.3,3) "
             f"| move({sign * (half_x + 1.75)},{center},{13 + extra / 2})")
    panel += "\n" + "\n".join(cuts)
    for y in cfg["parafusos_y"]:
        panel = cut(panel, cylinder(sign * (half_x + 1.75), y, 11.5, 3.4, 8, "x"))
    panel = finish(panel, "0.27,0.34,0.41")
    panels.append(panel.replace("lateral =", f"P_{name.replace('-', '_')} =", 1))
    # Achata a face traseira na mesa. Os recortes ficam verticais em uso.
    write(name, panel.rstrip() + " | rot(0,90,0) | align(z,min,0)\n")


def power_button(part, bx, by):
    """Furo, moldura e saida do flat do botao de energia na face inferior da tampa."""
    frame_w, frame_d, frame_h = button["moldura"]
    cavity_w, cavity_d = button["cavidade"]
    bottom = 22 - frame_h - 0.5  # abre a cavidade por baixo
    top = 22.6  # rebaixo de 0,6 mm na tampa, que mantem 2,4 mm ao redor do furo
    part = add(part, box(bx, by, 22 - frame_h / 2, frame_w, frame_d, frame_h))
    part = cut(part, box(bx, by, (bottom + top) / 2, cavity_w, cavity_d, top - bottom))
    # O flat sai pela parede voltada para a placa (lado -Y), sem tocar na face da tampa.
    slot_top = 21.2
    part = cut(part, box(bx, by - frame_d / 2 + 1, (bottom + slot_top) / 2,
                         button["saida_flat"], 6, slot_top - bottom))
    return cut(part, cylinder(bx, by, 23.5, button["furo"], 10))


lid_w = body_w - 0.8
lid_depth = body_depth - 0.8
cover = f"tampa = box({lid_w},{lid_depth},3) | bevel(vertical,9,8) | bevel(top_rim,1.2,3) | move(0,{body_cy},23.5)"
hx, hy, hw, hd = tampa["janela"]
cover = cut(cover, box(hx, hy, 23.5, hw, hd, 7))
# Respiro sobre o blower e, na variante ventilada, fendas sobre a placa do dissipador.
vent = CONFIG["ventilacao"]
radius = vent["raio"]
for i in range(-int(radius // 4.1), int(radius // 4.1) + 1):
    half = round(sqrt(radius ** 2 - (i * 4.1) ** 2), 2)
    for sign in (-1, 1):
        y = vent["y"] + sign * (half + 1.2) / 2
        cover = cut(cover, box(round(vent["x"] + i * 4.1, 2), y, 23.5, 2.75, half - 1.2, 8))
for sx in vent.get("dissipador_x", []):
    cover = cut(cover, box(sx, vent["dissipador_y"], 23.5, 2.75, vent["dissipador_comp"], 8))
for x, y in tampa["postes"]:
    cover = cut(cover, cylinder(x, y, 23.5, 3.4, 8))
    cover = cut(cover, cylinder(x, y, 25.1, 6.5, 2.3))
cover = power_button(cover, button["x"], button["y"])
# Ressaltos segmentados que centram a tampa dentro das paredes.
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
for x, y in tampa["parafusos_portinhola"]:
    cover = add(cover, cylinder(x, y, 20, 10, 4))
    cover = cut(cover, cylinder(x, y, 21.2, insert["furo"], 3.8))
    hatch = cut(hatch, cylinder(x, y, 23.5, 3.4, 8))
    hatch = cut(hatch, cylinder(x, y, 25.1, 6.5, 2.3))
hatch = cut(hatch, cylinder(hx + hw / 2 + 0.5, hy, 23.5, 13, 8))
for i in range(12):
    hatch = cut(hatch, box(hx - 23 + i * 4.1, hy + 11, 23.5, 2.65, 28, 7))
cover = finish(cover, "0.46,0.56,0.61")
hatch = finish(hatch, "0.37,0.47,0.53")
write("base", base.rstrip() + " | align(z,min,0)\n")
write("tampa", cover.rstrip() + " | align(z,min,0)\n")
write("portinhola", hatch.rstrip() + " | align(z,min,0)\n")

# Uma unica emenda reta em X = divisao.x. As chaves ficam escalonadas ao longo dela.
track_offsets = (-5.75, 5.75)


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
    return [(division["x"], y, 0) for y in division["unioes_y"]]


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
    gap = division["folga_junta"] / 2
    seam = division["x"]
    layout = tracks()
    solid = f"_{surface}_trilhos"
    raw = source.replace(f"{surface} =", f"{solid} =", 1).rstrip()
    if surface == "tampa":
        raw = add_lid_gussets(raw, layout, lower)
    raw = add_tracks(raw, layout, lower) + "\n"
    output = []
    reach = half_x + 14
    for side, x0, x1, direction in (("esquerda", -reach, seam - gap, -1),
                                    ("direita", seam + gap, reach, 1)):
        name = f"{surface}_{side}"
        clip = box((x0 + x1) / 2, 0, 15, x1 - x0, 250, 40)
        quadrant = f"{name} = {solid} | intersect({clip})\n"
        write(name.replace("_", "-"), raw, quadrant.rstrip() + " | align(z,min,0)\n")
        output.append((quadrant, direction, 0))
    return raw, output


base_source, base_halves = halves("base", base, -reinforcement)
lid_source, lid_halves = halves("tampa", cover, 22)
for fit, allowance in division["folgas_chave"].items():
    write(f"chave-{fit}", key_source("chave", allowance).rstrip() + " | align(z,min,0)\n")


def placed(parts, height=0, spread=0):
    return [part.rstrip() + f" | move({sx * spread},{sy * spread},{height})\n"
            for part, sx, sy in parts]


def keys(surface, height, offset=0):
    return [
        f"chave_{surface}_{index} = " + place("_chave", x, y, height + offset, angle) + "\n"
        for index, (x, y, angle) in enumerate(tracks(), 1)
    ]


bx, by = button["x"], button["y"]
key = key_source("_chave", division["folgas_chave"]["nominal"])
write("montada", base_source, lid_source, key, *placed(base_halves),
      *panels, *placed(lid_halves, extra), hatch.rstrip() + f" | move(0,0,{extra})\n",
      *keys("base", -reinforcement), *keys("tampa", 22 + extra))
write("manutencao", base_source, lid_source, key, *placed(base_halves, spread=7),
      panels[0].rstrip() + " | move(-20,0,8)\n",
      panels[1].rstrip() + " | move(20,0,8)\n",
      *placed(lid_halves, 35 + extra, 11),
      hatch.rstrip() + f" | move(0,0,{62 + extra})\n",
      *keys("base", -reinforcement, -11), *keys("tampa", 22, 25 + extra),
      reference_parts.rstrip() + "\n")

# Cupons de 3 mm para testar a junta em ambas as faces sem imprimir as metades.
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
                                   cylinder(0, 0, 5.2, insert["furo"], 6)), "0.46,0.56,0.61"))
sample = power_button(f"amostra = {box(0, 0, 23.5, 44, 34, 3)}", 0, 0)
write("amostra-botao", finish(sample, "0.46,0.56,0.61").rstrip() + " | align(z,min,0)\n")

# Gabarito vetorial com as coordenadas do CAD. Confira a escala antes de usar.
colors = ("#244b7a", "#006d69", "#713900")
cx0, cy0 = half_x + 20, y_back + 20
svg = [
    f'<svg xmlns="http://www.w3.org/2000/svg" width="{2 * cx0}mm" height="{y_back - y_front + 60}mm" '
    f'viewBox="0 0 {2 * cx0} {y_back - y_front + 60}">',
    f'<rect width="{2 * cx0}" height="{y_back - y_front + 60}" fill="white"/>',
    f'<rect x="{cx0 - half_x}" y="{cy0 - y_back}" width="{2 * half_x}" height="{y_back - y_front}" '
    f'fill="none" stroke="#333" stroke-width=".35"/>',
    f'<text x="{cx0}" y="11" text-anchor="middle" font-size="5" font-family="sans-serif">'
    "Positivo Vision R15 • gabarito provisório (retangular, sem bateria) • lado das dobradiças em cima</text>",
    f'<path d="M14 {y_back - y_front + 50} h100 M14 {y_back - y_front + 48} v4 M114 {y_back - y_front + 48} v4" '
    'stroke="#333" stroke-width=".35"/>',
]
for index, ((group_name, group), color) in enumerate(zip(CONFIG["pontos_de_apoio"].items(), colors)):
    label = group_name.replace("_", " ")
    svg.append(f'<text x="{130 + index * 57}" y="{y_back - y_front + 53}" font-size="4" fill="{color}" '
               f'font-family="sans-serif">{label}</text>')
    for x, y, _, diameter in group["pontos"]:
        px, py = cx0 + x, cy0 - y
        svg.append(f'<circle cx="{px}" cy="{py}" r="{diameter / 2}" fill="none" stroke="{color}" stroke-width=".4"/>')
        svg.append(f'<path d="M{px-1.5} {py} h3 M{px} {py-1.5} v3" stroke="{color}" stroke-width=".35"/>')
        svg.append(f'<text x="{px+4}" y="{py-2}" font-size="3" fill="{color}" font-family="sans-serif">{x}, {y}</text>')
px, py = cx0 + bx, cy0 - by
svg.append(f'<circle cx="{px}" cy="{py}" r="{button["furo"] / 2}" fill="none" stroke="#b36b00" stroke-width=".4"/>')
svg.append(f'<text x="{px+5}" y="{py-2}" font-size="3" fill="#b36b00" font-family="sans-serif">botão {bx}, {by}</text>')
(OUT / "gabarito-apoios-1-1.svg").write_text("\n".join([*svg, "</svg>", ""]))
