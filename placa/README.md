# Placa-mãe do Vision R15 (N15EPE), modelo isolado

Primeira versão **preliminar**, feita só com fotos. Serve para planejar a case, não para fabricar.

![Vista de topo](previas/placa-topo.png)

- Modelo: [`modelos/placa.glb`](modelos/placa.glb). Fonte: [`cad/componentes.json`](cad/componentes.json), gerado por `python3 cad/gerar.py`.
- Placa de 229 × 83 mm, com a face dos componentes para cima. X corre ao longo da placa a partir das portas, Y a partir da borda da dobradiça, Z para cima.
- Identificação na serigrafia: `N15EPE-POWER-FPC-V1`, `CYD-2P026198`; flat `N15EPE-AB528_USB_BOARD_FPC_V1.0`; controlador ITE IT8987E; cooler YINGFAN 3E6 (5 V, 0,5 A).

## Como foi medido

- A foto de base é a [`oxidezap-EB80E892`](fotos/oxidezap-EB80E892.jpg), que tem um SSD M.2 2280 (80 mm) ao lado da placa. As demais (`placa/fotos/`) serviram para identificar peças.
- Escala na imagem recortada e ampliada: **8,28 px/mm**. Conferi por dois caminhos independentes:
  - O espaço entre os apoios M.2 2280 e 2242 deu 36,6 mm, contra os 38 mm da norma.
  - O espaçamento entre HDMI, USB-A, USB-A e USB-C bateu com o do manual (±1 mm).
- Os dois módulos de RAM (69,6 mm) deram 67,6 mm, o que sugere cerca de 3% de erro.
- Cada peça em `componentes.json` tem a coluna `confianca`. As posições XY das portas, do M.2 e da RAM são as mais confiáveis. As alturas (Z) são quase todas estimadas ou tiradas de norma.

## O que está faltando

- Contorno real da placa (recortes, cantos, entalhes). Está como retângulo.
- Furos de fixação da placa e posição dos parafusos. Não apareceram nas fotos.
- Espessura da placa (assumi 1,0 mm) e alturas reais dos conectores, medidas de lado.
- Região do dissipador: a posição do CPU, o trajeto real do tubo de calor e a altura. O tubo está como duas barras.
- Os conectores flat menores (`fpc_a` a `fpc_d`), que têm função e pinagem desconhecidas.
- O lado de baixo da placa, que não foi fotografado.

Para fechar: uma foto de topo (câmera paralela, sem flash direto) com uma régua ao lado e fotos de perfil das bordas. Medidas com paquímetro bastam para corrigir a escala e as alturas.
