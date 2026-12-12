# Case sem bateria, v3 (`r15-case-slim-v3`)

Refaz a [`r15-case-slim`](../r15-case-slim/README.md) com a eletrônica vinda do modelo real da [placa](../placa/README.md), em vez da aproximação da `referencia-v2`. Três variantes saem do mesmo gerador. Tudo é estimado por foto, **sem validação física**.

## O que mudou em relação à v2

| | v2 (`r15-case-slim`) | v3 |
|---|---|---|
| Eletrônica | caixas aproximadas (`referencia-v2`) | `placa/cad/componentes.json`, por tipo: PCB, **flats** (laranja), conectores de porta, conectores internos, memória, dissipador, cooler |
| Cooler e dissipador | blower em X≈106, CPU em X≈34 | pela foto 131887A2: dissipador logo após a RAM (X≈−10 a +24) e blower em X≈88 |
| Recortes das portas | centros estimados | recentrados nos conectores medidos (HDMI 70,5 · USB-A 49,3 e 28,8 · USB-C 11,3) |
| Janela de manutenção | X −122…+10 | X −133…−9: cobre Wi-Fi, M.2 e RAM |
| Apoios da placa | 4 | 7, sobre os furos vistos na foto e os parafusos do dissipador (confiança baixa) |
| Botão de energia | tampa em X −36, Y +98, flat de ~141 mm | tampa **sobre a placa do botão** (X −141, Y +92). O flat original (POWER-FPC, 10 DB ↔ 30 MB) fica como está |

## Variantes

| Pasta | Diferença | Quando usar |
|---|---|---|
| [`a-padrao`](a-padrao/) | altura extra de 6 mm, grelha circular de Ø60 sobre o blower | ponto de partida |
| [`b-baixa`](b-baixa/) | altura extra de 2 mm (parede de 24 mm). Gasta menos filamento e imprime mais rápido | se a folga acima do cooler (topo ≈ 17,4 mm) se confirmar |
| [`c-ventilada`](c-ventilada/) | grelha de Ø72 e 3 fendas sobre a placa do dissipador | se o teste térmico mostrar calor acumulado |

Cada pasta tem `cad/` (fontes Forma), `modelos/` (STL, GLB) e `previas/`. Para ver no navegador: `node ../visualizador/servidor.mjs r15-case-slim-v3/a-padrao`.

## Como gerar

```bash
FORMA=/caminho/para/forma ./gerar-modelos.sh            # as três
FORMA=/caminho/para/forma RAPIDO=1 ./gerar-modelos.sh b-baixa   # uma, sem GIFs
```

As diferenças entre variantes ficam em [`cad/variantes.json`](cad/variantes.json). As cotas comuns estão em [`cad/cotas.json`](cad/cotas.json).

## O que conferir antes de imprimir

1. **Posição do cooler.** O blower foi estimado numa foto com perspectiva (X≈254 na placa, ±10 mm). A grelha e os 3 apoios do cooler dependem disso. Meça a distância entre a borda das portas e o centro do rotor.
2. **Apoios da placa.** Os furos de fixação não aparecem com nitidez. Confirme com a placa na mão antes de imprimir a base, e dê atenção ao lado de baixo, que não foi fotografado.
3. **Botão.** O modelo assume que a placa pequena no lado da dobradiça (X −168…−123, Y +86…+97) é a do botão e que o botão está no centro dela. O botão em si não aparece nas fotos. Imprima `amostra-botao.stl` e ajuste `tampa.botao` em `cotas.json`.
4. **Exaustão.** O blower acaba em X≈130, a parede direita em 176. O ar sai por fendas na lateral, 45 mm adiante. Faça o teste térmico, em especial na variante `b-baixa`.
5. O resto das incertezas é o mesmo da v2: [sem-bateria.md](../r15-case-slim/docs/sem-bateria.md).
