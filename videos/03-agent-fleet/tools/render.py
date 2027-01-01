"""Draw video 03's overlays as transparent PNG bands, one folder per scene.

    uv run --no-project --with playwright python3 render.py CUT.json FACES_DIR OUT_DIR [s1 s2 ...]
    ... s6@7.0   # one frame at 7.0 s, as OUT_DIR/s6.png, for a look

A cut taller than it is wide also gets short.js, with its cue times from short-times.json.
Scene lengths come from cut.json, so a retake with new in and out points needs no edit here.
A frame whose HTML equals the one before it is hard-linked, not drawn again.
"""

import base64
import json
import os
import shutil
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

HERE = Path(__file__).parent
CAST = ["hephaestus", "athena", "hermes", "metis", "argos", "mneme", "elpis"]


def page_html(faces: Path, times: Path, tall: bool) -> str:
    """Return the page with the stylesheet, the portraits and the scenes inlined; a tall cut adds the Short's."""
    css = (HERE / "overlays.css").read_text()
    for i, name in enumerate(CAST, 1):
        data = base64.b64encode((faces / f"{name}-192.webp").read_bytes()).decode()
        css += f"\n.f{i}{{background-image:url(data:image/webp;base64,{data})}}"
    warm = "".join(f'<i class="face f{i}" style="position:absolute;left:-200px"></i>' for i in range(1, len(CAST) + 1))
    code = (HERE / "overlays.js").read_text()
    if tall:
        code += f"\nconst AT = {times.read_text()};\n{(HERE / 'short.js').read_text()}"
    tag = "<html class=tall>" if tall else ""
    return f"{tag}<style>{css}</style><div id=o></div>{warm}<script>{code}</script>"


def main() -> None:
    """Render the scenes, or the stills, named on the command line."""
    cut, faces, out, *names = sys.argv[1:]
    spec = json.loads(Path(cut).read_text())
    fps = spec["fps"]
    length = {c["name"]: round((c["out"] - c["in"]) * fps) for c in spec["clips"]}
    # Checked before anything is drawn: each scene's folder is emptied first, and an empty name is OUT_DIR itself.
    if unknown := [n for n in names if n.partition("@")[0] not in length]:
        sys.exit(f"no such scene in {cut}: {unknown}; it has {', '.join(length)}")
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        width, height = spec["size"]
        page = browser.new_page(viewport={"width": width, "height": height})
        page.set_content(page_html(Path(faces), HERE / "short-times.json", height > width))
        page.wait_for_timeout(400)
        for name in names:
            scene, _, still = name.partition("@")
            if still:
                page.evaluate("([s,t]) => draw(s,t)", [scene, float(still)])
                page.screenshot(path=f"{out}/{scene}.png", omit_background=True)
                continue
            folder = Path(out) / scene
            shutil.rmtree(folder, ignore_errors=True)
            folder.mkdir(parents=True)
            last, drawn = None, 0
            for n in range(length[scene]):
                target = folder / f"{n:04d}.png"
                now = page.evaluate("([s,t]) => html(s,t)", [scene, n / fps])
                if now == last:
                    os.link(folder / f"{n - 1:04d}.png", target)
                    continue
                page.evaluate("([s,t]) => draw(s,t)", [scene, n / fps])
                page.screenshot(path=str(target), omit_background=True)
                last, drawn = now, drawn + 1
            print(f"{scene}: {length[scene]} frames, {drawn} drawn", flush=True)
        browser.close()


if __name__ == "__main__":
    main()
