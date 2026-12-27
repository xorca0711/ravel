"""Apply D to the numeric drawing layers of archived Matplotlib plates.

This handles only the listed vector charts, including the embedded numerical
rasters for dense point layers and heatmaps. No photographs or micrographs.
Retain original fonts, coordinates, glyph encodings, axes and estimates.
"""
import base64
import io
import re
from functools import lru_cache

import matplotlib.image as mimage
import numpy as np
import pymupdf

from figure_style_v1 import COLORS, STYLE


def rgb(token):
    return np.frombuffer(bytes.fromhex(token.lstrip("#")), dtype=np.uint8).astype(float)


ORIGINAL = np.array([rgb(c) for c in ("2a78d6", "eb6834", "1baf7a", "eda100")])
TARGET = np.array([rgb(c) for c in COLORS])
MIDDLE = rgb("fcfcfb")
BASE = ORIGINAL - MIDDLE
ORANGE = (("Orange", "The rose"), ("orange", "rose"))


def palette(values):
    """Retain heatmap positions by projecting RGB keys onto the old linear ramps."""
    output = values.copy()
    points = values.astype(float) - MIDDLE
    alpha = np.clip(points @ BASE.T / (BASE ** 2).sum(axis=1), 0, 1)
    residuals = np.linalg.norm(points[:, None, :] - alpha[:, :, None]*BASE, axis=2)
    ix = residuals.argmin(axis=1)
    t = alpha[np.arange(len(ix)), ix]
    # Leave non-series greys and off-ramp tokens unchanged.
    mask = (residuals.min(axis=1) < 4) & (np.ptp(values, axis=1) > 3)
    output[mask] = np.rint(255 + t[mask, None]*(TARGET[ix[mask]]-255)).astype(np.uint8)
    return output


@lru_cache(maxsize=8192)
def token(hexcode):
    if hexcode == "fcfcfb":
        return "ffffff"
    return palette(rgb(hexcode).reshape(1, 3).astype(np.uint8)).tobytes().hex()


def colour_grid(grid):
    # Work on distinct colour keys only. Do not resample the plotted coordinates or opacity.
    raw = grid[..., :3].astype(np.uint32)
    keys = (raw[..., 0] << 16) + (raw[..., 1] << 8) + raw[..., 2]
    keys, indexes = np.unique(keys.ravel(), return_inverse=True)
    triplets = np.column_stack([keys >> 16, keys >> 8, keys]).astype(np.uint8)
    grid[..., :3] = palette(triplets)[indexes].reshape(grid[..., :3].shape)
    return grid


def svg_grid(match):
    blob = base64.b64decode(match[2])
    data = np.rint(mimage.imread(io.BytesIO(blob), format="png")*255).astype(np.uint8)
    buffer = io.BytesIO()
    mimage.imsave(buffer, colour_grid(data), format="png")
    return match[1]+base64.b64encode(buffer.getvalue()).decode("ascii")


def recolour_svg(src, dest):
    s = src.read_text(encoding="utf8")
    s = re.sub(r'(data:image/png;base64,)([A-Za-z0-9+/=\s]+)', svg_grid, s)
    s = re.sub(r'((?:fill|stroke)[:=" ]+)#([a-fA-F0-9]{6})\b',
               lambda m: m[1]+"#"+token(m[2].lower()), s)
    for old, new in ORANGE:
        s = s.replace(old, new)
    dest.write_bytes(("\n".join(line.rstrip() for line in s.splitlines())+"\n").encode())


PDF_RGB = re.compile(rb'(?<![\d.])([01](?:\.\d+)?)\s+([01](?:\.\d+)?)\s+([01](?:\.\d+)?)\s+(rg|RG)\b')


def rgb_operator(match):
    old = bytes(round(float(x)*255) for x in match.groups()[:3]).hex()
    new = token(old)
    if new == old:
        return match[0]
    return " ".join(f"{x/255:.10f}" for x in bytes.fromhex(new)).encode()+b" "+match[4]


def instructions(data):
    data = PDF_RGB.sub(rgb_operator, data)
    # Two old captions name the warm series. Matplotlib embeds one UTF-16 glyph
    # per string with kerning between glyphs in the PDF TJ command.
    for old, new in ORANGE:
        pat = rb"[-.0-9\s]*".join(re.escape(b"(\0"+bytes([c])+b")") for c in old.encode())
        data = re.sub(pat, lambda _: b"("+new.encode("utf-16-be")+b")", data)
    return data


def recolour_pdf(src, index, dest):
    with pymupdf.open(src) as old, pymupdf.open() as doc:
        doc.insert_pdf(old, from_page=index, to_page=index)
        page = doc[0]
        before = page.get_text()
        for xref in page.get_contents()+[x[0] for x in page.get_xobjects()]:
            doc.update_stream(xref, instructions(doc.xref_stream(xref)))
        for ref, _, width, height, bits, space, *_ in page.get_images():
            if space == "Indexed":
                key = doc.xref_get_key(ref, "ColorSpace")[1]
                lut = re.search(r"<([0-9a-fA-F]+)>", key)[1]
                data = np.frombuffer(bytes.fromhex(lut), dtype=np.uint8).reshape(-1, 3)
                doc.xref_set_key(ref, "ColorSpace", key.replace(lut, palette(data).tobytes().hex()))
            elif space == "DeviceRGB" and bits == 8:
                data = np.frombuffer(doc.xref_stream(ref), dtype=np.uint8).copy()
                doc.update_stream(ref, colour_grid(data.reshape(height, width, 3)).tobytes())
            else:
                raise ValueError(f"Unexpected dense plot encoding in {src}")
        doc.save(dest, garbage=4, deflate=True)
    with pymupdf.open(dest) as check:
        text = check[0].get_text()
        for old, new in ORANGE:
            before = before.replace(old, new)
        if text.split() != before.split():
            raise ValueError(f"Unexpected caption or label change in {src}")
        check[0].get_pixmap(dpi=STYLE["dpi"]).save(dest.with_suffix(".png"))
