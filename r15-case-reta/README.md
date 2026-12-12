# Case retangular sem bateria (`r15-case-reta`)

Sucede a [`r15-case-slim-v3`](../r15-case-slim-v3/README.md) sem o "apêndice" (aba em L). Modela só o que aparece nas fotos de 12/12: a placa-mãe, o blower, o dissipador e a placa pequena do botão. **A placa auxiliar (USB, cartão, áudio) saiu**, junto com antenas, alto-falantes, aba lateral e grelhas de áudio. Tudo é estimado por foto, **sem validação física**.

- Corpo retangular de **314 × 127 × 29,5 mm** (variante A), em 2 metades por camada com emenda reta em X = +54 mm. A metade maior tem 211 mm e cabe numa mesa de 220 mm, mas com pouca folga.
- Eletrônica centrada no corpo. Esquerda: HDMI, 2 USB-A, USB-C, com recortes nos centros medidos. Direita: 12 fendas de exaustão alinhadas às aletas do blower, a ~3 mm da parede.
- Botão na tampa, sobre a placa pequena (X −120, Y +92), mantendo o flat original.
- Sem a aba, o corpo tem 127 mm de profundidade, contra 202 mm da v2.

| Variante | Diferença |
|---|---|
| [`a-padrao`](a-padrao/) | altura extra de 6 mm, grelha Ø60 sobre o blower |
| [`b-baixa`](b-baixa/) | altura extra de 2 mm |
| [`c-ventilada`](c-ventilada/) | grelha Ø72 e 3 fendas sobre o dissipador |

```bash
FORMA=/caminho/para/forma ./gerar-modelos.sh                 # as três
FORMA=/caminho/para/forma RAPIDO=1 ./gerar-modelos.sh a-padrao   # uma, sem GIFs
node ../visualizador/servidor.mjs r15-case-reta/a-padrao        # prévia no navegador
```

As cotas ficam em [`cad/cotas.json`](cad/cotas.json) e as diferenças das variantes em [`cad/variantes.json`](cad/variantes.json).

## Conferir antes de imprimir

1. **Cooler:** posição estimada numa foto com perspectiva (±10 mm). Grelha, fendas de exaustão e apoios do cooler dependem dela.
2. **Apoios da placa:** furos pouco visíveis nas fotos. O lado de baixo da placa não foi fotografado.
3. **Botão:** assume-se que a placa pequena é a do botão, com o botão no centro dela.
4. **Conector que sobra:** as portas do lado direito (USB, cartão) deixam de existir. Se quiser mantê-las, volta o apêndice da v2/v3.
5. A folga entre as aletas do blower e a parede direita é de ~3 mm. Teste térmico antes de fechar.
