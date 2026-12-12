# Impressão da v5 em 220 × 220 × 220 mm

A v5 divide a base e a tampa em quatro seções cada. Os cortes da tampa passam fora da janela de manutenção e da grelha do cooler. As laterais de portas continuam inteiras, com 209 mm, e a portinhola permanece removível.

## Lista de impressão

| Arquivo | Quantidade |
|---|---:|
| `base-esquerda-frente.stl`, `base-esquerda-tras.stl`, `base-direita-frente.stl`, `base-direita-tras.stl` | Uma de cada |
| `tampa-esquerda-frente.stl`, `tampa-esquerda-tras.stl`, `tampa-direita-frente.stl`, `tampa-direita-tras.stl` | Uma de cada |
| `chapa-uniao.stl` | Dez, cinco sob a base e cinco sob a tampa |
| `lateral-hdmi.stl`, `lateral-energia.stl`, `portinhola.stl` | Uma de cada |
| `amostra-junta-esquerda.stl`, `amostra-junta-direita.stl` | Uma de cada para testar a união |
| `amostra-inserto.stl` | Uma para os insertos das fixações da v4 |

Os arquivos `base.stl` e `tampa.stl` são as peças inteiras da v4. A maior largura entre as seções da v5 é de aproximadamente 202,5 mm. A lateral de 209 mm deixa 5,5 mm em cada ponta em uma mesa de 220 mm com a peça centrada. Confirme a área realmente liberada pelo fatiador e a borda de adesão. Distribua as peças em quantas placas forem necessárias.

## União das peças

1. Imprima as duas metades da amostra de junta e uma chapa de união. Prove os dois pinos de alinhamento e as quatro porcas nas cavidades hexagonais. A folga nominal da emenda é de 0,25 mm. Ajuste às tolerâncias da impressora antes de cortar todas as chapas.
2. Para as uniões, separe **40 parafusos M3 × 0,5 de cabeça escareada a 90° e 40 porcas sextavadas M3**, quatro de cada por chapa. M3 × 6 mm é o comprimento inicial para testar. Verifique se a cabeça fica nivelada e se a ponta deixa folga sob a base. Use porcas de altura próxima a 2,4 mm, com 5,5 mm entre faces. As cavidades das porcas têm cerca de 5,8 mm entre faces e 2,65 mm de profundidade.
3. Coloque as porcas nas chapas e encaixe os pinos nos furos correspondentes. Monte sobre superfície plana, com todas as peças pousadas, e aperte aos poucos. As chapas ficam sob as superfícies, e os parafusos entram pelo lado de cima. A chapa central prende as quatro seções. Confira a planicidade e retire qualquer rebarba nos furos antes de instalar a eletrônica.
4. As chapas da base descem 3,5 mm abaixo do fundo. Use **quatro pés adesivos com pelo menos 5 mm de espessura**. O rebaixo tira 0,8 mm da altura disponível. Depois de colar, confira que os pés conservam folga sob as chapas quando a case está carregada.
5. A ferragem da tampa removível, da portinhola e das duas laterais continua separada. Siga a [lista de materiais](lista-de-materiais.md) para essas dez fixações M3 com insertos. A janela e a grade são peças contínuas, com as emendas passando fora dessas áreas.

## Encaixe físico

Valide no fatiador o apoio dos rebaixos, travessas e ressaltos da tampa. Monte a seco e confira se as cabeças escareadas ficam niveladas com o piso ao redor da bateria e da placa. Os apoios das placas e o ângulo de retirada do SSD ainda dependem das medidas do aparelho. O [relatório dimensional](../reports/Medidas%20do%20Vision%20R15.md) indica o possível bloqueio do parafuso do SSD na portinhola atual. A confirmação do SATA interno depende de teste no R15.

[Abrir vista montada](../modelos/montada.glb) · [Abrir vista explodida](../modelos/manutencao.glb)
