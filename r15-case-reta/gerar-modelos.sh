#!/usr/bin/env bash
#  Usage: FORM=/path/form./generate-models.sh [variant...] (no arguments generate all)
set -euo pipefail
cd "$(dirname "$0")"
forma="${FORMA:-"$HOME/Downloads/sculta-v0.4.6/forma"}"
variants=("$@")
[[ ${#variants[@]} -gt 0 ]] || variants=(a-padrao b-baixa c-ventilada)
quick="${QUICK:-${RAPIDO:-0}}"   # Set QUICK=1 to skip GIFs

for v in "${variants[@]}"; do
    python3 cad/gerar.py "$v"
    mkdir -p "$v/modelos" "$v/previas"
    for part in base tampa portinhola trava-portinhola lateral-portas lateral-exaustao amostra-inserto amostra-botao \
        base-{esquerda,direita} tampa-{esquerda,direita} \
        chave-{firme,nominal,livre} amostra-junta-{esquerda,direita}; do
        "$forma" eval --out "$v/modelos/$part.stl" "$v/cad/$part.forma" >/dev/null
        "$forma" inspect --unit mm "$v/modelos/$part.stl" | head -3
    done
    for scene in montada manutencao junta-deslizante; do
        "$forma" eval --scene --out "$v/modelos/$scene.glb" --render "$v/previas/$scene.png" \
            --view iso --size 1200 "$v/cad/$scene.forma" >/dev/null
    done
    if [[ "$quick" != 1 ]]; then python3 cad/animar.py "$forma" "$PWD/$v"; fi
done
