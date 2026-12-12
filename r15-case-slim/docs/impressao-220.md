# Impressão da variante sem bateria em 220 × 220 × 220 mm

A base e a tampa têm duas metades cada. As emendas montam por encaixe deslizante com **seis chaves** impressas (três na base e três na tampa), sem chapas nem parafusos metálicos. A junta é a mesma da [v7 com bateria](../../r15-case/docs/impressao-220.md): cauda de andorinha de 25° nos trilhos, chave removível de 19,4 × 24 × 3,65 mm e abertura nominal de 0,25 mm entre as metades. A chave retém por atrito, não por trava. Ela ainda precisa de teste de retenção, principalmente com a case aquecida.

## Lista de impressão

| Arquivo | Quantidade | Tamanho (mm) |
|---|---:|---|
| `base-esquerda.stl` | 1 | 199,9 × 148,0 × 29,5 |
| `base-direita.stl` | 1 | 151,9 × 202,0 × 29,5 |
| `tampa-esquerda.stl` | 1 | 199,5 × 147,2 × 8,9 |
| `tampa-direita.stl` | 1 | 151,5 × 201,2 × 5,5 |
| `chave-firme.stl`, `chave-nominal.stl`, `chave-livre.stl` | 1 de cada para teste, depois 6 do ajuste escolhido | 19,4 × 24,0 × 3,65 |
| `lateral-hdmi.stl` | 1 | 125 × 24 × 3 |
| `lateral-energia.stl` | 1 | 194 × 24 × 3 |
| `portinhola.stl` | 1 | 131,3 × 87,3 × 3 |
| `amostra-junta-esquerda.stl`, `amostra-junta-direita.stl` | 1 de cada | 18,9 × 48 × 3 |
| `amostra-inserto.stl` | 1 | 20 × 20 × 6 |
| `amostra-botao.stl` | 1 | 44 × 34 × 8 |

`base.stl` e `tampa.stl` são as peças inteiras, só para mesas grandes ou para conferir no fatiador. A peça mais larga a imprimir é `base-direita`, com 202 mm de profundidade: sobram 9 mm de cada lado em uma mesa de 220 mm. Confira as margens do seu fatiador (borda, saia, purga).

## Orientação

- **Base:** com o piso para baixo. Os trilhos da junta ficam abertos na face da mesa e o teto do canal em cauda de andorinha tem 25° de inclinação, sem ponte plana.
- **Tampa:** com a **face externa para baixo**. As nervuras, a moldura do botão e os pinos da portinhola ficam voltados para cima, sem suporte. As chaves ficam na face inferior da tampa, então a tampa deve ser montada antes de fechar a case.
- **Laterais:** deitadas, com a face traseira na mesa. Os recortes das portas ficam na vertical e a impressão não precisa de suporte.
- **Chaves:** com a face larga na mesa.
- Perímetros, preenchimento e suportes não foram definidos nem testados nesta variante.

## Sequência

1. Imprima e confira `amostra-junta-*`, as três chaves e `amostra-inserto`. Escolha o ajuste de chave que desliza com a pressão do dedo e não volta sozinho. Se todas travarem ou entrarem frouxas, mude `folgas_chave` em [cotas.json](../cad/cotas.json).
2. Imprima `amostra-botao`, encaixe o módulo real do botão e ajuste. Meça também o flat ([detalhes](sem-bateria.md)).
3. Antes das peças grandes, confira o [gabarito 1:1](gabarito-apoios-1-1.svg) sobre a placa (imprima em A3 ou em duas folhas A4) para validar os apoios.
4. Imprima as duas metades da base e monte com as chaves sobre uma superfície plana: entrada larga primeiro, deslizando para o batente. As chaves da base entram pelo lado de fora do piso e ficam a ~2 mm do piso, então confira se os pés de 5 mm as deixam livres da mesa.
5. Monte a tampa (face externa para baixo) e feche só depois de testar a eletrônica.

[Montada](../modelos/montada.glb) · [Explodida](../modelos/manutencao.glb) · [Detalhe da junta](../modelos/junta-deslizante.glb)
