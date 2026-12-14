#!/usr/bin/env python3
import tomllib
from pathlib import Path

colors = tomllib.loads((Path(__file__).resolve().parent.parent / "colors.toml").read_text())

ANSI = ["background", "red", "green", "yellow", "blue", "magenta", "cyan", "foreground",
        "muted", "bright_red", "bright_green", "bright_yellow", "bright_blue",
        "bright_magenta", "bright_cyan", "bright_foreground"]


def luminance(hex_):
    rgb = [int(hex_[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    rgb = [c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb]
    return 0.2126 * rgb[0] + 0.7152 * rgb[1] + 0.0722 * rgb[2]


def contrast(a, b):
    la, lb = sorted((luminance(a), luminance(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def swatch(hex_, width=6):
    r, g, b = (int(hex_[i:i + 2], 16) for i in (1, 3, 5))
    return f"\x1b[48;2;{r};{g};{b}m{' ' * width}\x1b[0m"


bg = colors["background"]
print("0-7   " + "".join(swatch(colors[k]) for k in ANSI[:8]))
print("8-15  " + "".join(swatch(colors[k]) for k in ANSI[8:]))
print()
for i, key in enumerate(ANSI + ["accent", "orange", "brown", "selection"]):
    label = f"color{i}" if i < 16 else ""
    print(f"{swatch(colors[key], 4)} {label:8} {key:18} {colors[key]}  {contrast(colors[key], bg):5.2f}:1")
