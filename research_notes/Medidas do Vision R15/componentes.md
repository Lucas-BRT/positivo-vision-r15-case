# Componentes e manutenção do Vision R15

## Identificação e manutenção do SSD e da RAM

### Takeaway
O SSD solto das fotos é um FORESEE cujo formato 2280 tem evidência forte e pode continuar como referência aproximada. A baia instalada e o ponto distal do SSD 2280 precisam guiar o desenho da portinhola, pois a travessa atual se aproxima do parafuso.

### Cited Findings
- Em recortes ampliados das fotos locais EB80E892 e 7A6EB064, lê-se FORESEE no SSD solto e o modelo é compatível com XP2000F512G. O P/N começa com FSB0C512G e o sufixo não é legível com a mesma segurança. O catálogo oficial identifica o XP2000 de 512 GB FSB0C512G-B7C0700 como M.2 2280. O anúncio pelo modelo alfanumérico também confirma o formato. [Longsys, XP2000](https://www.longsys.com/products/solid-state-drive/commercial-pcle-ssd/xp2000-pcie-ssd.html) [Anúncio específico XP2000F512G](https://www.mercadolivre.com.br/ssd-foresee-xp2000f512g-512gb-m2-2280-nvme-pcie-40/up/MLBU5834490798)
- A ficha do R58512AI-15 confirma 1 slot M.2 ocupado de fábrica. A Positivo informa dois slots DDR4 no Vision R15, compatível com as duas peças instaladas na foto. [Ficha da Positivo anexada ao pregão, página 66](https://www.marmeleiro.pr.gov.br/arquivos/licitacoes/071024_1728310004-5%20-%20Sess%C3%A3o%20P%C3%BAblica%20-%20Parte%2002.pdf#page=66) [Página da Positivo Vision R15](https://loja.meupositivo.com.br/vision-r15)
- A foto EB80E892 mostra o slot do SSD descoberto, junto à RAM, com ancoragem intermediária marcada “42” e uma distal. Em pixels, aproximadamente conector (346,458), ancoragem “42” (473,458), ancoragem distal (582,458). Os dois pontos são posições de fixação ao longo da mesma baia. Localmente não reproduzi as imagens nem o número de série.

### Inferences
- Assumindo o mesmo datum da v2, aproximadamente (340,720) na foto em retrato, e 2,9 px/mm, transformar em X=(y-720)/2,9 e Y=(x-340)/2,9 leva o parafuso distal a X≈−90/Y≈+83 mm. É estimativa sensível à perspectiva.
- A janela v3 de 132 × 88 mm, centro (−56,+38), termina em Y=+82. Sua travessa traseira ocupa aproximadamente Y=76,5 a 83,5. Pode impedir justamente a chave vertical do parafuso do SSD. Estender a janela ou interromper/relocalizar a travessa no eixo X do SSD. Reservar espaço para inclinar e sacar o M.2. A parte superior das SO-DIMMs também precisa de folga para dedos e inclinação.
- SSD de 80 mm é um calibrador visual plausível. Seu plano está acima da placa na foto, portanto não fornece as alturas nem garante a precisão de um gabarito de furação.

### Gaps
- A posição exata do parafuso distal, a altura de inserção, o raio de saída do SSD e os pontos de abertura das travas da RAM exigem conferir a peça física. Não identifiquei a rosca ou o comprimento desse parafuso em manual público.

## Bateria, botão e alimentação

### Takeaway
A configuração R58512AI-15 documenta uma bateria interna de 55 Wh, três células, e um botão de ligar independente. As fotos da unidade já dão quatro pontos de montagem visíveis e expõem divergência substancial na v3.

### Cited Findings
- A ficha pública do R58512AI-15 descreve bateria integrada Li-polímero, três células, 55 Wh, 4825 mAh, teclado com Power independente e fonte externa de 65 W, 19 V / 3,42 A. A ficha é daquela configuração comercial, não comprova código da bateria física. [Ficha da Positivo, página 66](https://www.marmeleiro.pr.gov.br/arquivos/licitacoes/071024_1728310004-5%20-%20Sess%C3%A3o%20P%C3%BAblica%20-%20Parte%2002.pdf#page=66)
- A vista oficial superior do N15EPE identifica o botão separado. Existe também listagem de uma placa Power Board usada para “Positivo Vision R15”, evidência comercial fraca de que o módulo é substituível. A listagem não estabelece o part number nem a geometria da variante da unidade. [Manual oficial, vista superior](https://static.meupositivo.com.br/manuais/MATRIZ_manualusuario_NTB_Positivo_N15EPE_AMD-VisionR15_v4.pdf#page=4) [Listagem OLX](https://www.olx.com.br/anuncios/power-board)
- As quatro cabeças/pontos de fixação nas orelhas pretas aparecem na foto EB80E892 em aproximadamente (73,414), (318,473), (317,889) e (73,1028) pixels, nas duas bordas longas do pack. A região isolante/canal do cabo também aparece. Fotos do usuário.

### Inferences
- Com a mesma transformação aproximada usada para o SSD, as quatro orelhas resultam em X/Y≈(−106,−92), (−85,−8), (+58,−8), (+106,−92). A v3 prevê (−121,−8), (+102,−8), (−128,−94), (+111,−94), diferenças longitudinais de cerca de 36 e 44 mm nas duas do lado da placa, 22 mm na outra dianteira e 5 mm na última. Atualizar ou marcar como erradas as coordenadas de v3 antes de qualquer impressão. O volume esquemático da bateria (292 × 77 mm) é compatível com a escala visual, afastando as orelhas.
- Para preservar o botão original, o furo genérico Ø12,3 é apenas alternativa para botão de painel. Preferir suporte/atuador dimensionado pela placa e pelo curso originais. A ligação e o boot sem tela/teclado são testes físicos.

### Gaps
- Sem part number de reposição, rosca, comprimento, altura das orelhas ou desenho mecânico de bateria confiável. Fotografar o módulo e conferir as quatro orelhas na carcaça desmontada, com referência no mesmo plano.
- Sem confirmação de pinagem, suporte físico e curso do botão. Verificar a peça original e preservar os furos do módulo. Ainda falta verificar folga traseira da ficha DC e diâmetro da carcaça do plugue.

## Cooler, placa auxiliar, antenas e áudio

### Takeaway
O conjunto original é um blower único com radiador lateral, confirmado visualmente nas fotos. Há documentação de módulo e antenas de um parente próximo N15EPE-R, mas variantes N15EPE podem trocar o rádio, cabo e encapsulamento.

### Cited Findings
- EB80E892 e 7A6EB064 mostram o ventilador centrífugo, o dissipador/heat pipe e a pilha de aletas na lateral ao lado da entrada DC. F4521EFB mostra a grelha original. A etiqueta branca no térmico parece iniciar por N15EPE, mas a resolução não basta para cravar o part number. O manual orienta manter as entradas e saídas de ar livres. [Manual N15EPE, ventilação](https://static.meupositivo.com.br/manuais/MATRIZ_manualusuario_NTB_Positivo_N15EPE_AMD-VisionR15_v4.pdf#page=11)
- A Positivo identifica as portas na linha e os alto-falantes na região superior da carcaça original. As fotos mostram a placa lateral separada do lado SD/USB-A/áudio. Um consumidor cita a designação de serviço “PL IO USB N15EPE”, indício independente, sem código ou cotas do conjunto. [Página Vision R15 da Positivo](https://loja.meupositivo.com.br/vision-r15) [Manual N15EPE, vistas](https://static.meupositivo.com.br/manuais/MATRIZ_manualusuario_NTB_Positivo_N15EPE_AMD-VisionR15_v4.pdf#page=4) [Relato de assistência](https://www.reclameaqui.com.br/positivo-informatica/notebook-positivo-vision-r15-com-ruido-eletrico-no-audio-desde-a-compra-e-problema-nao-resolvido-pela-assistencia_xvddb7CEIEbg3wu-/)
- A ficha R58512AI-15 mostra homologação 06962-23-11470, associada ao FN-Link 6221M-PUC, módulo 30 × 22 × 2,2 mm típicos. O projeto de antenas N15EPE-R para QL15R5BM utiliza duas antenas FPC, uma 2,4 GHz e outra 5 GHz/BT; é um projeto relacionado, não prova a configuração da unidade do usuário. [Ficha Positivo](https://www.marmeleiro.pr.gov.br/arquivos/licitacoes/071024_1728310004-5%20-%20Sess%C3%A3o%20P%C3%BAblica%20-%20Parte%2002.pdf#page=66) [Datasheet FN-Link](https://rprorwxhqkkmlo5p-static.micyjz.com/Fn-Link_6221M-PUC_datasheet_V2.0_20250402-aidllBplKimloSRlljijrpmiq.pdf#page=5) [Anexo técnico de antenas N15EPE-R](https://device.report/m/fac166d9c2f35ed3c57bc9fc236fea49a33ad1f35960cd043fb77023653a79c9)

### Inferences
- O duto deve alinhar/vedar a saída do radiador contra o painel lateral. Comparativo publicado do R15 original indica admissão pela base e exaustão lateral. O chassi v3 usa admissão na tampa, no lado visível do rotor, que precisa de teste de fluxo sob carga se o blower aspirar também da face oposta. [Comparativo da unidade original](https://pickscribe.com/pt/v/sCzuigp9zVk)
- Para a placa auxiliar, modelar apoio rígido na parte próxima aos plugues, preservando layout/reach do flat. Para as antenas, reutilizar os elementos FPC, cabeamento e espaçamento da área original onde possível. Sem confirmação do rádio físico, manter as guias ajustáveis. Para os alto-falantes, medir o invólucro e reaproveitar apoios flexíveis originais para orientar para as saídas.

### Gaps
- As referências pesquisadas não dão diâmetro útil da admissão, XY/Z dos três pontos do blower, perfil e espessura do duto original ou referência firme de ventoinha de reposição.
- As fotos não revelam etiqueta exata da placa auxiliar, altura/recuos, comprimento útil dos coaxiais, dimensão dos alto-falantes, suportes ou curso dos cabos.
