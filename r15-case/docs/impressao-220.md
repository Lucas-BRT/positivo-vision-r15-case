# Impressão da v7 em 220 × 220 × 220 mm

A v7 divide a base e a tampa em quatro seções cada. **As emendas entre quadrantes montam por encaixe deslizante**, sem as chapas e as 40 fixações metálicas da v5. A portinhola, a tampa principal e as réguas laterais conservam suas fixações removíveis e independentes. Os cortes da tampa passam fora da portinhola e da grelha do cooler. Os cortes dianteiros e traseiros têm X distintos e terminam na divisão longitudinal, formando dois encontros em T. Pequenos trechos diagonais afastam as transições dos próprios trilhos.

## Como a junta funciona

![Chave e trilhos pelo lado inferior da emenda](../previas/junta-deslizante.png)

Cada chave tem duas nervuras trapezoidais de **cauda de andorinha**, uma de cada lado da emenda. A boca mais larga permite encaixar as nervuras com as peças pousadas. Ao deslizar até o fim, os flancos do trilho capturam as cabeças e resistem à separação lateral e à abertura entre os quadrantes. O batente limita o avanço. O atrito entre chave e trilho retém a chave no sentido de retirada. Use as variantes de ajuste e teste se ela fica no lugar antes da montagem final. A chave pode ser trocada separadamente se desgastar.

Há **oito chaves na base e oito na tampa**. Na v7, elas têm corpo afunilado na pega e pé alargado na transição da nervura para o corpo. As juntas da tampa têm reforços triangulares nos flancos e um ressalto sobre o trilho. A espessura nominal de material diretamente acima do trecho estreito passou de 1,12 para cerca de 1,97 mm, nas regiões sob o ressalto. O piso ganhou **1,5 mm pelo lado de fora**, somando 4 mm na região plana, para receber os trilhos com material acima deles. Os trilhos têm profundidade nominal de 1,88 mm. As chaves projetam cerca de 2 mm do piso ou da face inferior da tampa. A posição nominal dos componentes e das portas segue a v5.

## Lista de impressão

| Arquivo | Quantidade |
|---|---:|
| `base-esquerda-frente.stl`, `base-esquerda-tras.stl`, `base-direita-frente.stl`, `base-direita-tras.stl` | Uma de cada |
| `tampa-esquerda-frente.stl`, `tampa-esquerda-tras.stl`, `tampa-direita-frente.stl`, `tampa-direita-tras.stl` | Uma de cada |
| `chave-firme.stl`, `chave-nominal.stl`, `chave-livre.stl` | Uma de cada para teste. Depois, 16 chaves do ajuste escolhido |
| `lateral-hdmi.stl`, `lateral-energia.stl`, `portinhola.stl` | Uma de cada |
| `amostra-junta-esquerda.stl`, `amostra-junta-direita.stl` | Uma de cada para testar o encaixe |
| `amostra-inserto.stl` | Uma para testar os insertos das fixações removíveis |

A chave mede **19,4 × 24 × 3,65 mm**. As folgas CAD em cada flanco da nervura são **0,12 mm (firme), 0,24 mm (nominal) e 0,36 mm (livre)** em X local do trilho. Elas servem de ponto de partida e dependem da primeira camada e da calibração. A abertura nominal entre quadrantes é **0,25 mm**. [Prusa, folgas e orientação para FDM](https://help.prusa3d.com/article/modeling-with-3d-printing-in-mind_164135)

Os arquivos `base.stl` e `tampa.stl` são opções monolíticas para mesas maiores. A maior largura entre as seções da case é de aproximadamente 204,5 mm. A régua de 209 mm deixa 5,5 mm em cada ponta se estiver centrada numa mesa de 220 mm. Confirme as margens da impressora e do fatiador.

## Montagem e manutenção

1. Imprima os dois corpos de prova e as três chaves com o mesmo PETG, perfil e orientação do trabalho final. Apoie a face larga das chaves na mesa. Confira no fatiador se o teto do trilho precisa de suporte ou pode ser impresso como ponte. Limpe rebarbas na entrada antes de testar.
2. Junte as duas peças sobre uma superfície plana. Alinhe os dois trilhos, introduza a chave pela entrada larga e deslize na direção do trecho estreito até o batente. Escolha uma chave que deslize com pressão do dedo e não volte sozinha quando você inclinar e manusear a amostra. Se todas entrarem frouxas ou travarem, ajuste `folgas_chave` em [cotas.json](../cad/cotas.json).
3. Monte separadamente a base e a tampa, sempre pela face onde os trilhos ficam expostos. Na base, coloque os trilhos para cima temporariamente e depois vire o conjunto para a posição de serviço. Na tampa, vire a peça com a face externa para baixo e deslize as chaves antes de fechar a case. O furo na ponta da chave dá pega para puxá-la de volta à entrada.
4. Confira se os quatro pés adesivos mantêm a base apoiada sem que as chaves toquem na mesa. Com um pé de 5 mm, o rebaixo de 0,8 mm deixa aproximadamente 4,2 mm abaixo do piso antes da compressão. Inspecione o encaixe após vários ciclos de montagem e depois de um teste térmico acompanhado. Não carregue a primeira montagem pela tampa ou pelas laterais.
5. Para revisar RAM ou SSD, abra só a portinhola. Para retirar a eletrônica, solte a tampa e as réguas de portas nos seus próprios pontos de fixação. Para trocar um quadrante, trabalhe com a case vazia e retire as chaves dos trechos que o prendem.

As chaves ainda precisam de teste físico de força e retenção, especialmente com a case aquecida. A posição dos apoios da bateria e das placas, a altura das portas e o acesso ao parafuso do SSD continuam provisórios. Confira o [relatório dimensional](../../reports/Medidas%20do%20Vision%20R15.md) e a [lista de materiais](lista-de-materiais.md).

[Montada](../modelos/montada.glb) · [Explodida](../modelos/manutencao.glb) · [Detalhe da junta](../modelos/junta-deslizante.glb)


## Comparar a v7 com a v6

Use o mesmo rolo, configuração, orientação e temperatura nas duas impressões. Teste a montagem e a retirada da chave separadamente da flexão. Para flexão, apoie a base nos quatro pés e distribua um peso inerte equivalente ao da eletrônica. Meça a deflexão no centro e a abertura das emendas, e repita na temperatura esperada de serviço. Para torção, simule apoio desigual com um calço estável sob um pé e mantenha a eletrônica fora da case durante a comparação. Confira trincas, deformação residual e recuo das chaves após ciclos de uso. O CAD verifica geometria, e esses ensaios é que permitem comparar rigidez e retenção. [Pesquisa e limites dos estudos](../../reports/Geometria%20estrutural%20em%20PETG.md)
