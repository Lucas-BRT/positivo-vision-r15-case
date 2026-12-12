"""Renderiza animações isométricas das cenas que também geram os arquivos GLB."""
import os
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory

ROOT = Path(sys.argv[2]).resolve() if len(sys.argv) > 2 else Path(__file__).resolve().parent.parent
FRAME_COUNT = 36
FRAME_SIZE = 640
FRAME_RATE = 12
PART_NAME = re.compile(r"^([a-zA-Z][a-zA-Z0-9_]*)\s*=", re.MULTILINE)


def render_animation(forma, scene):
    source = (ROOT / "cad" / f"{scene}.forma").read_text()
    names = tuple(dict.fromkeys(PART_NAME.findall(source)))
    if not names:
        raise ValueError(f"{scene}: nenhuma peça para animar")

    destination = ROOT / "previas" / f"{scene}.gif"
    with TemporaryDirectory(dir=destination.parent) as temporary:
        frames = Path(temporary)

        def render(index):
            angle = index * 360 / FRAME_COUNT
            rotation = "\n".join(f"{name} = {name} | rot(0,0,{angle})" for name in names)
            frame = frames / f"{index:03}.png"
            result = subprocess.run(
                [forma, "render", "--scene", "--view", "iso", "--size", str(FRAME_SIZE),
                 "--out", str(frame), "-"],
                input=source + "\n" + rotation + "\n", text=True, capture_output=True,
            )
            if result.returncode:
                raise RuntimeError(f"{scene}, quadro {index}: {result.stderr or result.stdout}")

        with ThreadPoolExecutor(max_workers=min(6, os.cpu_count() or 1)) as pool:
            list(pool.map(render, range(FRAME_COUNT)))

        temporary_gif = frames / destination.name
        palette = (
            "crop=640:520:0:60,split[frames][colors];"
            "[colors]palettegen=max_colors=96[palette];"
            "[frames][palette]paletteuse=dither=sierra2_4a"
        )
        subprocess.run(
            ["ffmpeg", "-hide_banner", "-loglevel", "error", "-filter_complex_threads", "1",
             "-framerate", str(FRAME_RATE), "-i", str(frames / "%03d.png"),
             "-filter_complex", palette, "-loop", "0", str(temporary_gif)],
            check=True,
        )
        temporary_gif.replace(destination)
    print(f"Animação atualizada: {destination.relative_to(ROOT)}", flush=True)


if __name__ == "__main__":
    for scene_name in ("montada", "manutencao"):
        render_animation(sys.argv[1], scene_name)
