# FIRST NOTE: Badge Presentation Sprint — entry program.
#
# Draws one image, /output/entry.png (or $MAKEFUN_OUTPUT_DIR/entry.png):
# a clean Detail Passport card for SYMPHONY Prelude whose unmistakable
# subject is the FIRST NOTE stamp, with the entrant's name, Prelude Pass
# number and personal 8-note melody kept large and legible.
#
# Pure Python 3.13 standard library: the PNG is encoded with zlib and
# every glyph is drawn from the small bitmap font below, so the program
# runs in the competition sandbox with no network and no installs, and
# two runs write byte-identical files.
import os
import struct
import zlib

W, H = 1024, 1024

# ------------------------------------------------------------------ colours
NAVY = (16, 24, 48)
NAVY_2 = (23, 34, 66)
PAPER = (244, 238, 222)
GOLD = (216, 178, 92)
GOLD_D = (168, 132, 58)
RED = (196, 52, 44)
INK = (28, 30, 40)
MUTE = (150, 158, 180)

# ------------------------------------------------------------- bitmap font
# 5x7 glyphs, '#' is ink. Only the characters the card prints.
FONT = {
    "A": (".###.", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"),
    "B": ("####.", "#...#", "#...#", "####.", "#...#", "#...#", "####."),
    "C": (".####", "#....", "#....", "#....", "#....", "#....", ".####"),
    "D": ("####.", "#...#", "#...#", "#...#", "#...#", "#...#", "####."),
    "E": ("#####", "#....", "#....", "####.", "#....", "#....", "#####"),
    "F": ("#####", "#....", "#....", "####.", "#....", "#....", "#...."),
    "G": (".####", "#....", "#....", "#.###", "#...#", "#...#", ".###."),
    "H": ("#...#", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"),
    "I": ("#####", "..#..", "..#..", "..#..", "..#..", "..#..", "#####"),
    "J": ("..###", "...#.", "...#.", "...#.", "...#.", "#..#.", ".##.."),
    "K": ("#...#", "#..#.", "#.#..", "##...", "#.#..", "#..#.", "#...#"),
    "L": ("#....", "#....", "#....", "#....", "#....", "#....", "#####"),
    "M": ("#...#", "##.##", "#.#.#", "#.#.#", "#...#", "#...#", "#...#"),
    "N": ("#...#", "##..#", "#.#.#", "#..##", "#...#", "#...#", "#...#"),
    "O": (".###.", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."),
    "P": ("####.", "#...#", "#...#", "####.", "#....", "#....", "#...."),
    "Q": (".###.", "#...#", "#...#", "#...#", "#.#.#", "#..#.", ".##.#"),
    "R": ("####.", "#...#", "#...#", "####.", "#.#..", "#..#.", "#...#"),
    "S": (".####", "#....", "#....", ".###.", "....#", "....#", "####."),
    "T": ("#####", "..#..", "..#..", "..#..", "..#..", "..#..", "..#.."),
    "U": ("#...#", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."),
    "V": ("#...#", "#...#", "#...#", "#...#", "#...#", ".#.#.", "..#.."),
    "W": ("#...#", "#...#", "#...#", "#.#.#", "#.#.#", "##.##", "#...#"),
    "X": ("#...#", ".#.#.", "..#..", "..#..", "..#..", ".#.#.", "#...#"),
    "Y": ("#...#", ".#.#.", "..#..", "..#..", "..#..", "..#..", "..#.."),
    "Z": ("#####", "....#", "...#.", "..#..", ".#...", "#....", "#####"),
    "0": (".###.", "#..##", "#.#.#", "##..#", "#...#", "#...#", ".###."),
    "1": ("..#..", ".##..", "#.#..", "..#..", "..#..", "..#..", "#####"),
    "2": (".###.", "#...#", "....#", "..##.", ".#...", "#....", "#####"),
    "3": ("####.", "....#", "....#", ".###.", "....#", "....#", "####."),
    "4": ("...#.", "..##.", ".#.#.", "#..#.", "#####", "...#.", "...#."),
    "5": ("#####", "#....", "####.", "....#", "....#", "#...#", ".###."),
    "6": (".###.", "#....", "#....", "####.", "#...#", "#...#", ".###."),
    "7": ("#####", "....#", "...#.", "..#..", "..#..", "..#..", "..#.."),
    "8": (".###.", "#...#", "#...#", ".###.", "#...#", "#...#", ".###."),
    "9": (".###.", "#...#", "#...#", ".####", "....#", "....#", ".###."),
    " ": (".....", ".....", ".....", ".....", ".....", ".....", "....."),
    ".": (".....", ".....", ".....", ".....", ".....", ".##..", ".##.."),
    ",": (".....", ".....", ".....", ".....", ".##..", ".##..", ".#..."),
    "-": (".....", ".....", ".....", "#####", ".....", ".....", "....."),
    ":": (".....", ".##..", ".##..", ".....", ".##..", ".##..", "....."),
    "/": ("....#", "....#", "...#.", "..#..", ".#...", "#....", "#...."),
    "'": (".##..", ".##..", ".#...", ".....", ".....", ".....", "....."),
    "(": ("...##", "..#..", ".#...", ".#...", ".#...", "..#..", "...##"),
    ")": ("##...", "..#..", "...#.", "...#.", "...#.", "..#..", "##..."),
}


class Canvas:
    def __init__(self, w, h, colour):
        self.w, self.h = w, h
        self.px = bytearray(colour) * (w * h)

    def set(self, x, y, colour):
        if 0 <= x < self.w and 0 <= y < self.h:
            i = (y * self.w + x) * 3
            self.px[i:i + 3] = bytes(colour)

    def rect(self, x0, y0, x1, y1, colour):
        row = bytes(colour) * (x1 - x0)
        for y in range(max(0, y0), min(self.h, y1)):
            i = (y * self.w + max(0, x0)) * 3
            self.px[i:i + len(row)] = row

    def disc(self, cx, cy, r, colour):
        for y in range(cy - r, cy + r + 1):
            dx = int((r * r - (y - cy) ** 2) ** 0.5)
            self.rect(cx - dx, y, cx + dx + 1, y + 1, colour)

    def ring(self, cx, cy, r, thick, colour):
        for y in range(cy - r - thick, cy + r + thick + 1):
            for x in range(cx - r - thick, cx + r + thick + 1):
                d = ((x - cx) ** 2 + (y - cy) ** 2) ** 0.5
                if r - thick <= d <= r:
                    self.set(x, y, colour)

    def line(self, x0, y0, x1, y1, thick, colour):
        steps = max(abs(x1 - x0), abs(y1 - y0), 1)
        for i in range(steps + 1):
            x = x0 + (x1 - x0) * i // steps
            y = y0 + (y1 - y0) * i // steps
            self.disc(x, y, thick // 2, colour)

    def text(self, x, y, s, scale, colour, tracking=1):
        cx = x
        for ch in s.upper():
            glyph = FONT.get(ch, FONT[" "])
            for gy, row in enumerate(glyph):
                for gx, bit in enumerate(row):
                    if bit == "#":
                        self.rect(cx + gx * scale, y + gy * scale,
                                  cx + (gx + 1) * scale, y + (gy + 1) * scale,
                                  colour)
            cx += (5 + tracking) * scale
        return cx

    def text_width(self, s, scale, tracking=1):
        return len(s) * (5 + tracking) * scale - tracking * scale

    def text_centred(self, cx, y, s, scale, colour, tracking=1):
        return self.text(cx - self.text_width(s, scale, tracking) // 2,
                         y, s, scale, colour, tracking)


def png_bytes(canvas):
    raw = bytearray()
    stride = canvas.w * 3
    for y in range(canvas.h):
        raw.append(0)
        raw += canvas.px[y * stride:(y + 1) * stride]

    def chunk(kind, data):
        out = struct.pack(">I", len(data)) + kind + data
        return out + struct.pack(">I", zlib.crc32(kind + data) & 0xFFFFFFFF)

    ihdr = struct.pack(">IIBBBBB", canvas.w, canvas.h, 8, 2, 0, 0, 0)
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr)
            + chunk(b"IDAT", zlib.compress(bytes(raw), 9))
            + chunk(b"IEND", b""))


def draw_note(c, cx, cy, colour, head=10, stem=46):
    """One quarter note: filled oval head, stem up, small flag."""
    for y in range(cy - head, cy + head + 1):
        dx = int((1 - ((y - cy) / head) ** 2) ** 0.5 * head * 1.4)
        c.rect(cx - int(dx), y, cx + int(dx) + 1, y + 1, colour)
    sx = cx + int(head * 1.15)
    c.rect(sx, cy - stem, sx + 4, cy + 1, colour)
    for i in range(stem // 3):
        c.rect(sx + 4, cy - stem + i, sx + 4 + stem // 3 - i // 2,
               cy - stem + i + 1, colour)


def main():
    c = Canvas(W, H, NAVY)
    # passport page: panel, double gold frame
    c.rect(28, 28, W - 28, H - 28, NAVY_2)
    for t in range(4):
        c.rect(44 + t, 44, W - 44, 48 + t, GOLD)
        c.rect(44, H - 48 - t, W - 44 - t, H - 44 - t, GOLD)
    c.rect(44, 44, 48, H - 44, GOLD)
    c.rect(W - 48, 44, W - 44, H - 44, GOLD)
    c.rect(60, 60, W - 60, 62, GOLD_D)
    c.rect(60, H - 62, W - 60, H - 60, GOLD_D)
    c.rect(60, 60, 62, H - 60, GOLD_D)
    c.rect(W - 62, 60, W - 60, H - 60, GOLD_D)

    # header
    c.text_centred(W // 2, 84, "SYMPHONY PRELUDE", 5, GOLD, tracking=3)
    c.text_centred(W // 2, 140, "DETAIL PASSPORT", 8, PAPER, tracking=1)
    c.rect(W // 2 - 210, 212, W // 2 + 210, 216, GOLD)

    # the stamp: double ring, FIRST NOTE across the middle
    cx, cy, r = W // 2, 420, 185
    c.ring(cx, cy, r, 7, RED)
    c.ring(cx, cy, r - 18, 3, RED)
    c.text_centred(cx, cy - 112, "SOUNDCHECK", 4, RED, tracking=1)
    c.text_centred(cx, cy - 84, "FIRST", 10, RED, tracking=2)
    c.text_centred(cx, cy + 2, "NOTE", 10, RED, tracking=2)
    draw_note(c, cx, cy + 106, RED, head=10, stem=34)

    # fields the judge must read: name, pass number, melody
    left = 128
    c.text(left, 628, "NAME", 5, GOLD, tracking=2)
    c.text(left, 668, "STEADY LYNX", 8, PAPER, tracking=2)
    c.text(left, 744, "PRELUDE PASS NO.", 5, GOLD, tracking=2)
    c.text(left, 784, "52-9226", 8, PAPER, tracking=2)

    # melody: five staff lines, eight notes, letters under each
    c.text(left, 860, "MELODY", 5, GOLD, tracking=2)
    staff_x0, staff_x1, staff_y = 352, W - 128, 872
    for i in range(5):
        c.rect(staff_x0, staff_y + i * 8, staff_x1, staff_y + i * 8 + 2, MUTE)
    notes = [("C", 0), ("E", 2), ("G", 4), ("A", 5),
             ("G", 4), ("E", 2), ("D", 1), ("C", 0)]
    step = (staff_x1 - staff_x0) // 8
    for i, (name, deg) in enumerate(notes):
        nx = staff_x0 + step * i + step // 2
        ny = staff_y + 28 - deg * 8
        draw_note(c, nx, ny, PAPER, head=7, stem=28)
        c.text_centred(nx, staff_y + 40, name, 4, GOLD)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.png"), "wb") as fh:
        fh.write(png_bytes(c))


if __name__ == "__main__":
    main()
