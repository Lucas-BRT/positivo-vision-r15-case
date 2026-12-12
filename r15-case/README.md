# Case para servidor Positivo Vision R15 (com bateria)

Esta é a variante **com bateria**. Para usar o notebook ligado direto no carregador, veja a variante [`r15-case-slim`](../r15-case-slim/README.md).

Protótipo v7 para reaproveitar o Vision R15 (N15EPE) como servidor sem tela ou teclado. A carcaça prevê a bateria, as duas placas, o SSD, a RAM, o conjunto térmico, os alto-falantes e as antenas originais. Todas as portas têm recortes separados.

## Case montada e vista explodida

| Case montada | Vista explodida |
|---|---|
| ![Case v7 montada em vista isométrica](previas/montada.png) | ![Vista explodida da v7 com os quadrantes, as uniões e a eletrônica](previas/manutencao.png) |
| ![Giro da case montada](previas/montada.gif) | ![Giro da vista explodida](previas/manutencao.gif) |

[Ver detalhe da chave deslizante](previas/junta-deslizante.png) · [Pesquisa sobre geometria e resistência do PETG](../reports/Geometria%20estrutural%20em%20PETG.md)

- [Modelo montado](modelos/montada.glb) e [vista explodida](modelos/manutencao.glb) para abrir no F3D.
- [STLs](modelos/) da v7 e [guia de impressão em mesa de 220 mm](docs/impressao-220.md).
- [Montagem, ferragens e sequência de testes](docs/montagem.md).
- [Lista de materiais, quantidades e medidas](docs/lista-de-materiais.md).
- [Fonte, diagnóstico de desligamento e teste térmico](docs/energia-e-termica.md).
- [Cotas ajustáveis](cad/cotas.json) e [gabarito de apoios em escala 1:1](docs/gabarito-apoios-1-1.svg).
- [Referência da v2](../referencia-v2/r15-v2.md) com a origem das dimensões.

A base e a tampa são divididas em quatro seções cada para caber numa mesa de 220 × 220 mm. As emendas formam encontros em T afastados entre si, com transições diagonais. Dezesseis chaves removíveis de cauda de andorinha prendem as seções. Nervuras triangulares e ressaltos engrossam a região dos trilhos na tampa. A lateral de 209 mm é a peça mais longa. Para confirmar o encaixe no seu PETG, comece pelas amostras e pelas três chaves do [guia de impressão](docs/impressao-220.md).

## Prévia da versão atual

Para selecionar e mover as peças no navegador, instale as dependências uma vez com `npm ci --prefix ../visualizador`, rode `node ../visualizador/servidor.mjs r15-case` e abra <http://127.0.0.1:38767/>. O visor atualiza os GLBs no mesmo endereço quando o CAD é regenerado.

Abra `./abrir-previa.sh` para acompanhar `modelos/montada.glb` no F3D. Sempre que concluir uma revisão do CAD, regenere os modelos no mesmo caminho com `./gerar-modelos.sh` e deixe a versão atual aberta no F3D. O modo `--watch` recarrega o arquivo após uma alteração.

## Gerar os arquivos

Use Python 3.9+, FFmpeg e o binário oficial Sculta/Forma 0.4.6. O script escreve as fontes Forma em `cad/`, os STLs e GLBs em `modelos/` e atualiza os PNGs e GIFs em `previas/` a partir das mesmas cenas do CAD. Ao publicar uma revisão, inclua os arquivos de prévia regenerados no mesmo commit.

```bash
FORMA=/caminho/para/forma ./gerar-modelos.sh
```

**Estado:** os STLs foram reimportados para conferência de malha e os GLBs foram gerados. As posições dos apoios, as roscas originais, os recortes, a posição do botão e o desempenho térmico ainda precisam de conferência física. O modelo usa a disposição observada nas fotos e a escala aproximada de um M.2 2280.
