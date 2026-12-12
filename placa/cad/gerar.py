"""Gera placa.forma a partir de componentes.json. Y e espelhado (Y_forma = largura - Y_foto)
para o sistema ficar destro: a vista de topo fica igual a foto dos componentes.
Cada peca tem um `tipo` e a cor segue o tipo, para separar a PCB dos flats e dos conectores."""
import json
from pathlib import Path

raiz = Path(__file__).parent
dados = json.loads((raiz / "componentes.json").read_text())
largura = dados["placa"]["y"][1]
cores = {
    "placa": "0.09,0.32,0.29", "flat": "0.95,0.55,0.12", "conector_porta": "0.72,0.74,0.76",
    "conector_interno": "0.9,0.9,0.85", "modulo_slot": "0.25,0.45,0.75", "memoria": "0.1,0.5,0.2",
    "dissipador": "0.55,0.33,0.2", "cooler": "0.17,0.17,0.19", "componente": "0.12,0.12,0.14",
    "fixacao": "0.85,0.78,0.3", "modulo_externo": "0.1,0.4,0.35",
}


def caixa(nome, x, y, z, tipo):
    cx, cy, cz = (x[0] + x[1]) / 2, largura - (y[0] + y[1]) / 2, (z[0] + z[1]) / 2
    return (f"{nome} = box({x[1]-x[0]:.2f},{y[1]-y[0]:.2f},{z[1]-z[0]:.2f}) "
            f"| move({cx:.2f},{cy:.2f},{cz:.2f}) | color({cores[tipo]})")


linhas = ['units("mm")', "# Placa-mae Vision R15 (N15EPE), medidas estimadas por foto. Ver cad/componentes.json"]
p = dados["placa"]
linhas.append(caixa("placa", p["x"], p["y"], p["z"], "placa"))
for c in dados["pecas"]:
    linhas.append(caixa(c["nome"], c["x"], c["y"], c["z"], c["tipo"]))
for c in dados["cilindros"]:
    h = c["z"][1] - c["z"][0]
    linhas.append(f"{c['nome']} = cyl({c['r']},{h:.2f},axis=z) | move({c['x']},{largura - c['y']:.2f},"
                  f"{(c['z'][0] + c['z'][1]) / 2:.2f}) | color({cores[c['tipo']]})")
(raiz / "placa.forma").write_text("\n".join(linhas) + "\n")
print(f"{len(dados['pecas']) + len(dados['cilindros']) + 1} pecas")
