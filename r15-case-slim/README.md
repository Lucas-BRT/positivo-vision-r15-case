# Case para servidor Positivo Vision R15 (sem bateria, `r15-case-slim`)

Variante para usar o Vision R15 (N15EPE) **ligado direto no carregador**, sem bateria, sem tela e sem teclado. Ela deriva de [`r15-case`](../r15-case/README.md) (com bateria) e parte das mesmas medidas, com cinco mudanças:

| | `r15-case` (com bateria) | `r15-case-slim` (sem bateria) |
|---|---|---|
| Planta | retângulo 352 × 228 mm | **L** de 352 × 202 mm (corpo 352 × 148 + aba de 48 mm para a placa auxiliar). Área ≈ 32% menor |
| Bateria | 4 apoios e volume reservado | removida; os 4 apoios e as guias da frente foram retirados |
| Emendas | 4 quadrantes por camada, 8 chaves por camada | **2 metades** por camada, uma emenda reta, **3 chaves** por camada |
| Peças grandes | 8 painéis + 16 chaves | **4 painéis + 6 chaves** |
| Botão de energia | furo Ø12,3 mm em X −137 (posição estimada do original) | **moldura e furo na tampa, à direita do M.2 e da RAM** (X −36, Y +98), para o módulo do botão com o flat dobrado |

## Case montada e vista explodida

| Case montada | Vista explodida |
|---|---|
| ![Case slim montada em vista isométrica](previas/montada.png) | ![Vista explodida com metades, chaves, eletrônica e o flat do botão em laranja](previas/manutencao.png) |
| ![Giro da case montada](previas/montada.gif) | ![Giro da vista explodida](previas/manutencao.gif) |

[Detalhe da chave deslizante](previas/junta-deslizante.png)

- [Modelo montado](modelos/montada.glb) e [vista explodida](modelos/manutencao.glb) para abrir no F3D.
- [STLs](modelos/) e [guia de impressão em mesa de 220 mm](docs/impressao-220.md).
- [Botão de energia, alimentação sem bateria e riscos](docs/sem-bateria.md). **Leia antes de imprimir.**
- [Lista de materiais](docs/lista-de-materiais.md) e [gabarito de apoios em escala 1:1](docs/gabarito-apoios-1-1.svg).
- [Cotas ajustáveis](cad/cotas.json). A base de medidas, a montagem geral e a pesquisa sobre o PETG estão em [`r15-case`](../r15-case/docs/montagem.md) e em [reports](../reports/).

## Como as peças se dividem

A base e a tampa têm duas metades cada, separadas por uma emenda reta em X = +24 mm. O corte passa entre a janela de manutenção e a grelha do cooler, então não atravessa RAM, SSD nem o ventilador. A metade esquerda mede 200 × 148 mm e a direita 152 × 202 mm, ambas dentro de uma mesa de 220 × 220 mm. As chaves de cauda de andorinha são as mesmas da v7 (19,4 × 24 × 3,65 mm, três folgas). Ficam em Y = −3, +38 e +79 mm, com as entradas voltadas para a frente.

## Prévia da versão atual

Para selecionar e mover as peças no navegador: `npm ci --prefix ../visualizador`, depois `node ../visualizador/servidor.mjs r15-case-slim` e abra <http://127.0.0.1:38767/>. Para o F3D, use `./abrir-previa.sh`.

## Gerar os arquivos

Python 3.9+, FFmpeg e o binário Sculta/Forma 0.4.6. O script escreve as fontes Forma em `cad/`, os STLs e GLBs em `modelos/` e atualiza `previas/`.

```bash
FORMA=/caminho/para/forma ./gerar-modelos.sh
```

**Estado:** todos os STLs foram gerados e as malhas passam na checagem de malha fechada do Forma. Não há validação física. As posições dos apoios, dos recortes, do botão, a retirada do cooler e o desempenho térmico precisam de conferência com a peça real, como na variante com bateria.
