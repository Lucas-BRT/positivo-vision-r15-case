# Montagem e validação

## Peças

| Peça | Função |
|---|---|
| `base.stl` | Fundo com apoios perfurados, guias internas e quatro pontos da tampa |
| `tampa.stl` | Tampa com guias de alinhamento, entrada de ar, grelhas de som e furo para botão |
| `portinhola.stl` | Acesso superior a RAM e SSD, com dois parafusos e rebaixo para o dedo |
| `lateral-hdmi.stl` | HDMI, dois USB-A, USB-C e recorte para a ferragem da trava original |
| `lateral-energia.stl` | Alimentação DC, USB-A, SD, áudio e 18 fendas de exaustão |
| `amostra-inserto.stl` | Pilar de teste para o furo nominal do inserto M3 |

As duas laterais saem para fora. A instalação das placas é feita com elas retiradas. A trava Kensington só tem função estrutural se a ferragem original puder ser reaproveitada e devidamente apoiada.

## Ferragens

Veja a [lista de materiais](lista-de-materiais.md) para as quantidades de compra e as medidas pendentes. O [guia de energia](energia-e-termica.md) cobre a fonte e o teste térmico.

| Ponto | Ferragem de partida | Conferir |
|---|---|---|
| Tampa principal | 4 M3 × 0,5 de cabeça baixa e 4 insertos térmicos M3 | Comprimento útil após o rebaixo, cabeça e profundidade dos furos cegos |
| Laterais | 2 M3 por lateral e 4 insertos M3 no total | O parafuso passa pelos 3 mm da régua, atravessa a folga e entra no inserto sem chegar aos conectores |
| Portinhola | 2 M3 de cabeça baixa e 2 insertos M3 curtos | A espessura útil da travessa é pequena. Verifique a profundidade antes de encomendar o comprimento |
| Placa-mãe, placa auxiliar, bateria, cooler e SSD | Parafusos e ferragens originais por posição | Identifique rosca, comprimento, apoios e contatos metálicos do chassi antes de aproveitar |
| Botão | Modelo de painel nominal de 12 mm com a porca do próprio botão, se compatível | O furo é Ø12,3 mm. Confira corpo, terminais e ligação. A montagem do botão original requer medir o suporte dele |

O furo inicial dos insertos na carcaça é Ø4,0 mm. Ajuste a cota ao inserto real e teste no mesmo PETG da case. A configuração usa pilotos de Ø1,5 mm nos apoios dos componentes como ponto de partida. Eles precisam ser alterados pela rosca e pela profundidade reais. O comprimento de cada parafuso é determinado com as peças em mãos e com a ponta fora do espaço de placas e bateria. Instale os insertos na carcaça vazia. [Guia do fabricante de insertos](https://www.spirol.com/resources/white-papers/how-to-design-the-proper-hole-for-heat-ultrasonic-inserts/)

## Conferência de encaixe

1. Abra o gabarito SVG e imprima em tamanho real, em A3 ou dividido em folhas. A barra de referência deve medir 100 mm. Compare os centros com a carcaça original. Registre a altura dos apoios e a posição de tudo que se projeta sob a placa.
2. Corrija os centros e as alturas no JSON. Os pontos são [X, Y, topo Z, diâmetro externo] em mm. X negativo é o lado HDMI, Y positivo aponta para as antigas dobradiças e Z zero é a face externa do fundo. Os centros dos recortes de portas são herdados do arquivo Forma de referência da v2. Ajuste cada recorte pelo plugue real.
3. Imprima as laterais e a amostra de inserto primeiro. Confira alinhamento horizontal e vertical, recuo do conector, passagem da cabeça dos cabos e acesso ao SD. Teste especialmente HDMI, USB-C e energia. A face da régua tem Ø3,4 mm de passagem para os parafusos.
4. Monte a seco com a bateria desconectada. Verifique se a placa e a placa auxiliar assentam nos apoios, se é possível retirá-las, se as fitas chegam aos conectores e se a bateria repousa sem pressão. Preserve os isolantes e os pontos de aterramento originais. Teste os apoios a partir do fundo real da placa.
5. Teste abrir as travas dos SO-DIMM, inclinar os módulos, acessar o parafuso do SSD na vertical e retirar o SSD. A janela da tampa mede nominalmente 132 × 88 mm. Ajuste cabeça de parafuso e bordas da janela se os módulos tocarem na travessa.
6. Fixe os alto-falantes e as antenas junto às suas guias com a fixação compatível com as peças originais. As guias localizam as peças, e as medidas de fixação dependem do conjunto desmontado. Deixe alívio nos fios e confira que o movimento da tampa não puxa os cabos. O modelo reserva a região traseira para isso.
7. Confira o espaço entre o blower e a tampa e entre o radiador e a saída. Use a vedação ou o duto original se for reaproveitável. A vedação nova depende do vão medido. Teste ligar pelo botão com tela e teclado desconectados, ajude a identificar o estado pelos LEDs originais e avalie a recuperação após perda de energia. Compare temperaturas sob carga com e sem tampa. [Manual N15EPE do Vision R15](https://static.meupositivo.com.br/manuais/MATRIZ_manualusuario_NTB_Positivo_N15EPE_AMD-VisionR15_v4.pdf#page=4)

## Impressão e manutenção

A primeira versão é pensada para PETG e mesa aquecida. Fatie cada peça separadamente e confira a orientação da tampa e a necessidade de suporte sob rebaixos. A montagem da tampa tem trilhos localizadores, e a portinhola abre para cima depois de soltar dois parafusos. Desligue e desconecte a bateria antes de remover RAM ou SSD.

## Pés e folga vertical

Quatro rebaixos de Ø16 × 0,8 mm recebem pés de 14–15 mm de diâmetro. Com pés de 4–5 mm de espessura, cerca de 3,2–4,2 mm ficam abaixo da base sem carga. Os centros ficam em X ±149 e Y ±92 mm. Limpe a área antes de colar e teste o adesivo no PETG usado.

A v4 aumenta a altura da base de 22 para 28 mm e a altura externa montada de 25 para 31 mm. As duas laterais crescem acima dos recortes das portas. Os apoios internos e os centros dos conectores mantêm o Z da v3. A nova folga separa a tampa dos componentes e não altera a posição do radiador. Para comparar a refrigeração, registre a temperatura ambiente e a temperatura sob a mesma carga. Observe também se a nova distância entre o blower e a grelha permite que o ar quente volte para a admissão.
