#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
forma="${FORMA:-"$HOME/Downloads/sculta-v0.4.6/forma"}"

if ! command -v ffmpeg >/dev/null; then
    printf '%s\n' 'Instale o FFmpeg para gerar os GIFs do README junto com os modelos.' >&2
    exit 1
fi

python3 cad/gerar.py
for part in base tampa portinhola lateral-hdmi lateral-energia amostra-inserto \
    base-{esquerda,direita}-{frente,tras} tampa-{esquerda,direita}-{frente,tras} \
    chave-{firme,nominal,livre} amostra-junta-{esquerda,direita}; do
    "$forma" eval --out "modelos/$part.stl" "cad/$part.forma"
    "$forma" inspect --unit mm "modelos/$part.stl"
done
for scene in montada manutencao junta-deslizante; do
    "$forma" eval --scene --out "modelos/$scene.glb" --render "previas/$scene.png" \
        --view iso --size 1200 "cad/$scene.forma"
done

python3 cad/animar.py "$forma"
