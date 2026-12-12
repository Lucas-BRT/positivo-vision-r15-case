# Lista de materiais da variante sem bateria

Esta lista só registra as **diferenças** em relação à [lista da variante com bateria](../../r15-case/docs/lista-de-materiais.md), que tem as especificações completas, o diâmetro dos insertos e as medidas pendentes. [Anúncios e preços de referência](../../r15-case/docs/compras-mercado-livre.md) (pode estar desatualizado).

| Produto | Quantidade | Observação |
|---|---:|---|
| Filamento PETG | 1 rolo de 1 kg para começar | Peças da case com área ~32% menor que a variante com bateria, mas sem estimativa de consumo no fatiador |
| Chaves impressas | 6 (3 na base, 3 na tampa) | Eram 16. Imprima 1 de cada ajuste para teste e depois as 6 do escolhido |
| Pés adesivos de silicone | 4 | Ø14–15 mm, 4–5 mm de espessura. Rebaixo de Ø16 × 0,8 mm. Posições em `pes.pontos` |
| Parafusos M3 de cabeça baixa e insertos térmicos M3 | 10 de cada | Tampa 4, laterais 4, portinhola 2. Igual à variante com bateria |
| Módulo do botão de energia original, com o flat | 1 | Medir o módulo e o comprimento do flat ([detalhes](sem-bateria.md)). Se o flat não alcançar, extensão de FFC com o mesmo passo e número de vias |
| Fita de Kapton | 1 rolo | Isolar o flat do heatpipe e fixá-lo na rota |
| Fonte de 19 V | 1 | Original de reposição Positivo ou compatível comprovada. Detalhes em [energia-e-termica.md](../../r15-case/docs/energia-e-termica.md) |
| No-break ou filtro com estabilização | 1 | Sem bateria, a queda de energia desliga o servidor sem aviso |
| Abraçadeira ou grampo de cabo | 1–2 | Alívio de tração do cabo DC. **Não está modelado** |

**Não comprar:** bateria, suportes de bateria. O conector da bateria na placa fica sem uso.

O gabarito de apoios mudou: o círculo azul da bateria saiu e o contorno em L foi desenhado em escala 1:1 em [gabarito-apoios-1-1.svg](gabarito-apoios-1-1.svg).
