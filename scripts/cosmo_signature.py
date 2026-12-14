"""Draw Gabriel's signature: two little pixel-art Cosmos that hop together and high-five, nose to nose.

Writes an animated GIF that plays once (like GitHub's high-five Mona), plus an SVG and a PNG of the last frame.

Usage: python scripts/cosmo_signature.py [out_dir]   (default: the repo root)
Edit the half-sprite below (it is mirrored left to right) and rerun.
"""
from __future__ import annotations

import sys
from pathlib import Path

PALETTE = {
    "O": "#4A3428",  # outline
    "W": "#FFFDF8",  # white coat
    "S": "#EFE6D8",  # coat shade
    "T": "#D0934F",  # tan ears and face patches
    "D": "#F2B8B0",  # inner ear
    "K": "#2A1B14",  # eyes, mouth
    "P": "#D98890",  # pink nose
    "B": "#F9C0CB",  # blush
    "Y": "#F5C542",  # sparkles
}

# One Cosmo in profile, sitting, facing right, one front paw raised. The second one is its mirror image.
SPRITE = [
    "................O",
    ".........O.....OTO",
    "........OTO....OTO",
    "........OTO...OTDTO",
    "........OTTO..OTDTO",
    "........OTDTO.OTDDTO",
    "........OTDTTOOTDDTO",
    "........OTDDTTTTDDTO",
    "........OTTTTTTTTTWO",
    "........OTTTTTTTTWWO",
    "........OTTTTTKTTWWWOO",
    "........OTTTTTKTWWWWWWOO",
    "........OWTTTTTWWWWWWWPPO",
    ".........OWBBTWWWWWWWWPPO",
    ".........OWWWWWWWWOOOOOO",
    "..OOO.....OWWWWWWWO",
    ".OWWWO....OWWWWWWWO.OOO",
    ".OWOOWO..OWWWWWWWWWWWWWO",
    "..O..OWOOWWWWWWWWWWWWWWO",
    "......OWWWTTWWWWWWWOOOO",
    "......OWWTTTWWWWWWWO",
    ".....OWWWWTWWWWWWWWO",
    ".....OWWWWWWWOWWOWWO",
    ".....OWWWWWWWOWWOWWO",
    ".....OWWWWWWWOWWOWWO",
    ".....OWWWSWWWOWWOWWO",
    ".....OOOOOOOOOOOOOOO",
]
# The small raised front paw for the high-five, drawn over columns 19-25 of the arms-down pose.
PAW_UP = {
    16: "OOOOOO ",
    17: "WWWWWWO",
    18: "WWWWWO ",
    19: "OOOOO  ",
}
WIDTH = 26  # one column more than the sprite so the paw tips can reach the middle
HAPPY = [(10, 14, "K"), (11, 13, "K"), (11, 14, "T"), (11, 15, "K")]  # eye closed in a smile


def cosmo(happy: bool = False, mirrored: bool = False, arm: str = "five") -> list[list[str]]:
    """arm: "down" (both front paws on the ground), "mid" (paw lifted) or "five" (paw out for the high-five)."""
    rows = [list(r.ljust(WIDTH, ".")) for r in SPRITE]
    if arm in ("down", "five"):  # take the lifted paw away
        for y, xs in ((16, range(19, 23)), (17, range(20, 24)), (18, range(20, 24)), (19, range(20, 23))):
            for x in xs:
                rows[y][x] = "."
        rows[17][19] = rows[18][19] = "O"
    if arm == "five":
        for y, line in PAW_UP.items():
            for i, c in enumerate(line):
                if c != " ":
                    rows[y][19 + i] = c
    if happy:
        for y, x, c in HAPPY:
            rows[y][x] = c
    return [row[::-1] for row in rows] if mirrored else rows


PAD_X, PAD_TOP, GAP = 3, 2, -1  # GAP -1: the two paw tips share one outline pixel, paw to paw
SCENE_W, SCENE_H = PAD_X * 2 + WIDTH * 2 + GAP, PAD_TOP + len(SPRITE) + 1
MID = PAD_X + WIDTH - 1  # the column where the paws meet
SPARKLES_NEAR = [(MID, PAD_TOP + 15), (MID, 9), (MID - 2, 7), (MID + 2, 6)]
SPARKLES = SPARKLES_NEAR + [(MID, 4), (MID - 4, 4), (MID + 4, 3), (MID - 1, 1), (1, 12), (3, 8), (6, 5),
                            (SCENE_W - 2, 11), (SCENE_W - 4, 7), (SCENE_W - 7, 4)]


def scene(apart: int = 0, lift: tuple[int, int] = (0, 0), happy: tuple[bool, bool] = (True, True),
          sparkles: list[tuple[int, int]] | None = None, arm: str = "five") -> list[list[str]]:
    """Both dogs, each `apart` pixels back from the high-five pose and `lift` pixels up (a hop)."""
    grid = [["."] * SCENE_W for _ in range(SCENE_H)]
    dogs = ((PAD_X - apart, lift[0], cosmo(happy[0], arm=arm)),
            (PAD_X + WIDTH + GAP + apart, lift[1], cosmo(happy[1], mirrored=True, arm=arm)))
    for ox, up, dog in dogs:
        for y, row in enumerate(dog):
            for x, c in enumerate(row):
                if c != "." and 0 <= ox + x < SCENE_W:
                    grid[PAD_TOP - up + y][ox + x] = c
    for x, y in SPARKLES if sparkles is None else sparkles:
        if 0 <= x < SCENE_W and grid[y][x] == ".":
            grid[y][x] = "Y"
    return grid


def frames() -> list[tuple[list[list[str]], int]]:
    """The animation: sit apart, hop in, raise a paw, high-five, sparkle. (grid, ms) per frame; the last one stays."""
    none: list[tuple[int, int]] = []
    calm = (False, False)
    return [
        (scene(3, sparkles=none, happy=calm, arm="down"), 500),
        (scene(3, (1, 0), sparkles=none, happy=calm, arm="down"), 120),
        (scene(2, (2, 2), sparkles=none, happy=calm, arm="down"), 120),
        (scene(1, (1, 1), sparkles=none, happy=calm, arm="down"), 120),
        (scene(0, sparkles=none, happy=calm, arm="down"), 120),
        (scene(0, sparkles=none, happy=calm, arm="mid"), 100),
        (scene(0, sparkles=SPARKLES_NEAR), 180),
        (scene(0), 1200),
    ]


def to_svg(grid: list[list[str]], title: str = "Two little pixel-art Cosmos high-fiving") -> str:
    h, w = len(grid), len(grid[0])
    rects = []
    for y, row in enumerate(grid):
        x = 0
        while x < w:
            c = row[x]
            run = 1
            while x + run < w and row[x + run] == c:
                run += 1
            if c != ".":
                rects.append(f'<rect x="{x}" y="{y}" width="{run}" height="1" fill="{PALETTE[c]}"/>')
            x += run
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w * 6}" height="{h * 6}" '
            f'shape-rendering="crispEdges" role="img" aria-label="{title}"><title>{title}</title>' + "".join(rects) + "</svg>\n")


def to_png(grid: list[list[str]], path: Path, scale: int = 12) -> None:
    from PIL import Image

    h, w = len(grid), len(grid[0])
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    for y, row in enumerate(grid):
        for x, c in enumerate(row):
            if c != ".":
                v = PALETTE[c].lstrip("#")
                img.putpixel((x, y), (int(v[0:2], 16), int(v[2:4], 16), int(v[4:6], 16), 255))
    img.resize((w * scale, h * scale), Image.NEAREST).save(path)


def to_gif(path: Path, scale: int = 2) -> None:
    """Plays once and stops on the last frame (no loop block), transparent background."""
    from PIL import Image

    keys = list(PALETTE)
    pal = [0, 0, 0] + [int(PALETTE[k][i:i + 2], 16) for k in keys for i in (1, 3, 5)]
    imgs, durations = [], []
    for grid, ms in frames():
        img = Image.new("P", (SCENE_W, SCENE_H), 0)
        img.putpalette(pal + [0] * (768 - len(pal)))
        img.putdata([0 if c == "." else keys.index(c) + 1 for row in grid for c in row])
        imgs.append(img.resize((SCENE_W * scale, SCENE_H * scale), Image.NEAREST))
        durations.append(ms)
    imgs[0].save(path, save_all=True, append_images=imgs[1:], duration=durations, transparency=0, disposal=2)


def main() -> None:
    root = Path(__file__).resolve().parent.parent
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else root
    out.mkdir(parents=True, exist_ok=True)
    grid = scene()
    (out / "cosmo-signature.svg").write_text(to_svg(grid), encoding="utf-8")
    to_png(grid, out / "cosmo-signature.png")
    to_gif(out / "cosmo-signature.gif")
    # The snippet pages paste in: loads the hosted signature, with today's GIF inline as the fallback.
    import base64, html
    b64 = base64.b64encode((out / "cosmo-signature.gif").read_bytes()).decode()
    snippet = (root / "snippet.template.html").read_text(encoding="utf-8").replace("__B64__", b64)
    (out / "snippet.html").write_text(snippet, encoding="utf-8")
    page = (root / "index.template.html").read_text(encoding="utf-8")
    (out / "index.html").write_text(page.replace("__SNIPPET_TEXT__", html.escape(snippet)).replace("__SNIPPET__", snippet), encoding="utf-8")
    print(f"wrote {out}/cosmo-signature.gif, .svg, .png, snippet.html and index.html ({len(grid[0])}x{len(grid)} pixels)")


if __name__ == "__main__":
    main()
