"""Gera placa.forma a partir de componentes.json. Y e espelhado (Y_forma = largura - Y_foto)
para o sistema ficar destro: a vista de topo fica igual a foto dos componentes."""
import json
from pathlib import Path

raiz = Path(__file__).parent
dados = json.loads((raiz / "componentes.json").read_text())
largura = dados["placa"]["y"][1]
cores = {
    "pcb": "0.09,0.32,0.29", "metal": "0.72,0.74,0.76", "branco": "0.9,0.9,0.85",
    "azul": "0.25,0.45,0.75", "chip": "0.12,0.12,0.14", "preto": "0.17,0.17,0.19",
    "verde": "0.1,0.5,0.2",
}


def caixa(nome, x, y, z, cor):
    cx, cy, cz = (x[0] + x[1]) / 2, largura - (y[0] + y[1]) / 2, (z[0] + z[1]) / 2
    return (f"{nome} = box({x[1]-x[0]:.2f},{y[1]-y[0]:.2f},{z[1]-z[0]:.2f}) "
            f"| move({cx:.2f},{cy:.2f},{cz:.2f}) | color({cores[cor]})")


linhas = ['units("mm")', "# Placa-mae Vision R15 (N15EPE), medidas estimadas por foto. Ver cad/componentes.json"]
p = dados["placa"]
linhas.append(caixa("placa", p["x"], p["y"], p["z"], "pcb"))
for c in dados["pecas"]:
    linhas.append(caixa(c["nome"], c["x"], c["y"], c["z"], c["cor"]))
for c in dados["cilindros"]:
    h = c["z"][1] - c["z"][0]
    linhas.append(f"{c['nome']} = cyl({c['r']},{h:.2f},axis=z) | move({c['x']},{largura - c['y']:.2f},{(c['z'][0] + c['z'][1]) / 2:.2f}) | color({cores['metal']})")
(raiz / "placa.forma").write_text("\n".join(linhas) + "\n")
print(f"{len(dados['pecas']) + len(dados['cilindros']) + 1} pecas")
