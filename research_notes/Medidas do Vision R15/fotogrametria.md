# Escala e geometria pelas fotos

## O SSD usado de escala tem tamanho conhecido?

### Takeaway

Sim. O rótulo ampliado na foto é FORESEE XP2000F512G, e a ficha técnica vincula esse modelo exato ao formato de 80 × 22 mm. A dúvida restante é a transferência dessa escala para outras peças em alturas diferentes.

### Cited Findings

- Na foto [EB80E892](/home/lucasbrt/Downloads/oxidezap-EB80E892.jpg), amplie a região x=231, y=284, largura=90, altura=245 na imagem original de 720 × 1600 e gire 90° no sentido anti-horário. A etiqueta identifica FORESEE e XP2000F512G. Não foi necessário usar número de série.
- A ficha de produto associa explicitamente XP2000F512G ao NVMe de 512 GB M.2 2280. A tabela mecânica especifica 80,00 ± 0,15 mm de comprimento, 22,00 ± 0,15 mm de largura e altura máxima de 2,23 mm. [Ficha do modelo](https://www.positivoempresas.com.br/wp-content/uploads/2025/10/FSB0C256G-512G.pdf#page=5) · [Tabela mecânica](https://www.positivoempresas.com.br/wp-content/uploads/2025/10/FSB0C256G-512G.pdf#page=10) · [Família XP2000 no fabricante](https://www.longsys.com/products/solid-state-drive/commercial-pcle-ssd/xp2000-pcie-ssd.html)

### Inferences

- Transformação replicável em pixels: `ffmpeg -i oxidezap-EB80E892.jpg -vf 'crop=660:1040:5:204,transpose=2,scale=1560:-1' -frames:v 1 mapa.png`. No mapa a bateria está embaixo e o blower à direita, como na convenção do CAD. Os extremos do SSD na direção longa são x≈125 e x≈482, aproximadamente 357 px por 80 mm = 4,46 px/mm no mapa, ou 2,98 px/mm na foto original. O eixo curto tem cerca de 96 px por 22 mm = 4,36 px/mm. A discordância de 2,3% entre os eixos é motivo suficiente para arredondar as leituras e manter a perspectiva em mente.
- Na segunda vista [7A6EB064](/home/lucasbrt/Downloads/oxidezap-7A6EB064.jpg), orientação invertida, os extremos do mesmo SSD estão aproximadamente de x=956 a 1179, diferença ~223 px ou 2,79 px/mm local. Ela confirma a ordem dos componentes, mas a inclinação e a distância diferentes desaconselham combinar coordenadas brutas entre as fotos.

### Gaps

- O SSD repousa sobre a bateria. Ele calibra seu plano local, e não o plano de apoio, o topo dos conectores ou a altura Z. Sem uma referência coplanar e foto perpendicular, não atribuir tolerância de fabricação nem ajustar recortes submilimétricos.
- O contorno bruto do chassi no mapa mede aproximadamente 1.520 × 970 px (~341 × 218 mm pela escala longa). Isso é uma projeção aproximada da parte exposta do chassi, não a medida externa do notebook fechado nem a medida ideal da case.

## O que dá para checar no CAD com essa escala?

### Takeaway

A distribuição dos conectores e da ventilação é razoável em XY. A portinhola está no limite do aparente ponto de fixação maior do SSD e vários apoios da v3 não coincidem com pontos metálicos adjacentes à bateria visíveis.

### Cited Findings

- Valores a comparar e fonte editável: [cotas.json](../../r15-case/cad/cotas.json), [gerador](../../r15-case/cad/gerar.py) e [referência geométrica v2](../../referencia-v2/r15-v2-interno.forma).
- O manual N15EPE do fabricante identifica as conexões esquerda/direita e a posição do botão na face do teclado. As opções e a numeração são de Vision R15. A conferência do centro Z e do espaço para o corpo de cada plugue depende da unidade. [Manual Positivo, vistas laterais](https://static.meupositivo.com.br/manuais/MATRIZ_manualusuario_NTB_Positivo_N15EPE_AMD-VisionR15_v4.pdf#page=4)

### Inferences

- No mapa rotacionado de 1560 × 990, adotei origem aproximada no centro x=780, y=495, usando X=(x−780)/4,46 e Y=(495−y)/4,46. As leituras de tela são manuais e arredondadas. A origem foto↔CAD não foi registrada com fiduciais, e os planos diferem.
- Quatro conectores metálicos no lado X negativo têm centros de imagem Ypx por volta de 172, 269, 360, 439. Isso equivale aproximativamente a +72, +51, +30 e +13 mm. Os recortes HDMI / USB-A / USB-A / USB-C da v3 estão em +72, +50, +28 e +10,5 mm. A concordância de ordem dá suporte ao conceito; diferenças de 0–3 mm ainda inviabilizam inferir ajuste dos plugues. Para o lado da energia, os conectores menores são parcialmente oclusos e não estimei cotas com a mesma precisão.
- Centro do rotor em torno de (1241,335) px, ≈(+103,+36) mm, coerente com a entrada prevista em (+106,+35) mm. O círculo visível das pás mede aproximadamente 190–195 px de diâmetro (~43 mm); essa é a projeção das pás visíveis, distinta do tamanho do blower ou da área de entrada requerida.
- Provável conector do SSD junto da RAM (x≈379, y≈452 px) e anel traseiro alinhado (x≈379, y≈124 px) projetam-se em X≈−90, com Y≈+10 e +83 mm. O anel intermediário está assinalado “42” (~+47 mm), compatível com múltiplos comprimentos no mesmo eixo. A portinhola nominal da v3 termina em Y=+82 e tem travessa nessa borda. Se o anel traseiro for o do 2280, a chave pode bater na borda ou na travessa. Teste deslocar/alargar a janela localmente ou criar acesso vertical específico, checando a grelha de alto-falante.
- Exemplos de centros metálicos adjacentes à bateria na foto: (402,520), (1027,523), (312,888), (1235,886) px. A transformação fornece ≈(−85,−6), (+55,−6), (−105,−88), (+102,−88) mm. V3 contém candidatos (−121,−8), (+102,−8), (−128,−94), (+111,−94). Diferenças longitudinais de ~9 a 47 mm são grandes em relação às incertezas de cliques e evidenciam que os pontos provisórios não devem ser tomados como mapa da unidade. Os centros metálicos podem ser fixações da bateria ou do chassi. A foto não confirma função, rosca ou altura; portanto não substituí os pontos no CAD.

### Gaps

- Os furos sob a placa, a função de cada anel metálico e a geometria das orelhas ficam parcialmente encobertos. A foto necessária para travar o projeto é perpendicular com um SSD de 80 mm no plano dos topos dos apoios, a placa principal, placa auxiliar e bateria removidas para expor o chassi original. Uma foto separada da face da placa fora do chassi, com a mesma referência coplanar, associa furos às peças.
- As alturas dos apoios, a distância da boca dos conectores até o fundo, o diâmetro e o passo dos parafusos, o vão entre radiador e grade e os retentores do botão precisam de medição lateral; nenhuma projeção de cima fornece esses valores. A foto lateral focada com um cartão ou tira de dimensão conhecida orientado na vertical ajuda nas alturas aproximadas; para rosca e piloto, testar o parafuso original e medir com paquímetro.
