# Case para servidor Positivo Vision R15

Protótipo v5 para reaproveitar o Vision R15 (N15EPE) como servidor sem tela ou teclado. A carcaça prevê a bateria, as duas placas, o SSD, a RAM, o conjunto térmico, os alto-falantes e as antenas originais. Todas as portas têm recortes separados.

## Case montada e vista explodida

| Case montada | Vista explodida |
|---|---|
| ![Case v5 montada em vista isométrica](previas/montada.png) | ![Vista explodida da v5 com os quadrantes, as uniões e a eletrônica](previas/manutencao.png) |
| ![Giro da case montada](previas/montada.gif) | ![Giro da vista explodida](previas/manutencao.gif) |

- [Modelo montado](modelos/montada.glb) e [vista explodida](modelos/manutencao.glb) para abrir no F3D.
- [STLs](modelos/) da v5 e [guia de impressão em mesa de 220 mm](docs/impressao-220.md).
- [Montagem, ferragens e sequência de testes](docs/montagem.md).
- [Lista de materiais, quantidades e medidas](docs/lista-de-materiais.md).
- [Fonte, diagnóstico de desligamento e teste térmico](docs/energia-e-termica.md).
- [Cotas ajustáveis](cad/cotas.json) e [gabarito de apoios em escala 1:1](docs/gabarito-apoios-1-1.svg).
- [Referência da v2](referencia-v2/r15-v2.md) com a origem das dimensões.

A base mede 352 × 228 × 28 mm. A montagem com as duas laterais mede aproximadamente 358,5 × 228 × 31 mm, sem pés nem botão saliente. A base e a tampa da v5 são divididas em quatro seções cada para caber numa mesa de 220 × 220 mm. Ambas se encaixam com chapas aparafusadas. A lateral de 209 mm é a peça mais longa. Os STLs de base e tampa inteiras da v4 ficaram disponíveis para mesas maiores.

## Prévia da versão atual

Para selecionar e mover as peças no navegador, instale as dependências uma vez com `npm ci --prefix visualizador`, rode `node visualizador/servidor.mjs` e abra <http://127.0.0.1:38767/>. O visor atualiza os GLBs no mesmo endereço quando o CAD é regenerado.

Abra `./abrir-previa.sh` para acompanhar `modelos/montada.glb` no F3D. Sempre que concluir uma revisão do CAD, regenere os modelos no mesmo caminho com `./gerar-modelos.sh` e deixe a versão atual aberta no F3D. O modo `--watch` recarrega o arquivo após uma alteração.

## Gerar os arquivos

Use Python 3.9+, FFmpeg e o binário oficial Sculta/Forma 0.4.6. O script escreve as fontes Forma em `cad/`, os STLs e GLBs em `modelos/` e atualiza os PNGs e GIFs em `previas/` a partir das mesmas cenas do CAD. Ao publicar uma revisão, inclua os arquivos de prévia regenerados no mesmo commit.

```bash
FORMA=/caminho/para/forma ./gerar-modelos.sh
```

**Estado:** os STLs foram reimportados para conferência de malha e os GLBs foram gerados. As posições dos apoios, as roscas originais, os recortes, a posição do botão e o desempenho térmico ainda precisam de conferência física. O modelo usa a disposição observada nas fotos e a escala aproximada de um M.2 2280.
