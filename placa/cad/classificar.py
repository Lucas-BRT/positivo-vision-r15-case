"""Classify components and add parts identified in the December 12 reference photos."""
import json
from pathlib import Path

data_path = Path(__file__).parent / "componentes.json"
d = json.loads(data_path.read_text())


def classify(n):
    if n.startswith("fpc") or n.startswith("flat"):
        return "flat"
    if n in ("hdmi", "usb_a_1", "usb_a_2", "usb_c"):
        return "external_port"
    if n in ("conector_ventilador", "conector_bateria"):
        return "internal_connector"
    if n.startswith(("wifi", "m2")):
        return "slot_module"
    if n.startswith("ram"):
        return "memory"
    if n.startswith("dissipador"):
        return "heatsink"
    return "component"


new_parts = [
    {"name": "flat_power_fpc", "x": [17.0, 31.0], "y": [-4.0, 13.8], "z": [0, 0.35], "color": "black",
     "confidence": "low (POWER-FPC ribbon, 10-pin DB side and 30-pin MB side, photo 93B6ABF3)"},
    {"name": "placa_botao_db", "x": [-2.0, 43.0], "y": [-13.0, -3.5], "z": [-0.8, 0.8], "color": "pcb",
     "type": "daughterboard", "confidence": "low (off the mainboard on the hinge side, actual switch hidden)"},
    {"name": "blower_carcaca", "x": [220.0, 288.0], "y": [6.0, 83.0], "z": [0, 10.0], "color": "black",
     "type": "blower", "confidence": "low (photo 131887A2 has perspective distortion)"},
    {"name": "blower_aletas", "x": [288.0, 296.0], "y": [10.0, 60.0], "z": [0, 9.0], "color": "metal",
     "type": "blower", "confidence": "low"},
    {"name": "dissipador_tubo_ate_cooler", "x": [229.0, 290.0], "y": [2.0, 11.0], "z": [0, 3.2],
     "color": "black", "confidence": "low"},
]
existing_names = {c["name"] for c in d["parts"]}
d["parts"] += [c for c in new_parts if c["name"] not in existing_names]
if not any(c["name"] == "blower_rotor" for c in d["cylinders"]):
    d["cylinders"].append({"name": "blower_rotor", "x": 254.0, "y": 44.5, "r": 20.0, "z": [10.0, 10.8],
                           "type": "blower", "confidence": "low"})
for c in d["parts"]:
    c.setdefault("type", classify(c["name"]))
for c in d["cylinders"]:
    c.setdefault("type", "mounting_hardware")
d["motherboard"]["type"] = "motherboard"
d["_types"] = {
    "motherboard": "PCB", "external_port": "HDMI and USB ports soldered to the board edge",
    "internal_connector": "Internal cable connectors", "flat": "FPC/FFC connectors and ribbon cables",
    "slot_module": "M.2 and Wi-Fi", "memory": "SO-DIMM", "heatsink": "Copper, heat pipe, and plate",
    "blower": "Blower and fins", "component": "Chips and inductors",
    "mounting_hardware": "M.2 standoffs and screws", "daughterboard": "Daughterboard connected by a ribbon cable",
}
data_path.write_text(json.dumps(d, indent=1, ensure_ascii=False) + "\n")
print(len(d["parts"]), "parts")
