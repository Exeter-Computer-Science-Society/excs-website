#!/usr/bin/env python3
"""Animated ASCII Christmas tree for the Exeter Computer Science Society.

The tree matches the one on the website (homepage card and /christmas).

    python3 scripts/ascii_tree.py

Quit with Ctrl+C. Pass --static to print one frame and exit (also used when
stdout is not a terminal). Set NO_COLOR to skip ANSI colours.
"""

from __future__ import annotations

import os
import shutil
import sys
import time

# Keep in sync with components/ChristmasTree/index.jsx
TREE = r"""
*
/ \
/* *\
/+o o+\
/~*o*o*~\
/ * * \
/*+ o +*\
/o*+ * +*o\
/*o*+ @ +*o*\
/~*o*~*o*~*o*~\
/  * + *  \
/* o* * *o *\
/+* @* o *@ *+\
/o+* o* @ *o *+o\
/+*o* +* * *+ *o*+\
/~*~*~*~*~o~*~*~*~*~\
/   *     *   \
/*  +*  o  *+  *\
/+* o*@* * *@*o *+\
/*+* @*o* + *o*@ *+*\
/+o*+ o*+* @ *+*o +*o+\
/*+o* +*@* * *@*+ *o+*\
/~*~*~*~*~*~o~*~*~*~*~*~\
|||||||
|||||||
[=======]
""".strip("\n").splitlines()

GREETING = "Merry Christmas from EXCS"
LINE_TWO = "Happy Holidays, see you in 2027"
LINE_THREE = "ExeHacks · 6–7 March 2027"
LINE_FOUR = "exehacks.excs.uk"

INTERVAL = 1 / 12
SNOW_CHARS = (".", ".", ".", "*", "+")

USE_COLOR = os.environ.get("NO_COLOR") is None and "--no-color" not in sys.argv


def paint(code: str) -> str:
    return code if USE_COLOR else ""


RESET = paint("\033[0m")
BRANCH = paint("\033[38;5;41m")
TRUNK = paint("\033[38;5;172m")
STAR_ON = paint("\033[1;38;5;220m")
STAR_OFF = paint("\033[38;5;178m")
GOLD = paint("\033[38;5;214m")
GOLD_HI = paint("\033[1;38;5;221m")
RED = paint("\033[38;5;197m")
RED_HI = paint("\033[1;38;5;203m")
TINSEL = paint("\033[38;5;179m")
TINSEL_HI = paint("\033[1;38;5;229m")
SNOW = paint("\033[38;5;252m")
PROMPT = paint("\033[1;38;5;46m")
TEXT = paint("\033[38;5;255m")
DIM = paint("\033[38;5;250m")
PURPLE = paint("\033[38;5;177m")
LIGHTS = (
    paint("\033[1;38;5;196m"),
    paint("\033[1;38;5;220m"),
    paint("\033[1;38;5;46m"),
    paint("\033[1;38;5;51m"),
    paint("\033[1;38;5;201m"),
    paint("\033[1;38;5;231m"),
)
LIGHTS_DIM = (
    paint("\033[2;38;5;88m"),
    paint("\033[2;38;5;136m"),
    paint("\033[2;38;5;22m"),
    paint("\033[2;38;5;23m"),
    paint("\033[2;38;5;89m"),
    paint("\033[2;38;5;245m"),
)


def cell_color(row: str, ch: str, x: int, tick: int) -> str:
    branch = "/" in row
    if not branch and ch == "*":
        return STAR_ON if tick % 14 < 9 else STAR_OFF
    if ch in "*+":
        slot = (x * 3 + len(row)) % len(LIGHTS)
        dim = (tick + x * 2) % 8 == 0
        return LIGHTS_DIM[slot] if dim else LIGHTS[slot]
    if ch == "o":
        return GOLD_HI if (tick + x) % 10 < 6 else GOLD
    if ch == "@":
        return RED_HI if (tick + x) % 11 < 6 else RED
    if ch == "~":
        return TINSEL_HI if (tick + x) % 6 < 3 else TINSEL
    if ch in "[]=" or (ch == "|" and not branch):
        return TRUNK
    return BRANCH


def make_flakes(cols: int, rows: int, tick: int) -> list[tuple[int, int, str]]:
    count = max(18, cols // 3)
    flakes = []
    for i in range(count):
        speed = 1 if i % 4 else 2
        # Negative delays are baked in by starting y mid-screen.
        y = (i * 17 + tick * speed) % max(rows, 1)
        x = (i * 29 + (tick // 24) * (1 if i % 2 == 0 else cols - 1)) % max(cols, 1)
        flakes.append((x, y, SNOW_CHARS[i % len(SNOW_CHARS)]))
    return flakes


def put_segments(buf, colors, y: int, segments: list[tuple[str, str]], cols: int) -> None:
    if y < 0 or y >= len(buf):
        return
    total = sum(len(text) for text, _ in segments)
    x = max(0, (cols - total) // 2)
    for text, color in segments:
        for ch in text:
            if 0 <= x < cols:
                buf[y][x] = ch
                colors[y][x] = color
            x += 1


def draw(buf, colors, tick: int, cols: int, rows: int) -> None:
    for x, y, ch in make_flakes(cols, rows, tick):
        buf[y][x] = ch
        colors[y][x] = SNOW

    tree_w = max(len(line) for line in TREE)
    greet_h = 5
    block_h = len(TREE) + greet_h + 2
    top = max(0, (rows - block_h) // 2)
    origin_x = max(0, (cols - tree_w) // 2)

    if rows >= block_h:
        put_segments(buf, colors, top, [("excs@exeter:~/christmas", PROMPT)], cols)
        tree_top = top + 2
    else:
        tree_top = 0

    for r, line in enumerate(TREE):
        y = tree_top + r
        if not 0 <= y < rows:
            continue
        pad = (tree_w - len(line)) // 2
        for c, ch in enumerate(line):
            x = origin_x + pad + c
            if ch == " " or not 0 <= x < cols:
                continue
            buf[y][x] = ch
            colors[y][x] = cell_color(line, ch, x, tick)

    shown = min(len(GREETING), max(0, tick - 4))
    cursor = "█" if (tick // 5) % 2 == 0 else " "
    greet_y = tree_top + len(TREE) + 1
    put_segments(
        buf,
        colors,
        greet_y,
        [("> ", PROMPT), (GREETING[:shown], TEXT), (cursor, PROMPT)],
        cols,
    )
    if shown >= len(GREETING):
        put_segments(buf, colors, greet_y + 1, [(LINE_TWO, DIM)], cols)
    if tick > len(GREETING) + 12:
        put_segments(buf, colors, greet_y + 2, [(LINE_THREE, PURPLE)], cols)
    if tick > len(GREETING) + 20:
        put_segments(buf, colors, greet_y + 3, [(LINE_FOUR, PROMPT)], cols)


def frame(tick: int, cols: int, rows: int) -> str:
    buf = [[" "] * cols for _ in range(rows)]
    colors = [[""] * cols for _ in range(rows)]
    draw(buf, colors, tick, cols, rows)
    parts = []
    for y in range(rows):
        parts.append(f"\033[{y + 1};1H")
        current = None
        for x in range(cols):
            color = colors[y][x]
            if color != current:
                parts.append(RESET + color)
                current = color
            parts.append(buf[y][x])
        parts.append("\033[K")
    parts.append(RESET)
    return "".join(parts)


def plain_frame(tick: int, cols: int, rows: int) -> str:
    """One frame as ordinary lines, for --static and pipes."""
    buf = [[" "] * cols for _ in range(rows)]
    colors = [[""] * cols for _ in range(rows)]
    draw(buf, colors, tick, cols, rows)
    lines = []
    for y in range(rows):
        current = None
        parts = []
        for x in range(cols):
            color = colors[y][x]
            if color != current:
                parts.append(RESET + color)
                current = color
            parts.append(buf[y][x])
        lines.append("".join(parts).rstrip() + RESET)
    return "\n".join(lines) + "\n"


def run_static() -> None:
    cols = max(shutil.get_terminal_size((80, 40)).columns, 40)
    rows = len(TREE) + 8
    sys.stdout.write(plain_frame(len(GREETING) + 28, cols, rows))
    sys.stdout.flush()


def run_animated() -> None:
    # Alternate screen, hidden cursor, wrap off so a full-width row does not scroll.
    sys.stdout.write("\033[?1049h\033[?25l\033[?7l\033[2J")
    sys.stdout.flush()
    tick = 0
    try:
        while True:
            size = shutil.get_terminal_size((80, 40))
            cols = max(size.columns, 20)
            rows = max(size.lines, 10)
            sys.stdout.write(frame(tick, cols, rows))
            sys.stdout.flush()
            tick += 1
            time.sleep(INTERVAL)
    except KeyboardInterrupt:
        pass
    finally:
        sys.stdout.write("\033[?7h\033[?25h\033[?1049l" + RESET)
        sys.stdout.flush()


def main() -> None:
    if "--help" in sys.argv or "-h" in sys.argv:
        print(__doc__)
        return
    if "--static" in sys.argv or not sys.stdout.isatty():
        run_static()
        return
    run_animated()


if __name__ == "__main__":
    main()
