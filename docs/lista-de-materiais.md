# Lista de materiais da case Vision R15 v4

A v5 tem uma [lista de ferragens adicional para as emendas](impressao-220.md). As medidas abaixo também se aplicam à v5, com pés de pelo menos 5 mm de espessura para livrar as chapas inferiores.

A montagem mede aproximadamente **358,5 × 228 × 31 mm**, sem pés nem botão. Use os [STLs da v4](../modelos/) e uma área útil de pelo menos **370 × 250 mm**. A espessura e o diâmetro medidos no protótipo devem prevalecer na compra de ferragens.

[Anúncios selecionados e referências de preço no Mercado Livre](compras-mercado-livre.md).

## Peças e consumíveis

| Produto | Quantidade | Especificação ou medida |
|---|---:|---|
| Filamento PETG | 1 rolo de 1 kg para começar, incluindo testes | Diâmetro compatível com a impressora, normalmente 1,75 mm. Estimar no fatiador com paredes, preenchimento, suportes e borda de adesão. |
| Pés adesivos de silicone ou borracha | 4 | Ø14–15 mm, espessura 4–5 mm, base plana autoadesiva. Rebaixos Ø16 × 0,8 mm. |
| Parafusos da tampa | 4 | M3 × 0,5, cabeça baixa. Passagem Ø3,4 mm e rebaixo nominal Ø6,5 mm. Medir a espessura sob a cabeça e o comprimento que pode entrar no inserto. |
| Parafusos das laterais | 4 | M3 × 0,5, dois por lateral. Passagem Ø3,4 mm, régua de 3 mm. Medir alcance e folga da ponta junto a placas e conectores. |
| Parafusos da portinhola | 2 | M3 × 0,5, cabeça baixa, passagem Ø3,4 mm e rebaixo Ø6,5 mm. Medir a profundidade das travessas antes de escolher o comprimento. |
| Insertos térmicos de latão | 10 em uso, mais amostras | M3 × 0,5. Furo nominal atual Ø4,0 mm. Confirmar diâmetro externo e comprimento na ficha do inserto. Pode ser preciso usar insertos mais curtos na portinhola. |
| Botão original e suporte ou botão de painel | 1 conjunto | Reserva atual Ø12,3 mm, para modelo de painel nominal de 12 mm. Para substituir o original, confirmar o tipo de contato, a ligação, o corpo, o comprimento roscado e a folga dos terminais. |
| Fita de fixação eletricamente isolante e guias para cabos | Conforme montagem | Reaproveitar suporte e adesivos originais das antenas e dos alto-falantes quando possível. Medir o espaço nas guias e o alcance dos coaxiais, cabos e fitas antes de escolher a fita e a espessura. |
| Vedação entre radiador e saída | 1, se a original não servir | Faixa de espuma apropriada para a temperatura do local, com espessura determinada pelo vão real e pela compressão prevista na ficha técnica. Manter a passagem de ar livre. |
| Fonte externa com cabo CA | 1 | Começar pela opção original de reposição de 19 V e 65 W identificada pelo SKU ou P/N. Para avaliar uma opção de 90 W, conferir todos os requisitos do [guia de energia](energia-e-termica.md). |
| Cabo Ethernet e adaptador USB–Ethernet | 1 de cada, se usar rede cabeada | Adaptador USB 3.x para RJ45 Gigabit, compatível com o sistema do servidor. Conferir espaço para a carcaça do plugue USB-A. O manual do N15EPE lista USB e Wi-Fi, sem porta RJ45. |

Para cada grupo M3, meça da face de apoio da cabeça ao primeiro filete e o quanto de rosca cabe antes do fundo do furo. O comprimento sob a cabeça precisa cobrir a primeira distância e proporcionar engate na rosca com folga na ponta. Teste na [amostra de inserto](../modelos/amostra-inserto.stl) e na própria peça. [Guia de insertos SPIROL](https://www.spirol.com/resources/white-papers/how-to-design-the-proper-hole-for-heat-ultrasonic-inserts/) · [Manual N15EPE](https://static.meupositivo.com.br/manuais/MATRIZ_manualusuario_NTB_Positivo_N15EPE_AMD-VisionR15_v3.pdf#page=5)

## Peças originais e medidas que faltam

| Conjunto | Reaproveitar | Registrar na bancada |
|---|---|---|
| Placa-mãe e placa auxiliar | Placas, isolantes, suportes metálicos, cabos e parafusos originais | Centro X/Y, altura Z, diâmetro e profundidade útil de cada apoio. Checar folga sob as soldas e o recuo de cada porta. |
| Bateria | Bateria e fixações originais, se em bom estado | P/N, dimensões, centros das orelhas, distância à tampa, saída do cabo, rosca e comprimento de cada parafuso. A ficha do R716512AI-15 indica 55 Wh. |
| Cooler | Blower, radiador, heatpipe, parafusos e vedação original quando reaproveitável | P/N, centros de fixação, altura do conjunto, folga até a tampa e vão entre radiador e saída. Se for desmontar o dissipador, registrar onde ficam pasta e pads e medir a espessura original dos pads antes de comprar. |
| SSD e RAM | SSD, parafuso do SSD, módulos SO-DIMM e travas | O SSD fotografado é M.2 2280 de 80 × 22 mm. Conferir acesso vertical ao parafuso e espaço para sacar o SSD e as memórias em ângulo. O provável parafuso do SSD está junto à travessa da portinhola. |
| Antenas, alto-falantes, botão e LEDs | Módulos, cabos, fixações e isolantes originais | P/N, diâmetro e curso do botão, posição dos LEDs, dimensões e espessuras dos alto-falantes e antenas, alcance dos cabos. |
| Carregador e jack DC | Fonte de reposição compatível com o jack original | P/N, símbolo de polaridade, diâmetros externo e interno, comprimento de inserção, pino central ou identificação, tamanho do corpo do plugue e folga da régua. |

O diâmetro de **9,4 mm** no CAD é a abertura da parede para o conjunto do plugue DC. O jack DC redondo já foi identificado no item 1 do manual e nas fotos laterais, junto à saída de ar. As dimensões do barril e a polaridade precisam ser confirmadas à parte, pela fonte original ou pela ficha do P/N. O [gabarito 1:1](gabarito-apoios-1-1.svg) contém coordenadas provisórias. Os apoios da bateria e a portinhola do SSD têm divergências identificadas no [relatório dimensional](../reports/Medidas%20do%20Vision%20R15.md). [Ficha técnica do R716512AI-15](https://www.ourilandiadonorte.pa.leg.br/transparencia-legislativo/receitas-despesas/licitacoes/lic_2025/proc_005_ti/prostas_readequadas/douglas-roberto/ft-3002885-ntb-positivo-vision-r15-r716512ai-15-v2-5.pdf/%40%40download/file/FT%203002885%20-%20NTB%20POSITIVO%20VISION%20R15%20R716512AI-15%20v2%205.pdf#page=2) · [Ficha mecânica do SSD](https://www.positivoempresas.com.br/wp-content/uploads/2025/10/FSB0C256G-512G.pdf#page=10)

## Ferramentas de montagem

Paquímetro, chave de precisão compatível com as cabeças originais, identificador de passo métrico ou amostra de rosca conhecida, ferramenta para instalar insertos, e medidor de tomada para comparar o consumo. Para medir o plugue, mantenha a fonte desligada da tomada. Confirme a polaridade na etiqueta ou na ficha da fonte. Se a indicação estiver ilegível, peça a um técnico para verificar.
