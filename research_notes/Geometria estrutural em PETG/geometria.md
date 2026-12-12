# Geometria de juntas e painéis impressos

## O que os ensaios mostram sobre geometria de painéis

### Takeaway

A melhor forma depende do carregamento e do tipo de falha. Uma geometria com cantos menos abruptos e melhor apoio entre partes pode melhorar um painel, mas os artigos não permitem atribuir um ganho percentual à case.

### Cited Findings

- Ogaili e coautores ensaiaram painéis sanduíche monolíticos inteiramente em PETG eSUN, de 150 × 25 × 10 mm, com duas peles de 1 mm, núcleo de 8 mm e três corpos de prova por configuração. Em flexão de três pontos, o núcleo pentagonal atingiu 322 N e 23,2 MPa, ante 190 N e 13,7 MPa do quadrado. Em tração, o núcleo hexagonal liderou. Os seis núcleos não incluíam triângulos. O painel quadrado quebrou abruptamente no ensaio, e os autores associam isso à concentração em seus encontros de paredes. [Ogaili et al., 2026, Materials and methods e Table 3](https://link.springer.com/article/10.1186/s44147-026-01164-7)
- Tunay ensaiou núcleos circulares, hexagonais, quadrados e triangulares em sanduíches monolíticos de **PLA** por flexão de três pontos. A topologia alterou a absorção de energia, e o envelhecimento térmico reduziu o desempenho das configurações avaliadas. A comparação direta serve como controle de plausibilidade para não tratar a triangulação como universalmente superior. [Tunay, Thin-Walled Structures, 2024](https://doi.org/10.1016/j.tws.2023.111329)
- Em painéis treliçados triangulares por impressão FDM de poliamida com 20% em peso de fibra de carbono curta, a carga de flambagem mudou com largura, espessura e tamanho da célula. Os corpos de prova apresentaram modos de flambagem local ou global, sobretudo em função da espessura de nervuras. A carga de compressão e a poliamida reforçada são diferentes de uma case de PETG. [3D printing and testing of composite isogrid structures, 2020, Fig. 10 e conclusão](https://doi.org/10.1007/s00170-020-05770-4)

### Inferences

- Em vez de triangular a silhueta dos painéis, use triângulos como reforço local: nervuras/gussets rasos entre a pista da junta e trechos que de fato transferem esforço aos pés ou às paredes. Uma nervura que termina perto de um recorte pode simplesmente deslocar o ponto frágil. Procure continuidade e transições arredondadas.
- O ganho no artigo de PETG é de 69,3% na tensão de flexão medida naquele corpo de prova, sem transferência quantitativa para uma chapa fina, dividida em peças com folga. Para a v7, a alegação defensável é que o caminho de carga muda, com confirmação por ensaio comparativo.

### Gaps

- Não encontrei estudo com case de notebook de PETG, paredes finas, quatro painéis removíveis e os apoios desta unidade. Também não há nos artigos um raio ou uma altura ótima de gusset para esta case.

## Como as juntas devem transferir carga sem travar manutenção

### Takeaway

O engate deve descarregar esforços em faces largas de apoio. Deixe ao retentor removível apenas a função de impedir o recuo. Uma junta de cunha fixa em um artigo tem exigências diferentes de um gabinete aberto repetidamente.

### Cited Findings

- Shen, Zhang e Qin testaram juntas tipo espiga/encaixe com cunha em FFF, com versões otimizadas **em PLA**. O artigo distingue dados preliminares de materiais e ensaios da junta final. A final atingiu 5,16 ± 0,66 MPa em tração e 8,13 ± 0,37 MPa em flexão, contra 2,46 ± 1,00 MPa em tração para a montagem colada usada como controle. Era uma junta fixa. A investigação de durabilidade ficou para trabalho futuro. Os valores preliminares de tração de filamento na seção 2.2 são atípicos e não devem ser reutilizados como propriedades de PETG. [Progress in Additive Manufacturing, 2026](https://doi.org/10.1007/s40964-026-01565-3)
- De Santis, Montalti e Liverani usaram PET-G e PET-G/nylon em ensaios de tração de encaixes cauda de andorinha, T e onda conforme espécimes baseados em ISO 527. O resumo relata deformação plástica consistente na parte fêmea dos encaixes mecânicos. Na variante em onda a adesão foi o principal mecanismo. É um capítulo de anais, com transferência qualitativa limitada. [Registro institucional da Universidade de Bolonha e DOI, 2026](https://cris.unibo.it/handle/11585/1042530)
- Em outro ensaio com polímeros FFF, entre eles PETG, resistência à tração de juntas ômega e cauda de andorinha foi sensível à geometria, ao par de materiais e à sobreposição de trilhas na amostra. As interfaces foram fabricadas no mesmo processo, com comparativos PETG–PETG, e a sobreposição intercalava camadas, condição diferente de uma peça removível. [Tensile Behavior of Joints of Strip Ends Made of Polymeric Materials, 2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC9699347/)

### Inferences

- Trate o lábio fêmea como elemento crítico. Na v6, trilho nominal de 1,88 mm em placa de 3 mm deixa cerca de 1,12 mm acima do fundo do trilho. Na base de 4 mm deixa cerca de 2,12 mm. Aumente seção local em vez de remover mais material para encaixes profundos. Consulte o espaço sob RAM, SSD, bateria, placa e grelha antes de escolher entre reforço interno ou externo.
- Uma sobreposição escalonada na espessura ou um apoio largo de cisalhamento ajuda a limitar movimento vertical e flexão relativa. O desencontro das emendas no plano não produz esse apoio sozinho. Um ombro mecânico resiste ao cisalhamento. Um pino removível, ressalto liberável ou trava geometricamente retida pode evitar o recuo. Não dependa de um dente fino flexionado permanentemente nem de interferência excessiva.
- Insira os conectores de modo que haja um caminho de montagem e retirada disponível depois de encaixar os outros painéis. Travas que só entram por baixo da placa ou bateria invalidam manutenção. Deixe o serviço rotineiro pela portinhola, sem desmontar as emendas da base.

### Gaps

- Nenhuma fonte estabelece capacidade de carga, vida em ciclos ou intervalo térmico alcançável por esta máquina, filamentação e case. É preciso verificar também a retenção após aquecer e resfriar e depois de montar e desmontar algumas vezes.

## Como redistribuir a divisão para a mesa de 220 mm

### Takeaway

Quatro peças continuam práticas, mas duas emendas em T desencontradas evitam reunir as quatro quinas e suas folgas no mesmo ponto. O ganho depende de apoiar o T e preservar os caminhos de força e os encaixes, e precisa de comparação com a versão anterior.

### Cited Findings

- A pesquisa de PETG monolítico distingue flexão, tração e diferentes modos de falha. Ela evidencia que mudança de topologia pode deslocar a localização de tensões, mas não compara emendas de quatro quadrantes com emendas desencontradas. [Ogaili et al., 2026, Resultados](https://link.springer.com/article/10.1186/s44147-026-01164-7)
- Estruturas compostas com peças discretas podem redistribuir carga por intertravamento combinado, mas ensaios de painéis cerâmicos arquitetados dependem de confinamento por quadro, geometria e condições de apoio. Não use seus percentuais para prever reaproveitamento DIY de PETG. [Mirkhalaf, Zhou e Barthelat, PNAS, 2018](https://barthelat-lab.mcgill.ca/files/papers/PNAS2018.pdf)

### Inferences

- Teste uma emenda transversal principal e mude a posição da emenda longitudinal na frente e atrás, por exemplo X negativo na faixa dianteira e X positivo na traseira. Com X ±26 mm em base de 352 mm, a maior dimensão X de retângulo envolvente fica perto de 202 mm antes de eventuais reforços locais. Posicione a emenda traseira da tampa no corredor entre janela e ventilação, mantendo barra da portinhola, grelha, pés, apoios e corredor de cabos completos. Consulte as cotas vigentes antes de adotar essa sugestão como CAD.
- Se usar uma emenda em degrau na superfície ou em planta, suavize as mudanças de direção. A junção em T ainda pode concentrar carga, aumentar risco de enrosco no encaixe e abrir caminho de fuga de ar. Proteja cada terminação com apoio largo e um trecho contínuo e não alegue reforço só por alterar a silhueta. Uma diagonal que vai de um canto a outro de um retângulo de 352 × 228 mm produz peças que ainda ocupam todo esse retângulo envolvente. Dividir em pontas estreitas dificulta manter área de aderência da primeira camada.
- Valide no CAD e no fatiador o envelope de cada STL, relevos voltados para a mesa, folgas e interferências ao inserir a junta. No teste físico, compare v6 e v7 com mesmo PETG, mesma orientação e mesma carga. Em corpos de prova, aplique uma flexão repetível em dois apoios, observe deflexão e deslizamento, e confira o modo de falha. Na base vazia, substitua os componentes por massas inertes nas posições reais, compare com quatro pés apoiados e com um canto descarregado, e verifique a retenção depois de repetir a abertura e o uso na temperatura medida.

### Gaps

- Falta uma comparação experimental v6 × v7. A rigidez final pode ser limitada por folgas, interação com as réguas removíveis, rigidez do conjunto tampa/base e orientação de impressão. A baia SATA ainda em investigação não define área de projeto nesta fase.
