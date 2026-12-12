"""Generate placa.forma from componentes.json with an inverted photo Y axis."""
import json
from pathlib import Path

root = Path(__file__).parent
data = json.loads((root / "componentes.json").read_text())
board_width = data["motherboard"]["y"][1]
type_colors = {
    "motherboard": "0.09,0.32,0.29", "flat": "0.95,0.55,0.12", "external_port": "0.72,0.74,0.76",
    "internal_connector": "0.9,0.9,0.85", "slot_module": "0.25,0.45,0.75", "memory": "0.1,0.5,0.2",
    "heatsink": "0.55,0.33,0.2", "blower": "0.17,0.17,0.19", "component": "0.12,0.12,0.14",
    "mounting_hardware": "0.85,0.78,0.3", "daughterboard": "0.1,0.4,0.35",
}


def box_part(name, x, y, z, kind):
    cx, cy, cz = (x[0] + x[1]) / 2, board_width - (y[0] + y[1]) / 2, (z[0] + z[1]) / 2
    return (f"{name} = box({x[1]-x[0]:.2f},{y[1]-y[0]:.2f},{z[1]-z[0]:.2f}) "
            f"| move({cx:.2f},{cy:.2f},{cz:.2f}) | color({type_colors[kind]})")


lines = ['units("mm")', "# Vision R15 motherboard (N15EPE), estimated from photos. See cad/componentes.json"]
p = data["motherboard"]
lines.append(box_part("placa", p["x"], p["y"], p["z"], "motherboard"))
for c in data["parts"]:
    lines.append(box_part(c["name"], c["x"], c["y"], c["z"], c["type"]))
for c in data["cylinders"]:
    h = c["z"][1] - c["z"][0]
    lines.append(f"{c['name']} = cyl({c['r']},{h:.2f},axis=z) | move({c['x']},{board_width - c['y']:.2f},"
                  f"{(c['z'][0] + c['z'][1]) / 2:.2f}) | color({type_colors[c['type']]})")
(root / "placa.forma").write_text("\n".join(lines) + "\n")
print(f"{len(data['parts']) + len(data['cylinders']) + 1} parts")
