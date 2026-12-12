# Botão de energia, alimentação sem bateria e riscos

## O que mudou ao tirar a bateria

- A bateria, os quatro apoios dela e as guias frontais saíram do modelo. O volume antes ocupado pela bateria (Y −90 a −14 mm) deixou de existir na planta. A frente do corpo recua para Y = −34 mm, com 29 mm de folga até a borda da placa (Y ≈ −2).
- A placa auxiliar (áudio, SD, USB) fica numa **aba** do canto direito, X ≥ +128 mm, que vai até Y = −88 mm. Ela mantém os recortes da lateral de energia.
- O conector da bateria continua na placa-mãe, sem cabo. Deixe-o desconectado e não deixe fio solto tocando a placa.
- Os pés (Ø16 × 0,8 mm) foram para (−149, −14), (−149, +92), (+149, +92) e (+149, −70).
- A lateral esquerda ficou com 125 mm (antes 209) e a direita com 194 mm. Os parafusos frontais das laterais mudaram para Y = −8 (esquerda) e Y = −18 (direita), entre os recortes de portas. Os postes da tampa são (−160, −21), (−160, +103), (+160, +103) e (+139, −62).

> [!WARNING]
> Sem bateria, **qualquer queda de energia desliga a máquina na hora**, sem desligamento limpo. Use um no-break ou filtro com estabilização. Não confirmei que este notebook liga e opera normalmente sem bateria (alguns modelos limitam a CPU ou recusam o boot). **Teste isso com a placa aberta, antes de imprimir.**

## Botão de energia dobrado para a tampa

**O que foi interpretado.** Você disse que dá para dobrar o flat e levar o botão "para cima", perto da direita do slot M.2 e da RAM. Pelas fotos, o M.2 e a RAM ocupam X ≈ −105 a −10 mm. À direita deles, na vista da primeira foto, fica a faixa do lado das dobradiças (Y ≈ +90 a +110). Coloquei o botão **na face superior da tampa, em X = −36, Y = +98**. A posição está em [cotas.json](../cad/cotas.json) (`tampa.botao`) e muda com uma edição. Se você quis outro ponto (por exemplo na lateral traseira), avise.

**O que foi modelado na tampa** (face inferior, voltada para a placa):

| Elemento | Medida | Observação |
|---|---|---|
| Furo passante | Ø7,0 mm | Para o botão do módulo ou uma capa impressa. Ajuste ao botão real |
| Moldura que segura o módulo | 26 × 18 mm, 5 mm de altura, paredes de 2 mm | Cavidade interna de 22 × 14 mm, com rebaixo de 0,6 mm na tampa |
| Saída do flat | 12 mm de largura, na parede voltada para a placa (−Y) | Evita dobrar o flat 90° contra a quina |

As medidas do módulo são **suposições**. Nenhuma foto mostra o botão original nem o flat dele. Imprima primeiro [`amostra-botao.stl`](../modelos/amostra-botao.stl) (44 × 34 × 8 mm), encaixe o módulo real e ajuste `furo`, `moldura` e `cavidade` em [cotas.json](../cad/cotas.json).

**Alcance do flat: é o ponto mais incerto.** Pelo conector rotulado FP-CONN na foto `oxidezap-3063102E`, o flat parte de perto de X ≈ +58, Y ≈ +4. O trajeto reto até a moldura, passando acima da RAM e do dissipador, tem **cerca de 141 mm**, e a dobra de 90° para subir consome mais. Meça o flat solto. Se tiver menos de ~160 mm:

1. Mude `tampa.botao.x`/`y` para mais perto de X = +58 (por exemplo X = +40, Y = +98, ainda fora da janela e da grelha). O trajeto cai para perto de 100 mm.
2. Ou use uma extensão de FFC com o mesmo passo e número de vias.
3. Não estique o flat. Ele rasga na dobra.

A linha laranja na vista explodida mostra o trajeto assumido. Confira que ele não encosta no cobre do dissipador (heatpipe) e nas peças quentes. Uma fita de Kapton entre o flat e o heatpipe é prudente.

## Alimentação direta no carregador

O guia [energia-e-termica.md](../../r15-case/docs/energia-e-termica.md) da variante com bateria continua válido para escolher a fonte, investigar o corte por aquecimento e fazer o teste térmico. Mudanças desta variante:

- Sem a bateria, a fonte original que aquecia e desligava passa a ser o único caminho de energia. **Resolva a fonte antes de imprimir.** Use a original de reposição Positivo com P/N confirmado, ou outra fonte de 19 V com plugue e polaridade comprovadamente iguais. Não encaixe plugue por aparência.
- Nenhum alívio de tração para o cabo DC está modelado. Prenda o cabo da fonte na mesa ou na prateleira para o peso dele não puxar o jack soldado da placa.
- Na BIOS, procure uma opção de "restaurar após falta de energia" (AC power loss). Não sei se a BIOS da Positivo tem isso. Sem ela, o servidor não volta sozinho depois de uma queda.
- A peça redonda amarela ao lado do cooler nas fotos parece ser a **bateria do relógio (RTC/CMOS)**. Ela não está no modelo. Confirme e mantenha-a conectada, com folga de ~Ø20 × 3 mm na posição (≈ X +113, Y +75, estimada).

## Ventilação

A admissão é pela tampa inferior original e a exaustão é pela lateral de energia, X positivo (18 fendas). Na case, a grelha circular sobre o blower e as 18 fendas laterais continuam como na variante com bateria. A altura extra de 6 mm também. A diferença é que há espaço livre à frente do corpo, que ajuda a recirculação, mas **não foi medido nenhum ganho térmico**. Rode o teste térmico do guia acima, com termopar na parede perto do cooler, antes de concluir.
