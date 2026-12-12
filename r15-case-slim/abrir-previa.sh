#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
model="$PWD/modelos/montada.glb"
if [[ ! -f "$model" ]]; then
    printf '%s\n' 'Gere o modelo com ./gerar-modelos.sh antes de abrir a prévia.' >&2
    exit 1
fi
if command -v f3d >/dev/null; then
    exec f3d --watch "$model"
fi
exec flatpak run io.github.f3d_app.f3d --watch "$model"
