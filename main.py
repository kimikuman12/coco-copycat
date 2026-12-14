#!/usr/bin/env python3
"""90 Drops, 9 Notes, 1 Weekend: a reverse-pyramid Coco-inspired perfume.

Writes the judged recipe (<=800 chars) to /output/entry.txt with a copy in
out/entry.txt, and renders one hero screenshot with a stdlib-only PNG
rasterizer. Deterministic, no dependencies, no network.
"""
import os
import struct
import zlib

RECIPE = """REVERSE-PYRAMID COCO-INSPIRED PERFUME (30 ml, ~10%)
Need: 30 ml spray bottle, 27 ml perfumer's alcohol (or 190-proof vodka), dropper, oils below (lychee/white musk = fragrance oils).
Twist: build upside-down - base first, citrus last - so the bright opening survives.
1 BASE in bottle: patchouli 10 drops, vetiver 4, vanilla 8, white musk 6. Swirl 10 sec.
2 HEART: rose 12, jasmine 10, lychee 8. Swirl.
3 TOP: sweet (Sicilian) orange 18, bergamot FCF 14. Swirl.
4 Top up with alcohol to 30 ml, cap, shake 30 sec. Rest dark 48h, shake daily; best at 7 days.
Wear 2 sprays. Too sharp? +2 vanilla; too sweet? +2 patchouli. Patch-test; FCF bergamot = no sun worry; keep from flame. ~$5/bottle once oils are shelved. Bright citrus, rosy lychee heart, clean patchouli-musk drydown.
"""

# --- tiny stdlib PNG rasterizer -------------------------------------------
W, H = 1200, 800
px = bytearray(W * H * 3)


def set_px(x, y, rgb):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        px[i:i + 3] = bytes(rgb)


def rect(x0, y0, x1, y1, rgb):
    for y in range(max(0, y0), min(H, y1)):
        for x in range(max(0, x0), min(W, x1)):
            set_px(x, y, rgb)


def circle(cx, cy, r, rgb):
    for y in range(cy - r, cy + r + 1):
        for x in range(cx - r, cx + r + 1):
            if (x - cx) ** 2 + (y - cy) ** 2 <= r * r:
                set_px(x, y, rgb)


def ellipse(cx, cy, rx, ry, rgb):
    for y in range(cy - ry, cy + ry + 1):
        for x in range(cx - rx, cx + rx + 1):
            if ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1:
                set_px(x, y, rgb)


# 5x7 bitmap font, only the glyphs the hero needs
FONT = {
    "9": ["01110", "10001", "10001", "01111", "00001", "00010", "01100"],
    "0": ["01110", "10001", "10011", "10101", "11001", "10001", "01110"],
    "D": ["11110", "10001", "10001", "10001", "10001", "10001", "11110"],
    "R": ["11110", "10001", "10001", "11110", "10100", "10010", "10001"],
    "O": ["01110", "10001", "10001", "10001", "10001", "10001", "01110"],
    "P": ["11110", "10001", "10001", "11110", "10000", "10000", "10000"],
    "S": ["01111", "10000", "10000", "01110", "00001", "00001", "11110"],
    "N": ["10001", "11001", "10101", "10011", "10001", "10001", "10001"],
    "T": ["11111", "00100", "00100", "00100", "00100", "00100", "00100"],
    "E": ["11111", "10000", "10000", "11110", "10000", "10000", "11111"],
    " ": ["00000"] * 7,
}


def text(x, y, s, scale, rgb):
    for ch in s:
        glyph = FONT[ch]
        for row, line in enumerate(glyph):
            for col, bit in enumerate(line):
                if bit == "1":
                    rect(x + col * scale, y + row * scale,
                         x + (col + 1) * scale, y + (row + 1) * scale, rgb)
        x += 6 * scale


def render_hero(path):
    cream, ink, gold = (250, 241, 230), (24, 20, 18), (201, 162, 39)
    orange, rose, leaf = (245, 130, 32), (196, 30, 58), (58, 122, 64)
    rect(0, 0, W, H, cream)
    rect(0, 660, W, H, (238, 222, 200))          # table
    circle(600, 380, 300, (244, 226, 205))       # halo
    # perfume bottle, centre stage
    rect(520, 120, 680, 190, ink)                # cap
    rect(565, 190, 635, 240, gold)               # neck
    rect(460, 240, 740, 660, ink)                # body
    rect(490, 270, 710, 630, (255, 248, 238))    # label
    circle(600, 400, 85, orange)                 # orange on label
    circle(600, 400, 62, (255, 183, 94))
    for dx, dy in [(-38, 0), (38, 0), (0, -38), (0, 38)]:
        circle(600 + dx, 400 + dy, 16, cream)
    ellipse(660, 320, 42, 18, leaf)
    text(522, 545, "90 DROPS", 4, ink)
    # oranges left, roses right
    for cx, cy, r in [(250, 560, 110), (360, 620, 80), (180, 650, 70)]:
        circle(cx, cy, r, orange)
        circle(cx - r // 3, cy - r // 3, r // 4, (255, 183, 94))
        ellipse(cx + 30, cy - r - 8, 42, 16, leaf)
    for cx, cy, r in [(950, 560, 95), (1050, 640, 70), (870, 650, 60)]:
        for dx, dy in [(-r // 2, 0), (r // 2, 0), (0, -r // 2), (0, r // 2)]:
            circle(cx + dx, cy + dy, r // 2, rose)
        circle(cx, cy, r // 2, (226, 74, 102))
        circle(cx, cy, r // 4, (150, 18, 44))
    text(70, 60, "90 DROPS", 9, ink)
    text(70, 150, "9 NOTES", 9, rose)
    raw = b"".join(b"\x00" + bytes(px[y * W * 3:(y + 1) * W * 3])
                   for y in range(H))

    def chunk(tag, data):
        c = struct.pack(">I", len(data)) + tag + data
        return c + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)

    png = (b"\x89PNG\r\n\x1a\n"
           + chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
           + chunk(b"IDAT", zlib.compress(raw, 9))
           + chunk(b"IEND", b""))
    with open(path, "wb") as f:
        f.write(png)


def main():
    assert 1 <= len(RECIPE) <= 800, len(RECIPE)
    here = os.path.dirname(os.path.abspath(__file__))
    for dest in ("/output/entry.txt", os.path.join(here, "out", "entry.txt")):
        try:
            os.makedirs(os.path.dirname(dest), exist_ok=True)
            with open(dest, "w", encoding="utf-8") as f:
                f.write(RECIPE)
        except OSError:
            pass  # /output exists only in the grader sandbox
    shots = os.path.join(here, "screenshots")
    os.makedirs(shots, exist_ok=True)
    render_hero(os.path.join(shots, "01-hero.png"))
    print(f"entry.txt: {len(RECIPE)} chars, 90 drops, 9 notes, 30 ml")


if __name__ == "__main__":
    main()
