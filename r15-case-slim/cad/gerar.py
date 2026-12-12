"""Gera as fontes Sculta da variante sem bateria a partir de cad/cotas.json.

Diferenças em relação a r15-case: sem bateria, contorno em L, base e tampa
divididas em duas metades por uma única emenda reta, botão de energia na tampa.
"""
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


# A geometria dos recortes de porta e das peças eletrônicas vem da referência v2.
baseline = (ROOT.parent / "referencia-v2/r15-v2-interno.forma").read_text()
base_original, reference_parts = baseline.split("\nbateria = ", 1)
reference_parts = reference_parts.split("\n", 1)[1]  # descarta o volume da bateria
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
button = tampa["botao"]
extra = CONFIG["altura_extra"]
division = CONFIG["divisao"]
reinforcement = division["reforco_fundo"]
feet = CONFIG["pes"]
outline = CONFIG["contorno"]
sides = CONFIG["laterais"]
wall_height = 22 + extra
half_x = outline["x"]  # 176
y_back = outline["y_tras"]
y_front = outline["corpo_y_frente"]
lobe_x = outline["lobo_x_esq"]
lobe_front = outline["lobo_y_frente"]
LOBE_OVERLAP = 14
wall = 2.5

# Corpo e lobo (aba da placa auxiliar) como dois prismas arredondados unidos.
body_depth = y_back - y_front
body_cy = (y_back + y_front) / 2
body_w = 2 * half_x
lobe_w = half_x - lobe_x
lobe_back = y_front + LOBE_OVERLAP  # o lobo entra no corpo para a união ficar sólida
lobe_depth = lobe_back - lobe_front
lobe_cx = (half_x + lobe_x) / 2
lobe_cy = (lobe_front + lobe_back) / 2
zc = (wall_height - reinforcement) / 2
ext_height = wall_height + reinforcement
int_height = 25 + extra
int_zc = 15 + extra / 2
inner_lobe_back = y_front + wall + 6.5
inner_lobe_front = lobe_front + wall
inner_lobe_depth = inner_lobe_back - inner_lobe_front
inner_lobe_cy = (inner_lobe_back + inner_lobe_front) / 2
base = f"""_ext_c = box({body_w},{body_depth},{ext_height}) | bevel(vertical,9,8) | bevel(bottom_rim,1.5,3) | move(0,{body_cy},{zc})
_ext_l = box({lobe_w},{lobe_depth},{ext_height}) | bevel(vertical,4,6) | bevel(bottom_rim,1.5,3) | move({lobe_cx},{lobe_cy},{zc})
_ext = _ext_c | add(_ext_l)
_int_c = box({body_w - 2 * wall},{body_depth - 2 * wall},{int_height}) | bevel(vertical,6.5,8) | move(0,{body_cy},{int_zc})
_int_l = box({lobe_w - 2 * wall},{inner_lobe_depth},{int_height}) | bevel(vertical,3,6) | move({lobe_cx},{inner_lobe_cy},{int_zc})
_int = _int_c | add(_int_l)
base = _ext | cut(_int)"""
for x, y in feet["pontos"]:
    depth = feet["profundidade"]
    base = cut(base, cylinder(x, y, -reinforcement + (depth - 1) / 2,
                              feet["diametro_rebaixo"], depth + 1))

side_cfg = {-1: sides["esquerda"], 1: sides["direita"]}
for sign in (-1, 1):
    cfg = side_cfg[sign]
    cut_len = cfg["corte_y1"] - cfg["corte_y0"]
    cut_cy = (cfg["corte_y1"] + cfg["corte_y0"]) / 2
    base = cut(base, box(sign * 175, cut_cy, 17 + extra / 2, 15, cut_len, 26 + extra))
    for y in cfg["parafusos_y"]:
        base = add(base, box(sign * 173.5, y, 9, 4, 8, 13))
        base = cut(base, cylinder(sign * 174.5, y, 11.5, insert["furo"], 5.2, "x"))
for x, y in tampa["postes"]:
    base = add(base, cylinder(x, y, 11.8 + extra / 2, 10.4, 20.4 + extra))
    base = cut(base, cylinder(x, y, 21 + extra, insert["furo"], 8.0))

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
    cfg = side_cfg[sign]
    length = cfg["y1"] - cfg["y0"]
    center = (cfg["y1"] + cfg["y0"]) / 2
    panel = (f"lateral = box(3,{length},{18 + extra}) | bevel(vertical,1.3,3) "
             f"| move({sign * 177.75},{center},{13 + extra / 2})")
    panel += "\n" + "\n".join(port_cuts)
    for y in cfg["parafusos_y"]:
        panel = cut(panel, cylinder(sign * 177.75, y, 11.5, 3.4, 8, "x"))
    panel = finish(panel, "0.27,0.34,0.41")
    emitted = f"P_{'hdmi' if sign < 0 else 'energia'}"
    panels.append(panel.replace("lateral =", f"{emitted} =", 1))
    # Achata a face traseira na mesa. Os recortes de porta ficam verticais em uso.
    print_panel = panel.rstrip() + " | rot(0,90,0) | align(z,min,0)\n"
    write(name, print_panel)


def power_button(part, bx, by):
    """Furo, moldura e saída do flat do botão de energia na face inferior da tampa."""
    frame_w, frame_d, frame_h = button["moldura"]
    cavity_w, cavity_d = button["cavidade"]
    bottom = 22 - frame_h - 0.5  # abre a cavidade por baixo
    top = 22.6  # rebaixo de 0,6 mm na tampa, que mantém 2,4 mm ao redor do furo
    part = add(part, box(bx, by, 22 - frame_h / 2, frame_w, frame_d, frame_h))
    part = cut(part, box(bx, by, (bottom + top) / 2, cavity_w, cavity_d, top - bottom))
    # O flat sai pela parede voltada para a placa (lado -Y), sem tocar na face da tampa.
    slot_top = 21.2
    part = cut(part, box(bx, by - frame_d / 2 + 1, (bottom + slot_top) / 2,
                         button["saida_flat"], 6, slot_top - bottom))
    return cut(part, cylinder(bx, by, 23.5, button["furo"], 10))


# Tampa em L: corpo + lobo, 0,4 mm menor que a base em cada lado.
lid_w = body_w - 0.8
lid_body_depth = body_depth - 0.8
lid_lobe_w = lobe_w - 0.8
lid_lobe_front = lobe_front + 0.4
lid_lobe_depth = lobe_back - lid_lobe_front
lid_lobe_cy = (lid_lobe_front + lobe_back) / 2
cover = f"""_tc = box({lid_w},{lid_body_depth},3) | bevel(vertical,9,8) | bevel(top_rim,1.2,3) | move(0,{body_cy},23.5)
_tl = box({lid_lobe_w},{lid_lobe_depth},3) | bevel(vertical,4,6) | bevel(top_rim,1.2,3) | move({lobe_cx},{lid_lobe_cy},23.5)
tampa = _tc | add(_tl)"""
hx, hy, hw, hd = tampa["janela"]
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
for x, y in tampa["postes"]:
    cover = cut(cover, cylinder(x, y, 23.5, 3.4, 8))
    cover = cut(cover, cylinder(x, y, 25.1, 6.5, 2.3))
cover = power_button(cover, button["x"], button["y"])
# Ressaltos segmentados que centram a tampa dentro das paredes.
inner_front = y_front + wall
ridges = (
    (0, y_back - 3.3, 120, 1.1),  # traseiro, como em r15-case
    (-8.75, inner_front + 0.8, 257.5, 1.1),  # frente do corpo
    (lobe_cx, lobe_front + wall + 0.8, 36, 1.1),  # frente do lobo
    (lobe_x + wall + 0.8, -60, 1.1, 36),  # face esquerda do lobo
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
    hatch = cut(hatch, box(-79 + i * 4.1, 49, 23.5, 2.65, 28, 7))
cover = finish(cover, "0.46,0.56,0.61")
hatch = finish(hatch, "0.37,0.47,0.53")
write("base", base.rstrip() + " | align(z,min,0)\n")
write("tampa", cover.rstrip() + " | align(z,min,0)\n")
write("portinhola", hatch.rstrip() + " | align(z,min,0)\n")

# Uma única emenda reta em X = divisao.x. As chaves ficam escalonadas ao longo dela.
track_offsets = (-5.75, 5.75)


def prism_xz(x_center, outline_points, start, end):
    profile = [(round(x + x_center, 4), z) for x, z in outline_points]
    return f"extrude2d({profile},{-end},{-start}) | rot(90,0,0)"


def key_source(name, allowance):
    # O contorno alarga sob as nervuras e afunila perto da pega e da ponta.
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
    # Dois reforços triangulares nos flancos. A região de entrada continua aberta.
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
    for side, x0, x1, direction in (("esquerda", -190, seam - gap, -1),
                                    ("direita", seam + gap, 190, 1)):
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


# Visualização do trajeto do flat do botão, da conexão FP-CONN até a tampa.
fx, fy = button["flat_origem"]
bx, by = button["x"], button["y"]
flat_path = [(fx, fy, 8), (fx, fy + 6, 22.5), (bx + 8, by - 14, 22.5), (bx, by - 9, 22.5), (bx, by - 9, 25)]
flat_length = sum(sqrt(sum((a - b) ** 2 for a, b in zip(p, q)))
                  for p, q in zip(flat_path, flat_path[1:]))
button_visual = f"flat_botao = tube({flat_path},r=1.0) | color(.9,.55,.1)\n"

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
      reference_parts.rstrip() + "\n", button_visual)
(ROOT / "docs").mkdir(exist_ok=True)
(CAD / "percurso-flat.txt").write_text(f"{flat_length:.0f}\n")

# Cupões de 3 mm para testar a junta em ambas as faces sem imprimir as metades.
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
# Amostra do botão: placa de 3 mm com furo, moldura e saída do flat, para testar o módulo real.
sample = power_button(f"amostra = {box(0, 0, 23.5, 44, 34, 3)}", 0, 0)
write("amostra-botao", finish(sample, "0.46,0.56,0.61").rstrip() + " | align(z,min,0)\n")

# Gabarito vetorial com as coordenadas do CAD. O usuário confere a escala antes de usar.
colors = ("#244b7a", "#006d69", "#713900")
outline_points = [(-half_x, y_front), (lobe_x, y_front), (lobe_x, lobe_front), (half_x, lobe_front),
                  (half_x, y_back), (-half_x, y_back)]
path = " ".join(f"{'M' if i == 0 else 'L'}{190 + x} {130 - y}" for i, (x, y) in enumerate(outline_points))
svg = [
    '<svg xmlns="http://www.w3.org/2000/svg" width="380mm" height="260mm" viewBox="0 0 380 260">',
    '<rect width="380" height="260" fill="white"/>',
    f'<path d="{path} Z" fill="none" stroke="#333" stroke-width=".35"/>',
    '<text x="190" y="11" text-anchor="middle" font-size="5" font-family="sans-serif">Positivo Vision R15 • gabarito provisório (sem bateria) • lado das dobradiças em cima</text>',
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
px, py = 190 + bx, 130 - by
svg.append(f'<circle cx="{px}" cy="{py}" r="{button["furo"] / 2}" fill="none" stroke="#b36b00" stroke-width=".4"/>')
svg.append(f'<text x="{px+5}" y="{py-2}" font-size="3" fill="#b36b00" font-family="sans-serif">botão {bx}, {by}</text>')
(ROOT / "docs/gabarito-apoios-1-1.svg").write_text("\n".join([*svg, "</svg>", ""]))
