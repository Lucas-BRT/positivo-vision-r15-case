"""Acrescenta `tipo` a cada peca de componentes.json e as pecas vistas nas fotos de 12/12.
Rode uma vez; e idempotente."""
import json
from pathlib import Path

caminho = Path(__file__).parent / "componentes.json"
d = json.loads(caminho.read_text())


def tipo(n):
    if n.startswith("fpc") or n.startswith("flat"):
        return "flat"
    if n in ("hdmi", "usb_a_1", "usb_a_2", "usb_c"):
        return "conector_porta"
    if n in ("conector_ventilador", "conector_bateria"):
        return "conector_interno"
    if n.startswith(("wifi", "m2")):
        return "modulo_slot"
    if n.startswith("ram"):
        return "memoria"
    if n.startswith("dissipador"):
        return "dissipador"
    return "componente"


novas = [
    {"nome": "flat_power_fpc", "x": [17.0, 31.0], "y": [-4.0, 13.8], "z": [0, 0.35], "cor": "preto",
     "confianca": "baixa (cabo POWER-FPC, lado 10 DB e lado 30 MB, foto 93B6ABF3)"},
    {"nome": "placa_botao_db", "x": [-2.0, 43.0], "y": [-13.0, -3.5], "z": [-0.8, 0.8], "cor": "pcb",
     "tipo": "modulo_externo", "confianca": "baixa (fora da placa, no lado da dobradica; botao nao visto)"},
    {"nome": "blower_carcaca", "x": [220.0, 288.0], "y": [6.0, 83.0], "z": [0, 10.0], "cor": "preto",
     "tipo": "cooler", "confianca": "baixa (foto 131887A2, com perspectiva)"},
    {"nome": "blower_aletas", "x": [288.0, 296.0], "y": [10.0, 60.0], "z": [0, 9.0], "cor": "metal",
     "tipo": "cooler", "confianca": "baixa"},
    {"nome": "dissipador_tubo_ate_cooler", "x": [229.0, 290.0], "y": [2.0, 11.0], "z": [0, 3.2],
     "cor": "preto", "confianca": "baixa"},
]
existentes = {c["nome"] for c in d["pecas"]}
d["pecas"] += [c for c in novas if c["nome"] not in existentes]
if not any(c["nome"] == "blower_rotor" for c in d["cilindros"]):
    d["cilindros"].append({"nome": "blower_rotor", "x": 254.0, "y": 44.5, "r": 20.0, "z": [10.0, 10.8],
                           "tipo": "cooler", "confianca": "baixa"})
for c in d["pecas"]:
    c.setdefault("tipo", tipo(c["nome"]))
for c in d["cilindros"]:
    c.setdefault("tipo", "fixacao")
d["placa"]["tipo"] = "placa"
d["_tipos"] = {
    "placa": "PCB", "conector_porta": "HDMI/USB soldados na borda",
    "conector_interno": "conectores de cabo internos", "flat": "conectores FPC/FFC e cabos flat",
    "modulo_slot": "M.2 e Wi-Fi", "memoria": "SO-DIMM", "dissipador": "cobre, heatpipe e placa",
    "cooler": "blower e aletas", "componente": "chips e indutores",
    "fixacao": "apoios M.2, parafusos", "modulo_externo": "placa filha ligada por flat",
}
caminho.write_text(json.dumps(d, indent=1, ensure_ascii=False) + "\n")
print(len(d["pecas"]), "pecas")
