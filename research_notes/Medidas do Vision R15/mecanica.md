# Geometria e chassi do Vision R15

## Quais dimensões e detalhes mecânicos se confirmam?

### Takeaway

A ficha oficial publicada em licitação e o manual confirmam a envolvente externa do notebook completo, além da orientação das portas e a existência de botão independente. Nenhuma destas fontes entrega desenho de montagem cotado.

### Cited Findings

- A ficha Positivo do Vision R15 R716512AI-15, SKU 3002885, confirma 359 × 241,5 × 19,6 mm (largura × profundidade × altura), bateria integrada Li-polímero de três células, 55 Wh e 4825 mAh, fonte 19 V / 3,42 A e botão de ligar independente. [Ficha da Positivo em licitação de Ourilândia do Norte](https://www.ourilandiadonorte.pa.leg.br/transparencia-legislativo/receitas-despesas/licitacoes/lic_2025/proc_005_ti/prostas_readequadas/douglas-roberto/ft-3002885-ntb-positivo-vision-r15-r716512ai-15-v2-5.pdf/%40%40download/file/FT%203002885%20-%20NTB%20POSITIVO%20VISION%20R15%20R716512AI-15%20v2%205.pdf#page=2)
- A mesma envolvente de 359 × 241,5 × 19,6 mm consta na documentação do R58512AI-15 e no manual N15EPE AMD v3. [Ficha R58512AI-15, pp. 66–67](https://www.marmeleiro.pr.gov.br/arquivos/licitacoes/071024_1728310004-5%20-%20Sess%C3%A3o%20P%C3%BAblica%20-%20Parte%2002.pdf#page=67) · [Manual Positivo N15EPE AMD v3](https://static.meupositivo.com.br/manuais/MATRIZ_manualusuario_NTB_Positivo_N15EPE_AMD-VisionR15_v3.pdf#page=5)
- O manual N15EPE AMD v4 identifica DC-in, USB-A 2.0, slot SD e áudio 3,5 mm no lado esquerdo do notebook em uso, e USB-C, dois USB-A 3.2 Gen 1, HDMI e Kensington no lado direito. Ele mostra botão/LEDs/alto-falantes na região superior e não cota o perfil dos conectores. [Manual Positivo N15EPE AMD v4, lateral esquerda](https://static.meupositivo.com.br/manuais/MATRIZ_manualusuario_NTB_Positivo_N15EPE_AMD-VisionR15_v4.pdf#page=4) · [Lateral direita](https://static.meupositivo.com.br/manuais/MATRIZ_manualusuario_NTB_Positivo_N15EPE_AMD-VisionR15_v4.pdf#page=5)
- O review do R15 Ryzen 5 5500U relata onze parafusos de remoção da cobertura inferior, entrada de ar por essa tampa e saída de ar na lateral esquerda. Também confirma leitor de SD de tamanho convencional. A descrição não especifica diâmetros nem comprimentos dos parafusos. [Teste EscolhaSegura](https://escolhasegura.com.br/positivo-vision-r15-e-bom-vale-a-pena-review/#construcao-e-conectividade)
- Encontrei listagem identificada como base superior com teclado do Vision R15, referência comercial 6403, sem desenho cotado ou versão de placa. A Positivo permite identificar/cotar peças avulsas por modelo e número de série junto ao suporte. [Listagem Big Alves](https://www.bigalvesinformatica.com.br/carcaca-2/carcaca-note-base-superior-c-teclado-positivo-vision-r15-preto-seminovo) · [Canal oficial de peças](https://suporte.meupositivo.com.br/hc/pt-br/articles/58423714602779-Onde-comprar-pe%C3%A7as-e-acess%C3%B3rios-para-o-meu-produto)

### Inferences

- Com as peças do notebook orientadas conforme a face inferior fotografada, os lados do CAD ficam espelhados em relação ao uso normal do notebook. Transcrever pela ordem física manual e pelas fotos do usuário, sem trocar a identificação da lateral.
- Entrada de ar por cima na carcaça v3 pode corresponder funcionalmente à entrada por baixo original se o conjunto ficar invertido. Deve-se verificar qual face do blower está exposta, alinhamento com o radiador, folga à tampa e recirculação na junta. Os 11 parafusos originais da tampa não são os pontos de montagem das placas nem requisito para replicar a tampa.
- A dimensão total é uma checagem de plausibilidade e não uma cota do miolo. O tamanho não revela espessura de parede original, projeção de plugues nem altura dos ressaltos.

### Gaps

- Sem desenho oficial público de serviço ou mecânica com os centros XY, cotas Z, contornos da placa-mãe, placa auxiliar e bateria, fixações do blower/alto-falantes, roscas ou comprimento dos parafusos. Folhas de especificações, análise em vídeo e anúncios pesquisados não resolvem estes valores.
- A etiqueta SKU/PN e a revisão serigrafada da unidade ainda precisam de leitura. Relato de outro Vision R15 identifica N15EPE-S, versão 11216385, no R716512BI-15. Isso reforça a checagem de revisão, sem comprovar que os centros mudaram. [Relato com DMI](https://plus.diolinux.com.br/t/bios-do-positivo-vision-r15/83968/11)

## Certificação e fontes de fotos internas

### Takeaway

O número Anatel citado para o R15 corresponde ao módulo de rádio, e uma certificação FCC de outra marca liga explicitamente um chassi relacionado ao código N15EPE-R-EDao. Esta é uma pista de referência visual, sem confirmação de equivalência mecânica com a unidade Positivo.

### Cited Findings

- A ficha do R58512AI-15 cita 06962-23-11470, compartilhado com os Vision i15 e VAIO. Documentação do certificado e manual VAIO ligam esse número ao módulo FN-Link 6221M-PUC. [Ficha R15](https://www.marmeleiro.pr.gov.br/arquivos/licitacoes/071024_1728310004-5%20-%20Sess%C3%A3o%20P%C3%BAblica%20-%20Parte%2002.pdf#page=66) · [Documentos do módulo em licitação](https://www.nazarepaulista.sp.gov.br/public/admin/globalarq/licitacao/arquivo/4ebf4529c1b1eea54f6571ab9d8f8be5.pdf#page=4) · [Manual VAIO](https://www.positivoempresas.com.br/wp-content/uploads/2025/12/Manual_VAIO_FE16.pdf#page=16)
- O relatório de antenas de 26/02/2025 para o notebook M&M QL15R5BM (FCC ID 2BLU9-QL15R5BM) nomeia o projeto N15EPE-R-EDao motherboard-6221 module, descreve chassi plástico de 15 polegadas e duas antenas FPC, uma identificada BT/5G Wi-Fi e a outra 2,4 GHz. A página 3 é o layout dessas antenas. [Relatório técnico](https://device.report/m/fac166d9c2f35ed3c57bc9fc236fea49a33ad1f35960cd043fb77023653a79c9.pdf#page=3)
- O índice FCC lista ensaio de fotos internas de 12 páginas e uma declaração de diferenças entre modelos; o candidato é o M&M QL15R5BM, sem nome Positivo no cadastro. A conferência da galeria ficou incompleta porque a recuperação do PDF das fotos falhou. [Índice das fotos internas](https://fccid.io/document/8228983) · [Declaração de variantes no cadastro](https://fccid.io/2BLU9QL15R5BM/Letter/Letter-of-declaration-model-difference-8228985)
- Vídeo identificado como Vision R15 sem M mostra acesso ao M.2 na descrição/transcrição e é uma segunda referência visual potencial, mas não há indicação de régua ou remoção completa de ambas as placas na transcrição. [Vídeo MW Informática](https://www.youtube.com/watch?v=j36cI6K7SGY) · [Transcrição](https://pickscribe.com/v/j36cI6K7SGY)

### Inferences

- Comparar fisicamente antenas, marcação da placa e pontos de fixação antes de usar medidas do QL15R5BM. O manual do R15 e as fotos originais do usuário têm precedência sobre um chassi de outra marca.
- Uma foto perpendicular da peça sem componentes com escala fixa no mesmo plano pode fechar coordenadas XY e validar o gabarito impresso. Uma foto lateral com régua ou medidas de paquímetro continua necessária para as cotas Z, rebaixos e parafusos.

### Gaps

- Não foi possível confirmar por imagens as dimensões das FPC da unidade Positivo, seu posicionamento original, suas folgas e comprimento dos cabos. Não foi possível confirmar que o invólucro e os ressaltos do QL15R5BM sejam intercambiáveis com o Vision R15.
