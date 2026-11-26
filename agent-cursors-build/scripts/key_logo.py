"""Make a logo on a white background usable on a dark background.

Unmixes every pixel against white into (brand colour, grey ink) with alpha, keeps the
brand colour exact, and turns the dark grey ink light so it stays readable on dark.

usage: python3 key_logo.py in.png out.png --brand 18A59C --ink 4E4E4E [--ink-out DEE0E4]
"""
import argparse
import numpy as np
from PIL import Image


def hexrgb(h):
    h = h.lstrip("#")
    return np.array([int(h[i:i + 2], 16) for i in (0, 2, 4)], float)


ap = argparse.ArgumentParser()
ap.add_argument("src")
ap.add_argument("dst")
ap.add_argument("--brand", required=True, help="main brand colour, e.g. 18A59C")
ap.add_argument("--ink", required=True, help="dark text/ink colour, e.g. 4E4E4E")
ap.add_argument("--ink-out", default="DEE0E4", help="what the ink becomes on dark")
a = ap.parse_args()

img = np.asarray(Image.open(a.src).convert("RGB")).astype(float)
brand, ink, ink_out = hexrgb(a.brand), hexrgb(a.ink), hexrgb(a.ink_out)
M = np.stack([255 - brand, 255 - ink], 1)
coef = np.clip((255 - img).reshape(-1, 3) @ np.linalg.pinv(M).T, 0, None)
s = coef.sum(1)
alpha = np.clip(s, 0, 1)
alpha[alpha < 0.03] = 0
w = np.where(s[:, None] > 0, coef / np.maximum(s[:, None], 1e-6), 0)
col = w[:, :1] * brand + w[:, 1:] * ink_out
out = np.concatenate([col, alpha[:, None] * 255], 1).reshape(*img.shape[:2], 4)
im = Image.fromarray(out.clip(0, 255).astype(np.uint8), "RGBA")
im.crop(im.getbbox()).save(a.dst)
print("saved", a.dst, im.getbbox())
