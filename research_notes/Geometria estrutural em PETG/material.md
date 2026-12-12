# PETG por FFF na carcaça

## O que orientação e modo de carga mudam?

### Takeaway

A resistência de um corpo de prova maciço à tração não é a resistência da tampa, de um trilho fino ou da junção sob flexão. Na literatura, o desempenho das interfaces depende fortemente da orientação e muda de acordo com o ensaio.

### Cited Findings

- Em PETG sem reforço, ASTM D638, 100% retilíneo, camada de 0,2 mm, bico de 0,4 mm a 240 °C, três corpos de prova por grupo, a resistência última foi 41,68 ± 1,56 MPa com o raster no eixo de carga contra 12,26 ± 0,14 MPa transversal na configuração do estudo. A compressão mudou menos, de 69,42 ± 0,85 para 62,64 ± 2,26 MPa (ASTM D695). A tenacidade à fratura de modo I caiu aproximadamente pela metade (ASTM D5045). [Anisotropy and Defect Tolerance of FFF-Manufactured PETG, tabelas 1–4](https://www.mdpi.com/2076-3417/16/19/9401)
- Uma comparação de duas impressoras abertas com PETG, raster de 0°, ±45° e 90°, 100% retilíneo e ASTM D638, usa 23 ± 2 °C e amostras recém-impressas. A combinação de impressora e orientação alterou o resultado. A amostra tem duas repetições por condição e o experimento não testa flexão, juntas ou envelhecimento. [Experimental Analysis of Layer Orientation Effects in FFF with PETG](https://www.mdpi.com/2504-4494/10/2/64)
- Um estudo de impressão com mudança de temperatura, velocidade, densidade e orientação observa diferenças mesmo para PETG de mesma fonte. Os autores explicitamente não ensaiaram flexão ou adesão entre camadas. [Effects of fused filament fabrication parameters on tensile performances](https://link.springer.com/article/10.1007/s44245-025-00158-8)

### Inferences

- Usar superfícies de apoio largas que carreguem em contato e cisalhamento, reduzir a alavanca que abre os lábios da junta e aplicar filetes onde as nervuras terminam. A orientação do corpo de prova deve repetir a posição real na mesa. Verificar no fatiador se raízes, paredes e pontos de engate têm trajetórias contínuas.
- Para case de mesa, as cargas de teste mais representativas são flexão entre pés, abertura por torção e puxão perpendicular ao plano nas emendas. Aplicar o valor de 41,68 MPa à área nominal do encaixe seria uma extrapolação indevida.

### Gaps

- Sem ensaio na geometria e no PETG do projeto, não se conhece tensão admissível, limite de peso, vida útil, queda permissível ou fator de segurança da carcaça.

## Triângulos, favo e perfis de reforço têm benefício comprovado?

### Takeaway

Triângulos servem para travar caminhos de carga em um painel, mas a forma do preenchimento no fatiador não prevê automaticamente a resistência de uma carcaça. A escolha depende da diferença entre rigidez e ruptura, do modo de carga e da geometria do ensaio.

### Cited Findings

- Em tração ISO 527-2 a 23 ± 2 °C, com 30% de preenchimento, o PETG hexagonal alcançou 18,54 ± 0,67 MPa, o linear 16,99 ± 0,52 MPa e o triangular 14,15 ± 0,70 MPa. Triangular e linear exibiram maior módulo medido que o hexagonal. Em microscopia, os autores associam os vértices agudos do padrão triangular a concentrações de tensão. Os autores restringem a comparação de topologias ao regime de 30%; para o linear, 100% atingiu 31,35 ± 0,33 MPa. [Mechanical and Microstructural Response to Variable Infill, tabelas 3 e 5](https://www.mdpi.com/2073-4360/18/5/654)
- Outro ensaio comparou triângulo, grade, octeto e hexágono nas densidades nominais de 25 a 100%, com um perfil e corpos distintos. A 25%, triângulo e grade ficaram quase empatados (21,12 e 21,06 MPa); o triângulo chegou a 31,05 MPa a 100% nominal, contra 27,05 MPa para a grade. A divergência com o ensaio de 30% ilustra a dependência do protocolo, do fatiamento e da seção. [Mechanical Properties of 3D-Printed PETG Samples, Results §3.1](https://iieta.org/node/15751)
- Em painéis sanduíche com seis núcleos de PETG impresso, o núcleo pentagonal liderou em flexão (23,2 MPa e 322 N) e o núcleo hexagonal em tração (24,8 MPa). O estudo não testou núcleo triangular nem as juntas abertas da case. [Influence of lattice-core geometry on FDM-printed PETG sandwich panels](https://link.springer.com/article/10.1186/s44147-026-01164-7)

### Inferences

- É mais útil desenhar nervuras CAD curtas, diagonais e conectadas a perímetro ou apoios que mudar a textura do infill do painel inteiro. Aumentar a altura da seção em pontos críticos e usar transições arredondadas é uma hipótese de melhora de rigidez em flexão; conferir folga interna e medir a deformação do conjunto.
- Emenda em T deslocada evita fazer quatro extremidades coincidirem. Material contínuo entre dois pontos de apoio reduz o número de interfaces no caminho da carga. Costura longa no formato triangular pode transferir flexão para as extremidades finas e tornar montagem/tolerância piores.
- Para comparar duas variantes, manter material, massa ou consumo de filamento, condições de impressão, apoio e tipo de carga iguais. Testar primeiro submontagens reais da junta e depois o conjunto inteiro.

### Gaps

- Os estudos citados não comparam diretamente painéis grandes com juntas removíveis, nervuras externas ou o layout do Positivo. Não há base para prometer ganho percentual, nem para escolher triangular, hexagonal ou gyroid como regra universal.

## Por que o calor e o tempo importam para o encaixe?

### Takeaway

PETG sofre fluência sob carga sustentada. Uma peça que entra firme no dia da montagem pode perder pré-carga durante o uso. Temperatura e desenho precisam ser avaliados separadamente para a aplicação real.

### Cited Findings

- No estudo de fluência sob tração, para tensão igual a 50% da resistência de cada orientação, a deformação de fluência em cinco horas foi cerca de 5% da deformação elástica inicial, e o valor aproximadamente dobrou em vinte horas. A 70%, o valor após cinco horas foi 25% (X) ou 7% (Y) da deformação elástica inicial. Os valores são relativos à deformação imediata e não deformação percentual da peça. Temperatura e umidade não foram investigadas como variáveis controladas. [Viscoelastic Creep of 3D-Printed PETG, §4.3 e conclusões](https://pmc.ncbi.nlm.nih.gov/articles/PMC12349189/)
- Vaňková et al. fizeram ensaios monotônicos e cíclicos de tração e compressão em várias temperaturas, com PETG impresso horizontalmente, 100% de preenchimento e ±45°. O modelo identifica dependência térmica no módulo, escoamento e dano. Isso não oferece uma temperatura segura para os trilhos da case nem descreve a retenção de um engate real. [Polymer, 284, 126295](https://doi.org/10.1016/j.polymer.2023.126295)

### Inferences

- Usar uma trajetória que capture mecanicamente a junta, com retenção independente do aperto, e reservar ao atrito o papel de ajuste. Em um clip, alguma deflexão durante a montagem pode ser útil; para uso contínuo, evitar depender de uma lingueta mantida fletida pela retenção.
- Medir a temperatura nas juntas próximas ao exaustor. Comparar a folga, o deslocamento residual e o recuo da chave em temperatura ambiente e após exposição representativa, usando corpos de prova e massa substituta em vez da placa ou bateria reais. Repetir montagem e desmontagem com o material e processo finais.

### Gaps

- Faltam a temperatura real do encaixe, a história de carga, o tipo de PETG do fabricante, a configuração de extrusão da impressora e um ensaio de ciclo do novo conjunto. Não é possível converter resultados de horas em garantia para meses ou anos.
