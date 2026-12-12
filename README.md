# Case para servidor Positivo Vision R15

Cases impressas em 3D para reaproveitar o notebook Positivo Vision R15 (N15EPE, Ryzen 7 5700U) como servidor sem tela nem teclado. Duas variantes, com a mesma base de medidas:

| Pasta | Para quê | Peças grandes | Chaves de emenda |
|---|---|---:|---:|
| [`r15-case`](r15-case/README.md) | Mantém a **bateria** como no-break | 8 painéis | 16 |
| [`r15-case-slim`](r15-case-slim/README.md) | **Sem bateria**, ligado direto no carregador, com botão de energia na tampa | 4 painéis | 6 |

Material compartilhado:

- [`referencia-v2`](referencia-v2/r15-v2.md): medidas estimadas das fotos, que alimentam os recortes de portas e as peças internas das duas variantes.
- [`reports`](reports/): relatório dimensional e pesquisa sobre geometria e resistência do PETG.
- [`research_notes`](research_notes/): fontes e notas dos relatórios.
- [`visualizador`](visualizador/): prévia no navegador. `node visualizador/servidor.mjs r15-case` ou `node visualizador/servidor.mjs r15-case-slim`, depois de `npm ci --prefix visualizador`.

Cada variante tem seu próprio gerador (`cad/gerar.py`), cotas (`cad/cotas.json`), STLs (`modelos/`), prévias e guias (`docs/`). Os dois geradores leem `referencia-v2`.

**Estado:** nada foi validado fisicamente em nenhuma das variantes. As posições dos apoios, os recortes e a térmica dependem de medição na peça real.
