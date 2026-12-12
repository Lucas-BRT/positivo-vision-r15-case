# Case para servidor Positivo Vision R15

Protótipo v4 para reaproveitar o Vision R15 (N15EPE) como servidor sem tela ou teclado. A carcaça prevê a bateria, as duas placas, o SSD, a RAM, o conjunto térmico, os alto-falantes e as antenas originais. Todas as portas têm recortes separados.

![Vista explodida](previas/manutencao.png)

- [Modelo montado](modelos/montada.glb) e [vista explodida](modelos/manutencao.glb) para abrir no F3D.
- [STLs](modelos/) das cinco peças e da amostra de inserto.
- [Montagem, ferragens e sequência de testes](docs/montagem.md).
- [Lista de materiais, quantidades e medidas](docs/lista-de-materiais.md).
- [Fonte, diagnóstico de desligamento e teste térmico](docs/energia-e-termica.md).
- [Cotas ajustáveis](cad/cotas.json) e [gabarito de apoios em escala 1:1](docs/gabarito-apoios-1-1.svg).
- [Referência da v2](referencia-v2/r15-v2.md) com a origem das dimensões.

A base mede 352 × 228 × 28 mm. A montagem com as duas laterais mede aproximadamente 358,5 × 228 × 31 mm, sem pés nem botão saliente. A v4 acrescenta 6 mm de folga acima dos componentes e quatro rebaixos de Ø16 mm para pés adesivos. As peças encaixam individualmente numa mesa com 370 × 250 mm úteis, sujeito às margens do fatiador.

## Prévia da versão atual

Abra `./abrir-previa.sh` para acompanhar `modelos/montada.glb` no F3D. Sempre que concluir uma revisão do CAD, regenere os modelos no mesmo caminho com `./gerar-modelos.sh` e deixe a versão atual aberta no F3D. O modo `--watch` recarrega o arquivo após uma alteração.

## Gerar os arquivos

Use Python 3.9+ e o binário oficial Sculta/Forma 0.4.6. O script escreve as fontes Forma em `cad/`, os STLs e GLBs em `modelos/` e as imagens em `previas/`.

```bash
FORMA=/caminho/para/forma ./gerar-modelos.sh
```

**Estado:** os STLs foram reimportados para conferência de malha e os GLBs foram gerados. As posições dos apoios, as roscas originais, os recortes, a posição do botão e o desempenho térmico ainda precisam de conferência física. O modelo usa a disposição observada nas fotos e a escala aproximada de um M.2 2280.
